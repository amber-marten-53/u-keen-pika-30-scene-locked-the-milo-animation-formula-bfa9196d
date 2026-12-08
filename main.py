#!/usr/bin/env python3
"""Write the Milo animation formula to /output/entry.txt."""

from pathlib import Path

ENTRY = """Milo & the Rain Lantern
LOCK (prepend each): Milo = burnt-orange tabby, white socks, notched left ear, amber eyes, white-tip striped tail, 24cm shoulder, 3/4 left profile. World = wet alley, teal rain, sodium-orange lantern; 35mm anamorphic, shallow DOF, 3% grain. Sound = rain bed -20 LUFS, 180Hz lantern hum, cello/music-box 72 BPM, no dialogue, soft chirps.
STACK: Midjourney v7 frames (--cref Milo_sheet.png --sref lookbook.png --ar 16:9 --style raw --seed 8842) -> Runway Gen-4 i2v, 10s, camera lock, rain motion, seed 8842 -> Topaz 4x -> Resolve 24fps Rec.709.
SCENES: 1 Street: wide, Milo under awning, lantern far; rain 100%, hum -24dB. 2 Alley: low track, Milo circles lantern; rain 80%, hum -20dB. 3 Lantern: macro paw on glass, glow on fur; rain 60%, hum -16dB. 4 Glow: reverse dolly, Milo in warm pool, cello full; rain 30%, hum -12dB. 5 Dawn: wide, rain stops, lantern out, Milo looks back; silence, one chirp.
Prompt = LOCK + scene; reject wrong ear notch, socks or lantern shape."""

assert 0 < len(ENTRY) <= 1000, "the gate accepts 1-1000 UTF-8 characters"
assert "LOCK" in ENTRY and "Rain Lantern" in ENTRY, "keep the lock and the story"

OUT = Path("/output/entry.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(ENTRY, encoding="utf-8")
print(ENTRY)
