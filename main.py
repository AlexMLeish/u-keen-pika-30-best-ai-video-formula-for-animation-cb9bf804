"""Entry program for Best AI Video Formula for Animation
(u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

Writes the chosen formula -- the MILO LOCK FORMULA, a compact repeatable
recipe for AI animation video built on Pika 2.2 + ElevenLabs + CapCut -- to
/output/entry.txt.

The formula (900 characters) names a fill-in prompt template, a five-step
workflow, the tool chain with exact settings, and the three locks the bounty
asks for -- character (sheet + fixed seed 90210 + reference image at
strength 0.8 in every prompt), sound (one ElevenLabs voice per character,
rain and piano beds at fixed dB levels, one mix for all scenes), and visual
quality (1080x1920, 24fps, one Pixar-style 3D look, soft warm light, warm
LUT, slow push-in only, motion 0.5) -- then applies it scene by scene to
the published Milo the Orange Cat and the Rain Lantern story (lantern
unlit in the rain; lantern lights warm gold, rain turns to sparkles;
shares the light with friends under one big umbrella), and ends with how
consistency carries from scene to scene (seed + sheet + ref + voice +
grade copied forward; last frame checked against the first before the
next scene is made).

Standard library only; the text is embedded below so the program needs no
other file. Paths resolve from the environment, never from the working
directory.
"""

import os

FORMULA = (
    "MILO LOCK FORMULA \u2014 Pika 2.2 + ElevenLabs + CapCut. TEMPLATE: "
    "'[CHAR] + [ACTION] + [LIGHT] + [CAMERA], Pixar 3D, 9:16, 24fps, 5s, "
    "seed 90210'. WORKFLOW: 1) sheet Milo: small orange tabby, big green "
    "eyes, blue knitted scarf; 2) still ref; 3) cast voices; 4) gen 5s "
    "scenes; 5) grade + mix. CHAR LOCK: same sheet + seed 90210 + ref "
    "image, strength 0.8, in every prompt. SOUND LOCK: Milo meow = "
    "ElevenLabs voice 'Milo' only; narrator warm, stability 0.45; rain bed "
    "-18dB, piano 60bpm -24dB, same mix all scenes. QUALITY LOCK: "
    "1080x1920, 24fps, one Pixar 3D style, soft warm light, warm LUT, slow "
    "push-in only, motion 0.5. S1: Milo walks in gentle rain, lantern "
    "unlit, low tracking. S2: lantern glows gold, rain turns sparkles, "
    "slow push-in. S3: shares light with friends under one big umbrella, "
    "wide. CARRY: seed + sheet + ref + voice + grade copied scene to "
    "scene; check last frame vs first before next."
)

# The five elements the brief requires, as short markers the gate check
# below looks for, so a truncated or edited formula fails loudly here
# instead of writing an invalid entry.
REQUIRED_MARKERS = (
    "TEMPLATE:",
    "WORKFLOW:",
    "CHAR LOCK:",
    "SOUND LOCK:",
    "QUALITY LOCK:",
    "S1:",
    "S2:",
    "S3:",
    "CARRY:",
)


def main():
    # Gate check (the brief's sealed scorer refuses entry.txt outside
    # 1-1000 chars): fail loudly here instead of writing an invalid entry.
    encoded = FORMULA.encode("utf-8")
    if not 1 <= len(FORMULA) <= 1000:
        raise SystemExit(f"formula is {len(FORMULA)} chars, must be 1-1000")
    if FORMULA.strip() == "":
        raise SystemExit("formula must not be only whitespace")
    for marker in REQUIRED_MARKERS:
        if marker not in FORMULA:
            raise SystemExit(f"formula is missing required element {marker}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORMULA)
    with open(path, "rb") as handle:
        if handle.read() != encoded:
            raise SystemExit("entry.txt does not match the formula")


if __name__ == "__main__":
    main()
