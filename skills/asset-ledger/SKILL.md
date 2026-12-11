---
name: asset-ledger
description: Track every image used in your videos with its source, license, and a perceptual hash, and block near-duplicate reuse. Use when collecting archival images, before rendering, or when a video feels repetitive.
---

# Asset ledger

Repeated images are the fastest way to make a video feel cheap, and since July 2025 YouTube can demonetize channels for templated, repetitive content. The ledger makes reuse visible before render instead of after.

## What it stores

`asset_ledger.json`, one entry per image:

- `path`, `phash`, `source_url`, `license`, `credit`
- `used_in`: a list of `{video, timestamp}` records

Two images count as the same picture when their perceptual hashes are within a Hamming distance of 8. That catches crops, recolors, and resized copies of the same original.

## Commands

```bash
pip install imagehash pillow

# Register an image (skips with a warning if a near-duplicate is already registered)
python skills/asset-ledger/ledger.py add img.jpg --source https://... --license CC0 --credit "Met Museum"

# Record that a video uses it
python skills/asset-ledger/ledger.py use img.jpg --video E012

# Check a folder before render: fails if any image is a near-duplicate of
# another in the folder, or was used in one of the last N videos
python skills/asset-ledger/ledger.py check renders/E013/assets --cooldown 5
```

`check` exits non-zero on a problem, so you can wire it into a pre-render hook.

## Good free sources (check each item's own license)

- The Met Open Access API, Cleveland Museum of Art Open Access (CC0), Smithsonian Open Access (CC0), Rijksmuseum, Wikimedia Commons, Europeana
- Save the exact license text and the original URL in the ledger. "Found it on Google" is not a source.
