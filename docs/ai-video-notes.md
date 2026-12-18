# Notes on generating drill clips with an AI video model

From making the first clips (Kling, December 2026). These are observations from a handful of attempts, not rules.

- **Give the model poses, not a name.** A drill's name ("skater bound") gets a plausible athletic movement, not the drill. Build the end poses as still pictures first, have the coach approve them, and pass them as first frame, key frame and last frame.
- **Loop on a held position.** For a seamless loop the first and last frame are the same picture; choose the pose the athlete holds, not a standing pose, or every loop adds a stand-up that isn't part of the drill.
- **Match the loop length to the tempo.** A bound with a two-second hold on each side does not fit in five seconds. Decide the tempo on the drill card, then the clip length.
- **Say exactly which part of the foot moves.** "Heel raise" produced lifted toes. "Tiptoe, toes stay on the mat" was closer. Check the feet in a close-up crop of the frames.
- **Never slow a clip down afterwards** to fit a tempo: half-speed movement looks wrong at once.
- **Synthetic breathing and effort sounds came out badly** (fake, or worse). We removed them.
- **Keep the athlete inside a visible mark** (a mat). If the feet leave it, the framing or the movement has drifted.
- **Automated tests will not catch any of this.** Only a person who knows the movement, looking at frames against a checklist, does.
