---
name: pre-publish-gate
description: Final pass/fail gate before a Short or video goes public. Fresh-eyes swipe test with separate agents, a sound-off test, and a repetition check. Use when a render is finished and you're about to upload.
---

# Pre-publish gate

The person (or agent) who made the video can't see where viewers drop off. This gate gets other eyes on it, and every check has a clear pass or fail.

## 1. First 10 seconds: swipe test

Give the script's first 10 seconds and a frame sheet (one frame per second, numbered) to **3 separate agents with no other context**. Ask each one only this:

> You saw this in your feed. At what second would you swipe away, and why?

- **Fail:** 2 or more agents swipe before 10 s → rewrite the opening.
- Never run this in the same conversation that wrote the script. *Reason: models are biased toward their own drafts.*

## 2. Sound-off test

Watch with the sound off.

- **Pass:** the twist comes across from on-screen text and images alone.
- **Fail:** any frame holds still for more than 3 s, or the key word never appears on screen.

## 3. Repetition test

- Run `asset-ledger check` on the video's asset folder.
- Compare against the last 5 uploads: same title template 3 times in a row, a reused hook sentence, or the same thumbnail layout → change it.
- Ask yourself: "If someone swapped my last 5 videos with 50 other channels' videos, would anyone notice?" If not, the format is too templated. *Reason: YouTube's 2025 inauthentic-content policy demonetizes mass-produced, repetitive uploads.*

## 4. Technical

- `shorts-audio-check` passes.
- No text cut off at the edges, and captions don't overlap platform UI. Check on the real app, not only in the editor.
- An AI/synthetic content label is set where the platform requires it (see `platform-upload`).

## Result

Write a short table: check, PASS/FAIL, one-line reason. Publish only when everything passes. A video that fails waits a day and gets fixed.
