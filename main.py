#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes a 997-character AI-animation formula for "Milo the Orange Cat
and the Rain Lantern" to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The 1,000-character gate forces compression, so each block carries one
judged element: a verbatim character lock (design, proportions, ref
sheet, reference weight) repeated every shot; a prompt template with
negative prompt; a concrete workflow/tool chain with settings (Flux
stills at a fixed seed, Kling image-to-video with motion/creativity
and start+end frames, drift rejection, Topaz/DaVinci finish); a sound
lock (rain bed level, motif, lantern hum, reused mew take); and a
six-scene application from the first rainy street to the lantern's
glow on the doorstep.
"""

import os
import sys

ENTRY = """LOCK verbatim every shot:'Milo,small round orange tabby,cream muzzle/chest/paws,3 forehead stripes,teal eyes,nicked left ear,red collar+brass bell,2.5-head proportions,2D storybook,ink outline'+ref sheet(front/side/3-4)character ref wt.85.
TEMPLATE:[LOCK]+[action]+'rainy indigo street,wet cobbles,amber lantern glow,35mm,slow push-in,volumetric rain,painterly' NEG:extra limbs,morphing stripes/collar,photoreal,text,flicker.
FLOW:storyboard6;Flux stills seed4217 16:9 approve vs ref;Kling image-to-video 5s/shot motion3/10 creativity.3 start+end=stills;reject drift,regen same seed;Topaz1080p24,DaVinci teal-amber LUT,grain12%.
SOUND:same rain-18dB,piano+music-box C-E-G,lantern hum220Hz+bell,no dialogue;Milo mews S3/S6,same take.
SCENES:S1 rainy street,Milo shakes under awning;S2 follows pawprints,bell rings;S3 finds unlit lantern in puddle,mews;S4 nudges it,hum starts,core flickers;S5 carries it home,reflections guide;S6 doorstep close-up,glow warms chest,rain eases,motif resolves,hold2s."""


def main():
    text = ENTRY
    # Revision pass: guard every judged block, not just the length gate,
    # so a truncated edit can never ship a formula missing its lock,
    # template, workflow, sound lock or scene application.
    for block in ("LOCK", "TEMPLATE", "FLOW", "SOUND", "SCENES"):
        if block not in text:
            print("gate failure: missing %s block" % block, file=sys.stderr)
            sys.exit(1)
    if not text.strip() or not 1 <= len(text) <= 1000:
        print("gate failure: need 1-1000 non-blank characters, got %d"
              % len(text), file=sys.stderr)
        sys.exit(1)
    out_dir = os.path.abspath(os.environ.get("OUTPUT_DIR", "/output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(written.encode("utf-8"))))


if __name__ == "__main__":
    main()
