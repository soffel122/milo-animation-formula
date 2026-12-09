import os

ENTRY = """MILO THE ORANGE CAT AND THE RAIN LANTERN — SCENE-LOCKED FORMULA
LOCKED: Milo, small orange tabby, cream belly, amber eyes, crooked left ear; round paper rain lantern, warm gold glow, carried on a bamboo pole; rainy cobblestone alley at blue hour; soft 3D Pixar style, gold-vs-blue palette, shallow depth of field. Never re-roll.
SCENES: 1) Wide — Milo enters the dark alley, lantern swinging, slow push-in. 2) Close — lantern light in his eyes, rain on whiskers, static camera. 3) Medium — Milo sets the lantern down, glow spreads over puddles, low orbit. 4) Wide — alley lit, Milo curls beside the lantern, crane up.
SOUND: soft rain throughout, one low music-box note per cut, distant thunder once.
WORKFLOW: stills in Midjourney with locked character reference, animate in Runway Gen-4 at 24fps, 5s per shot, motion brush on lantern and rain only, upscale in Topaz, grade in DaVinci Resolve (teal shadows, warm highlights).
"""

os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
