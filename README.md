# rallytics-training-video-workflow

How [Rallytics](https://rallytics-app.web.app), a badminton app, makes short follow-along workout videos with AI video generation, without letting the AI invent the exercise.

**Status: work in progress.** The pipeline below was written on 18 December 2026, after a review found that none of our first five AI-generated drill clips fully matched the drill it was meant to show. One drill (Lunge Hold) has passed gates 1 and 2; no clip has passed gate 4 yet. This repository shows the process and its working papers, not finished results. Most documents are in Vietnamese, as written.

## The idea

AI video models draw a convincing athlete doing a plausible movement. Plausible is not correct: our first clips showed a "single-leg bound and stick" that never stuck a landing, and an "isometric lunge" that went up and down. They looked fine and passed every automated test, because nothing checked the movement itself.

So the order is fixed, and each step has a gate someone must sign:

| # | Role | Produces | Gate |
|---|---|---|---|
| 1 | Conditioning coach | **Drill card**: purpose, start and end pose, tempo, 3 to 5 things that must be visible, errors that must not appear, sides, dose at three levels, when to stop | Product owner approves the drill list |
| 2 | Content developer | **Clip script**: what is seen second by second, camera angle that shows the card's checkpoints, loop length that fits the tempo, text, music, haptics | Coach signs: the script neither changes nor hides the movement |
| 3 | Designer | **Key-pose stills** (start, middle, end) and the layout around them | Coach checks every still against the card. Stills are far cheaper than video, so errors are caught here |
| 4 | AI video | Clip generated from the approved stills, at real speed | Coach checks a **frame sheet** point by point. One failed point means regenerate |
| 5 | Assembly | Clip + music + voice + cues | Content developer's six tests (would someone watch and follow?) |
| 6 | Developer | Code built only from the approved package; doses in code come from the card | Simulator tests; coach checks frames again **in the app** (crop and mirroring can break a clip) |
| 7 | Founder | Tries it on a phone | Ships only if it passes |

A clip without a signed review at gate 4 does not go into the app.

## What is here

- `docs/PIPELINE.md`: the pipeline, and the frame-by-frame findings that led to it.
- `drills/iso-lunge-heel/`: the first drill through the gates: `card.md` (step 1), `script.md` (step 2), `review.md` (who signed what, with sources).
- `docs/NAMING.md`: how drills are named (standard English names, no invented words).
- `docs/01-dose-review.md`: why "10 sets of 45 s for every drill" was wrong, and doses by drill type.
- `docs/02-experience-review.md`: the six tests for whether a workout is worth watching and following.
- `docs/03-series-design.md`: design of a multi-drill episode and a four-week series.
- `skills/`: the three roles as Claude Code skills (`sport-conditioning-coach`, `workout-content-developer`, `workout-video-researcher`), with their reference notes and sources.
- `tools/frame_sheet.sh`: cuts the 12-frame sheet used at gates 4 and 6 (needs ffmpeg).
- `tools/audio/`: cuts one licensed track into three same-length layers (calm, groove, lift) so an app can change the music's energy by volume alone.
- `docs/ai-video-notes.md`: what we learned prompting the video model.

Not here: the generated clips, the app, and anything showing real players. The skills and documents mention file paths inside the private app repository (`ios/…`, `docs/…`); those files are not published.

## Caveats

The coach and content roles are AI roles built from published guidelines, not certified professionals. The doses are proposals; have a qualified strength and conditioning coach or physiotherapist review drill cards before giving them to the public. Trend figures in the researcher's notes come largely from marketing vendors and are marked as such.

## Licence

[PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/). For commercial use, ask first.
