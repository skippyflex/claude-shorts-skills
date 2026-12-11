#!/usr/bin/env python3
"""Check a video or audio file against the narrated-Shorts mix targets.

Measures integrated loudness (ITU-R BS.1770 via pyloudnorm), sample peak,
and the loudness of the first 3 seconds. Exits 1 if any check fails.

Usage:
    python check_audio.py input.mp4 [--target -14] [--tolerance 1] [--json]
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
import pyloudnorm as pyln
import soundfile as sf


def load_audio(path):
    """Return (samples[n, ch], rate). Uses ffmpeg to decode anything that isn't a WAV/FLAC."""
    if path.lower().endswith((".wav", ".flac")):
        data, rate = sf.read(path, always_2d=True)
        return data, rate
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "audio.wav")
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", path, "-vn", "-ac", "2", "-ar", "48000", wav]
        try:
            subprocess.run(cmd, check=True)
        except FileNotFoundError:
            sys.exit("ffmpeg not found. Install ffmpeg or pass a .wav/.flac file.")
        except subprocess.CalledProcessError:
            sys.exit(f"ffmpeg could not read audio from {path}")
        data, rate = sf.read(wav, always_2d=True)
        return data, rate


def db(x):
    return float(20 * np.log10(max(x, 1e-12)))


def measure(path, target, tolerance, peak_limit):
    data, rate = load_audio(path)
    meter = pyln.Meter(rate)
    duration = len(data) / rate
    if duration < 3.5:
        sys.exit("Audio is shorter than 3.5 s; nothing meaningful to measure.")

    integrated = meter.integrated_loudness(data)
    peak = db(np.max(np.abs(data)))
    first3 = meter.integrated_loudness(data[: int(3 * rate)])

    checks = [
        {
            "name": "Integrated loudness",
            "value": round(integrated, 1),
            "unit": "LUFS",
            "rule": f"{target} ±{tolerance}",
            "pass": bool(abs(integrated - target) <= tolerance),
        },
        {
            "name": "Sample peak",
            "value": round(peak, 1),
            "unit": "dBFS",
            "rule": f"<= {peak_limit}",
            "pass": bool(peak <= peak_limit),
        },
        {
            # Voice-only openings usually sit near the overall level; a much louder
            # opening means a sting or SFX is fighting the hook.
            "name": "First 3 s loudness vs. whole",
            "value": round(first3 - integrated, 1),
            "unit": "LU",
            "rule": "<= +2 (no loud sting over the hook)",
            "pass": bool((first3 - integrated) <= 2),
        },
    ]
    return {"file": path, "duration_s": round(duration, 1), "checks": checks}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input")
    p.add_argument("--target", type=float, default=-14.0, help="integrated LUFS target (default -14)")
    p.add_argument("--tolerance", type=float, default=1.0, help="allowed LU deviation (default 1)")
    p.add_argument("--peak", type=float, default=-1.5, help="max sample peak in dBFS (default -1.5)")
    p.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = p.parse_args()

    result = measure(args.input, args.target, args.tolerance, args.peak)
    ok = all(c["pass"] for c in result["checks"])

    if args.json:
        result["pass"] = ok
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['file']}  ({result['duration_s']} s)")
        for c in result["checks"]:
            mark = "PASS" if c["pass"] else "FAIL"
            print(f"  [{mark}] {c['name']}: {c['value']} {c['unit']}  (target {c['rule']})")
        print("OK" if ok else "Fix the failed items before publishing.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
