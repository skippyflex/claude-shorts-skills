---
name: shorts-visuals
description: Screen-composition rules for faceless explainer videos built from archival images, collage, and motion graphics (e.g. in Remotion). Use when planning a storyboard, reviewing still frames, or fixing a busy or cheap-looking scene.
---

# Visual rules for narrated explainers

Based on Mayer's multimedia learning principles (coherence, signaling, temporal and spatial contiguity, redundancy) and on how documentary editors compose archival footage.

## One subject per screen

1. One main subject per scene, at most two. Push the background back with lower saturation (−20 to −30%) and a vignette. Only the subject keeps full color and gets a shadow.
   *Reason: Mayer's coherence principle. Decorative extras ("seductive details") reduce understanding.*
2. Size it decisively: 40–60% of frame height for presence, or under 15% for loneliness. Avoid the in-between ~30%.
3. Keep the subject's position within ±15% between cuts. Leave space on the side it looks toward.

## Motion

4. Move one thing at a time. When the camera moves, pieces stay still. When a piece enters, the camera stops.
5. Change something every 4–6 s (10–15 changes per minute). Never hold an unchanged frame longer than 6 s.
6. Short, snappy cut-out moves or a full stop. Slow floating drift looks cheap.
7. 2.5D parallax (splitting the original image into depth layers) is fine because it only moves real pixels. Don't use image-to-video AI to animate historical images. *Reason: it invents events that didn't happen.*

## Timing with narration

8. Show the subject within ±0.3 s of the narrator naming it. *Reason: temporal contiguity has the largest effect size in Mayer's studies.*
9. Put names and dates right next to the thing they label.

## Text on screen

10. Don't transcribe the narration. Show only 1–3 key words: numbers, names, the twist word. *Reason: the redundancy principle.*
11. Shorts can carry a short caption line for muted viewers. Never show a title box and captions at the same time.
12. Use two typefaces at most.

## Assets

13. Use each asset once per video. Don't shrink a piece and reuse it as filler. No scattered decorative fragments. (Use `asset-ledger` to enforce this.)
14. Don't upscale a small original more than ~1.5–2×. Put low-resolution images in a frame or mat instead of stretching them full screen.
15. Apply one shared color grade to every asset (slight desaturation, gentle S-curve, consistent warmth) plus one grain layer. *Reason: mixed sources look like a slideshow.*
16. Reserve one accent color for a single signal (for example, a strike-through line). *Reason: signaling only works when it's rare.*

## Before rendering

- Render one still per scene and review them as a contact sheet. Fix stills, not full renders, because re-rendering is the most expensive step.
- For a new style, make 3 style-frame options and pick 1 before animating.
