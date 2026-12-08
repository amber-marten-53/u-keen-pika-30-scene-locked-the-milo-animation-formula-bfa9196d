# Candidate scoring — Scene-Locked: The Milo Animation Formula

Judge criteria, in order: (1) on-story formula applied scene by scene to Milo and the Rain Lantern, (2) character lock — same cat design/proportions every shot, (3) sound lock — rain, lantern hum, music/voice carried through, (4) concrete workflow, tool chain and settings a production can follow, (5) visual quality — lighting, colour, camera coherent start to finish. Scored 1–5 each. Gate: 1–1000 chars.

| # | Formula (abridged) | 1 | 2 | 3 | 4 | 5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | LOCK block (Milo design, teal rain/sodium lantern, 35mm anamorphic); MJ v7 keyframes with `--cref/--sref/--seed`; Runway Gen-4 i2v 10s camera lock; Topaz; Resolve; 5 scenes with rain/hum levels. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | Same pipeline, character sheet only, no verbatim LOCK; 5 scenes with look notes but no sound dB levels. | 5 | 3 | 3 | 4 | 4 | 19 |
| 3 | Story bible + MJ prompts per scene, no animation tool settings; sound described only as "rain and warm music". | 5 | 4 | 3 | 2 | 4 | 18 |
| 4 | ComfyUI/AnimateDiff node recipe with IP-Adapter and ControlNet, but no scene-by-scene beat sheet; character lock buried in prose. | 4 | 4 | 2 | 5 | 3 | 18 |
| 5 | Locked cat and sound, but tool chain is "use an AI video tool"; scenes are a mood board, not shots. | 4 | 4 | 4 | 1 | 3 | 16 |
| 6 | Strong visual look and camera language, but no character lock and no sound continuity; generic rain-cat story. | 4 | 1 | 1 | 3 | 5 | 14 |

**Winner: #1.** It is the only candidate that makes every shot start from the same verbatim LOCK, so the ear notch, sock count, tail tip and 3/4 profile cannot drift. The sound is a fixed bed and hum with per-scene dB, not a mood. The stack is a real handoff: Midjourney v7 keyframes with character and style refs and a fixed seed, Runway Gen-4 image-to-video with a locked camera and rain-only motion, Topaz, Resolve. Five scenes run street → alley → lantern → glow → dawn, each with rain percentage, hum level, camera and light. 994 characters, under the 1000 gate.
