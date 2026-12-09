# Scene-Locked: The Milo Animation Formula

[![Scene-Locked: The Milo Animation Formula](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/tranquilnaturevista-code/milo-animation-formula-lock/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/tranquilnaturevista-code/milo-animation-formula-lock/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the [make.fun bounty "Scene-Locked: The Milo Animation Formula"](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) ($2 pool, 3 paid places, free to enter). A studio-ready AI-animation formula for "Milo the Orange Cat and the Rain Lantern" that holds character, sound and visual quality steady scene after scene, judged head to head on character lock, sound lock, concrete workflow/settings and visual quality.

## The formula

`main.py` writes this 997-character text to `/output/entry.txt`:

> LOCK verbatim every shot:'Milo,small round orange tabby,cream muzzle/chest/paws,3 forehead stripes,teal eyes,nicked left ear,red collar+brass bell,2.5-head proportions,2D storybook,ink outline'+ref sheet(front/side/3-4)character ref wt.85.
> TEMPLATE:[LOCK]+[action]+'rainy indigo street,wet cobbles,amber lantern glow,35mm,slow push-in,volumetric rain,painterly' NEG:extra limbs,morphing stripes/collar,photoreal,text,flicker.
> FLOW:storyboard6;Flux stills seed4217 16:9 approve vs ref;Kling image-to-video 5s/shot motion3/10 creativity.3 start+end=stills;reject drift,regen same seed;Topaz1080p24,DaVinci teal-amber LUT,grain12%.
> SOUND:same rain-18dB,piano+music-box C-E-G,lantern hum220Hz+bell,no dialogue;Milo mews S3/S6,same take.
> SCENES:S1 rainy street,Milo shakes under awning;S2 follows pawprints,bell rings;S3 finds unlit lantern in puddle,mews;S4 nudges it,hum starts,core flickers;S5 carries it home,reflections guide;S6 doorstep close-up,glow warms chest,rain eases,motif resolves,hold2s.

Each block carries one judged element: the verbatim character lock with ref sheet and reference weight, the prompt template with negative prompt, the workflow/tool chain with concrete settings (fixed seed, motion/creativity, start+end frames, drift rejection, upscale/LUT/grain), the sound lock (rain level, motif, lantern hum, reused mew take), and the six-scene application from the first rainy street to the lantern's glow.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Needs Python 3, nothing to install. The program validates the 1–1,000 character gate itself, writes the file, then reads it back to prove it holds exactly that text.
