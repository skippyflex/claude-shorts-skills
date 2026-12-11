#!/usr/bin/env python3
"""Asset ledger: record image sources and block near-duplicate reuse.

Commands:
    add   IMAGE --source URL --license TEXT [--credit TEXT] [--force]
    use   IMAGE --video ID [--at TIMESTAMP]
    check FOLDER [--cooldown N]
    list

The ledger lives in asset_ledger.json in the current directory
(override with --ledger PATH).
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone

import imagehash
from PIL import Image

IMAGE_EXT = (".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".bmp")
SAME_PICTURE = 8  # max Hamming distance between pHashes to count as the same picture


def phash(path):
    with Image.open(path) as im:
        return imagehash.phash(im.convert("RGB"))


def load(ledger_path):
    if not os.path.exists(ledger_path):
        return {"assets": [], "videos": []}
    with open(ledger_path, encoding="utf-8") as f:
        return json.load(f)


def save(ledger, ledger_path):
    tmp = ledger_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(ledger, f, indent=2, ensure_ascii=False)
    os.replace(tmp, ledger_path)


def find_match(ledger, h):
    best = None
    for a in ledger["assets"]:
        d = h - imagehash.hex_to_hash(a["phash"])
        if d <= SAME_PICTURE and (best is None or d < best[1]):
            best = (a, d)
    return best


def cmd_add(args, ledger):
    h = phash(args.image)
    match = find_match(ledger, h)
    if match and not args.force:
        a, d = match
        print(f"Already registered as {a['path']} (distance {d}). Use --force to add anyway.")
        return 1
    ledger["assets"].append({
        "path": args.image,
        "phash": str(h),
        "source_url": args.source,
        "license": args.license,
        "credit": args.credit or "",
        "added": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "used_in": [],
    })
    print(f"Added {args.image}")
    return 0


def cmd_use(args, ledger):
    match = find_match(ledger, phash(args.image))
    if not match:
        print(f"{args.image} is not in the ledger. Run `add` first so its source is recorded.")
        return 1
    asset = match[0]
    asset["used_in"].append({"video": args.video, "at": args.at or ""})
    if args.video not in ledger["videos"]:
        ledger["videos"].append(args.video)
    print(f"Recorded {asset['path']} in {args.video}")
    return 0


def cmd_check(args, ledger):
    files = sorted(
        os.path.join(root, n)
        for root, _, names in os.walk(args.folder)
        for n in names
        if n.lower().endswith(IMAGE_EXT)
    )
    if not files:
        print("No images found.")
        return 0

    recent = set(ledger["videos"][-args.cooldown:]) if args.cooldown else set()
    problems = []
    hashes = []
    for f in files:
        h = phash(f)
        for other, oh in hashes:
            if h - oh <= SAME_PICTURE:
                problems.append(f"DUPLICATE  {f}  ~  {other}  (distance {h - oh})")
        hashes.append((f, h))

        match = find_match(ledger, h)
        if not match:
            problems.append(f"NO SOURCE  {f}  is not in the ledger")
        else:
            used = {u["video"] for u in match[0]["used_in"]} & recent
            if used:
                problems.append(f"RECENT     {f}  was used in {', '.join(sorted(used))}")

    for p in problems:
        print(p)
    print(f"{len(files)} images checked, {len(problems)} problems.")
    return 1 if problems else 0


def cmd_list(args, ledger):
    for a in ledger["assets"]:
        uses = ", ".join(u["video"] for u in a["used_in"]) or "unused"
        print(f"{a['path']}  [{a['license']}]  {uses}")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ledger", default="asset_ledger.json")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add")
    a.add_argument("image")
    a.add_argument("--source", required=True)
    a.add_argument("--license", required=True)
    a.add_argument("--credit")
    a.add_argument("--force", action="store_true")

    u = sub.add_parser("use")
    u.add_argument("image")
    u.add_argument("--video", required=True)
    u.add_argument("--at")

    c = sub.add_parser("check")
    c.add_argument("folder")
    c.add_argument("--cooldown", type=int, default=5, help="block images used in the last N videos (0 = off)")

    sub.add_parser("list")

    args = p.parse_args()
    ledger = load(args.ledger)
    code = {"add": cmd_add, "use": cmd_use, "check": cmd_check, "list": cmd_list}[args.cmd](args, ledger)
    if args.cmd in ("add", "use") and code == 0:
        save(ledger, args.ledger)
    sys.exit(code)


if __name__ == "__main__":
    main()
