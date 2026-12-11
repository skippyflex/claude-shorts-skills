---
name: shorts-audio-check
description: Mix targets for narrated videos and a script that measures loudness, peak, and the first 3 seconds of an audio or video file. Use before publishing, or when a video sounds harsh, too quiet, or cluttered with sound effects.
---

# Audio targets and automatic check

## Targets

| Item | Long-form | Shorts |
|---|---|---|
| Integrated loudness | −14 LUFS ±1 | same |
| Peak | ≤ −1.5 dBFS (sample peak; leave headroom for true peak) | same |
| Music under voice | 20–24 dB below | 18–22 dB below |
| First 3 s | voice only (or music ≤ −24 dB) | voice only |
| Sound effects | 0–1 per section (max 3), default 0 | 0–2 for the whole video |
| SFX level | 6–10 dB under voice peaks, 0.1–0.2 s fade-in, ≤ 1 s long | same |
| SFX placement | on the key visual moment ±2 frames, only in gaps between sentences, ≥ 8 s apart, never in the first 3 s or the last 1 s | same |
| EQ | cut SFX and music below 120 Hz; cut 2.5–5 kHz by 3–5 dB; de-ess voice at 5–8 kHz by up to 4 dB | same |

*Reasons: YouTube normalizes to about −14 LUFS, so louder masters just get turned down. 2.5–5 kHz is where the ear is most sensitive, so harsh SFX there are what makes phone speakers painful. Moreno & Mayer (2000) found that extra sounds compete with narration.*

## Run the check

```bash
pip install pyloudnorm soundfile numpy
python skills/shorts-audio-check/check_audio.py path/to/video_or_audio
```

ffmpeg must be on PATH for video files. The script prints each measurement with PASS/FAIL and exits non-zero if anything fails, so you can use it as a gate before upload.

Add `--json` for machine-readable output.
