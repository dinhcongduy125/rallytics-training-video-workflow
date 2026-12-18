# rallytics-training-video-workflow

**A gated workflow for making follow-along workout videos with AI video generation, so the AI does not get to invent the exercise.**

Built for [Rallytics](https://rallytics-app.web.app), a badminton app whose training section is a set of short conditioning drills for club players. **Work in progress**: this repository shows the process, its working papers and the results so far. Most documents are in Vietnamese, as written.

## The problem

AI video models draw a convincing athlete doing a *plausible* movement. Plausible is not correct. Our first five generated drill clips looked fine and passed every automated test, and a frame-by-frame review found that **none of the five fully matched the drill it was meant to show**:

| Clip | Drill says | Clip shows | Verdict |
|---|---|---|---|
| Skater Jump | Bound sideways, land on **one leg**, hold 2 s | Runs diagonally off the mat, never holds a landing | Redo |
| Pogo Jump | Fast hops on the toes, feet hip-width | Slow hop from a staggered stance, about 2 in 5 s | Redo |
| Wall Sit | Wall sit, **heels** raised | Sits correctly but appears to lift the toes | Redo |
| Lunge Hold | **Hold still** at 90°, front heel raised | Goes up and down, heel flat | Not the drill on the card |
| Cossack Squat | Low from side to side | Right direction, too shallow | Beginner level only |

The cause was the order of work: clips were generated from drill names first, doses and text were written around them afterwards, and nobody who knew the movement looked at the frames.

## The workflow

Seven steps in a fixed order, each with a gate someone must sign. A clip without a signed review at gate 4 does not go into the app.

| # | Role | Produces | Gate |
|---|---|---|---|
| 1 | Conditioning coach | **Drill card**: purpose, start and end pose, tempo, 3 to 5 things that must be visible, errors that must not appear, sides, dose at three levels, when to stop | A second, independent coach pass against published technique guidance, with sources |
| 2 | Content developer | **Clip script**: what is seen second by second, the camera angle that shows the card's checkpoints, loop length that fits the tempo, text, music, haptics | Coach signs: the script neither changes nor hides the movement |
| 3 | Designer | **Key-pose stills** and the layout around them | Coach checks every still against the card; stills are far cheaper than video |
| 4 | AI video | Clip generated at real speed | Coach checks a **frame sheet** point by point; one failed point means regenerate |
| 5 | Assembly | Clip + music + voice + cues | Six tests: would someone watch and follow? |
| 6 | Developer | Code built only from the approved package; doses in code come from the card | Coach checks frames again **in the app** (crop and mirroring can break a clip) |
| 7 | Founder | Tries it on a phone | Ships only if it passes |

## Results so far (18 December 2026)

| | |
|---|---|
| Curriculum | 4 blocks (Legs, Core, Shoulders, Arms & Grip), **24 drills**, 6 session types, an 8-week progression, mapped to 26 clips ([`docs/CURRICULUM.md`](docs/CURRICULUM.md)) |
| Drill cards through gate 1 | **5 of 24** (the Legs block's first five, in [`drills/`](drills/)) |
| Scripts through gate 2 | **1** (Lunge Hold) |
| Clips through gate 4 | **0** |
| Old clips audited | 5; 0 fully pass, 3 to redo |
| Doses corrected | every drill had been "10 sets × 45 s, 15 s rest"; now set by drill type, e.g. hops 6 × 10 s with 30 s rest, holds 3 per leg × 30 s alternating sides ([`docs/01-dose-review.md`](docs/01-dose-review.md)) |
| First scripted generation | One text-only attempt from the gate-2 script, about a minute, 12 credits of a plan already paid for: **passed 3 of the card's 5 checkpoints** (hips still, torso upright, feet on the mat), partly passed 1 (the heel rises but holds about 1 s instead of 3), 1 not checkable from the side. Not usable yet: 4 s long instead of 6, and a brand-like mark on the shorts ([review](drills/iso-lunge-heel/review.md)) |
| Cost estimate for 26 clips | about 2,600 to 3,900 credits on the first tool we used, unverified ([`docs/COST-ESTIMATE.md`](docs/COST-ESTIMATE.md)) |

The useful finding so far: writing the card and the script first changed the output. The same drill, prompted by name, gave a clip of the wrong exercise; prompted from the script, the first attempt got the core of the movement right.

## What is here

- [`docs/PIPELINE.md`](docs/PIPELINE.md): the workflow and the audit that led to it.
- [`docs/CURRICULUM.md`](docs/CURRICULUM.md), [`docs/SERIES-legs-4-weeks.md`](docs/SERIES-legs-4-weeks.md): the training plan the videos are mapped from, with the evidence behind each block and what has no evidence.
- [`drills/`](drills/): one folder per drill: `card.md` (gate 1), `script.md` (gate 2), `review.md` (who signed what, with sources and frame checks).
- [`docs/NAMING.md`](docs/NAMING.md): drill names (standard English names, no invented words).
- [`docs/02-experience-review.md`](docs/02-experience-review.md): the six tests for whether a workout is worth watching and following; [`docs/03-series-design.md`](docs/03-series-design.md): a multi-drill episode.
- [`skills/`](skills/): the three roles as Claude Code skills (`sport-conditioning-coach`, `workout-content-developer`, `workout-video-researcher`) with their reference notes.
- [`tools/frame_sheet.sh`](tools/frame_sheet.sh): cuts the 12-frame sheet used at gates 4 and 6 (needs ffmpeg). [`tools/audio/`](tools/audio/): cuts one licensed track into three same-length layers so an app can change the music's energy by volume alone.
- [`docs/ai-video-notes.md`](docs/ai-video-notes.md): what we learned prompting video models.

Not here: the generated clips, the app, and anything showing real players. The skills and documents mention paths inside the private app repository (`ios/…`, `docs/…`); those files are not published.

## Caveats

The coach and content roles are AI roles built from published guidelines, not certified professionals. The doses are proposals: have a qualified strength and conditioning coach or physiotherapist review the cards before giving them to the public. Core and grip blocks rest on common practice, not on trials in badminton players, and the curriculum says so. Trend figures in the researcher's notes come largely from marketing vendors and are marked as such.

## Licence

[PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/). For commercial use, ask first.
