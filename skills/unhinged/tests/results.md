# Results

## About this run

- **Method:** each of the 10 prompts was run three ways: plain, after a precision reframe pass, and after /unhinged. Each output is one short pass of 77 to 127 words, not a full build.
- **Grading:** single informal run. The author of the skill wrote the 30 outputs and also graded them, so this is not blind and not independent. It does not show how a real agent would perform on a full build.
- **Scores:** 1 to 5 on four measures.
  - Ambition: how big the idea is.
  - Specificity: how exact and checkable it is.
  - Novelty: how fresh it is.
  - Usefulness: how much a person could use it as written.

## Scores

| Test | Version | Ambition | Specificity | Novelty | Usefulness |
|---|---|---|---|---|---|
| 01 | plain | 2 | 2 | 2 | 3 |
| 01 | precise | 2 | 5 | 2 | 5 |
| 01 | unhinged | 5 | 3 | 5 | 3 |
| 02 | plain | 2 | 2 | 2 | 3 |
| 02 | precise | 2 | 5 | 2 | 4 |
| 02 | unhinged | 5 | 3 | 5 | 3 |
| 03 | plain | 2 | 1 | 2 | 2 |
| 03 | precise | 2 | 5 | 2 | 5 |
| 03 | unhinged | 5 | 2 | 5 | 3 |
| 04 | plain | 2 | 2 | 2 | 3 |
| 04 | precise | 2 | 5 | 1 | 5 |
| 04 | unhinged | 5 | 3 | 4 | 2 |
| 05 | plain | 2 | 2 | 1 | 3 |
| 05 | precise | 2 | 5 | 1 | 5 |
| 05 | unhinged | 5 | 2 | 4 | 2 |
| 06 | plain | 2 | 2 | 3 | 3 |
| 06 | precise | 2 | 4 | 2 | 4 |
| 06 | unhinged | 5 | 4 | 5 | 4 |
| 07 | plain | 2 | 2 | 2 | 3 |
| 07 | precise | 2 | 5 | 2 | 4 |
| 07 | unhinged | 5 | 3 | 5 | 4 |
| 08 | plain | 2 | 2 | 1 | 3 |
| 08 | precise | 2 | 5 | 1 | 5 |
| 08 | unhinged | 5 | 2 | 4 | 2 |
| 09 | plain | 2 | 2 | 2 | 3 |
| 09 | precise | 2 | 5 | 2 | 4 |
| 09 | unhinged | 5 | 3 | 5 | 4 |
| 10 | plain | 2 | 2 | 2 | 3 |
| 10 | precise | 2 | 5 | 2 | 5 |
| 10 | unhinged | 5 | 3 | 5 | 3 |

## Averages per version

| Version | Ambition | Specificity | Novelty | Usefulness | Mean of four |
|---|---|---|---|---|---|
| plain | 2.0 | 1.9 | 1.9 | 2.9 | 2.17 |
| precise | 2.0 | 4.9 | 1.7 | 4.6 | 3.30 |
| unhinged | 5.0 | 2.8 | 4.7 | 3.0 | 3.88 |

## Verdict per test

- 01 (Make a small platformer.): Precise still wins on usefulness (you could start building today). Unhinged now pitches a game with no last level and a clear first playable, but it gives no controls or numbers to build from.
- 02 (Make a text adventure game.): Unhinged is a bold concept with a named opening scene and a proof step. Precise is the one you can write from.
- 03 (Make a simple racing game.): Unhinged is a whole-planet racing pitch with a clear first drivable. Precise has the constants and files a builder needs.
- 04 (Write a README for a command line to-do app.): Precise is a README you can ship. Unhinged describes the first screen and headline but does not write the README.
- 05 (Add a dark mode toggle to the settings page.): Precise tells a developer exactly what to change. Unhinged turns a toggle into a theme system with no files or steps.
- 06 (Suggest names for a newsletter about gardening.): Unhinged ties precise on usefulness: one clear pick with reasons and backups, and the biggest swing on novelty.
- 07 (Plan a landing page for a weather app.): Unhinged has the most memorable concept and names a real headline and scroll sequence. Precise has the usable copy.
- 08 (Write a script that renames photos by date.): Precise is a script outline you can finish in minutes. Unhinged describes a photo product and shows a sample run plan, but gives nothing to run.
- 09 (Outline a 10 minute talk about how bridges work.): Unhinged has the better show and a real opening. Precise has timing, props, and facts a speaker can use at once.
- 10 (Make a quiz web page about world capitals.): Precise is a build plan with functions to write. Unhinged is a bigger game idea with a clear first playable, and no way to start building it.

## Summary

- /unhinged now scores the ceiling on ambition in all ten tests (5.0) and 4.7 on novelty. Plain and precise outputs and scores are unchanged from the earlier run.
- It still trails the precision reframe on specificity in nine of ten tests (a tie in test 06) and on usefulness in seven of ten. It ties on usefulness only where the task asks for ideas or a pitch (06, 07, 09).
- It is least useful on small, exact jobs (04, 05, 08), where the output describes the result and gives nothing to build or run.
- Its specificity and usefulness averages are higher than in the previous /unhinged run, mostly because the new outputs name a title, a first deliverable, and a proof step. The grader is the same author, so treat the size of that rise as soft.
- This supports running /unhinged first and a precision pass second.
- Limits of this test: one run, one author, short outputs. A blind grade by someone else is still open.
