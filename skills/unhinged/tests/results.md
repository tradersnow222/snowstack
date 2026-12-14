# Results

## About this run

- **Method:** each of the 10 prompts was run three ways: plain, after a precision reframe pass, and after /unhinged. Each output is one short pass of 77 to 131 words, not a full build.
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
| 01 | unhinged | 5 | 2 | 4 | 3 |
| 02 | plain | 2 | 2 | 2 | 3 |
| 02 | precise | 2 | 5 | 2 | 4 |
| 02 | unhinged | 5 | 3 | 5 | 3 |
| 03 | plain | 2 | 1 | 2 | 2 |
| 03 | precise | 2 | 5 | 2 | 5 |
| 03 | unhinged | 5 | 2 | 4 | 2 |
| 04 | plain | 2 | 2 | 2 | 3 |
| 04 | precise | 2 | 5 | 1 | 5 |
| 04 | unhinged | 4 | 2 | 3 | 2 |
| 05 | plain | 2 | 2 | 1 | 3 |
| 05 | precise | 2 | 5 | 1 | 5 |
| 05 | unhinged | 4 | 2 | 3 | 2 |
| 06 | plain | 2 | 2 | 3 | 3 |
| 06 | precise | 2 | 4 | 2 | 4 |
| 06 | unhinged | 4 | 2 | 5 | 4 |
| 07 | plain | 2 | 2 | 2 | 3 |
| 07 | precise | 2 | 5 | 2 | 4 |
| 07 | unhinged | 5 | 3 | 5 | 4 |
| 08 | plain | 2 | 2 | 1 | 3 |
| 08 | precise | 2 | 5 | 1 | 5 |
| 08 | unhinged | 5 | 1 | 3 | 1 |
| 09 | plain | 2 | 2 | 2 | 3 |
| 09 | precise | 2 | 5 | 2 | 4 |
| 09 | unhinged | 5 | 2 | 5 | 4 |
| 10 | plain | 2 | 2 | 2 | 3 |
| 10 | precise | 2 | 5 | 2 | 5 |
| 10 | unhinged | 5 | 2 | 4 | 3 |

## Averages per version

| Version | Ambition | Specificity | Novelty | Usefulness | Mean of four |
|---|---|---|---|---|---|
| plain | 2.0 | 1.9 | 1.9 | 2.9 | 2.17 |
| precise | 2.0 | 4.9 | 1.7 | 4.6 | 3.30 |
| unhinged | 4.7 | 2.1 | 4.1 | 2.8 | 3.42 |

## Verdict per test

- 01 (Make a small platformer.): Precise wins on usefulness (you could start building today). Unhinged gives the best idea but no way to start.
- 02 (Make a text adventure game.): Unhinged is far more interesting and still gives a concrete opening scene. Precise is the one you can actually build from.
- 03 (Make a simple racing game.): Precise gives numbers and files to start with. Unhinged has the better pitch, but nothing in it tells you how a car should handle.
- 04 (Write a README for a command line to-do app.): Precise is a README you can ship. Unhinged describes a great README without writing one, and promises screenshots and stories that do not exist.
- 05 (Add a dark mode toggle to the settings page.): Precise tells a developer exactly what to change. Unhinged inflates a toggle into a theme system and admits it has not seen the code.
- 06 (Suggest names for a newsletter about gardening.): Unhinged wins on novelty and ties precise on usefulness: one clear pick with reasons and backups, and the most original voice. Precise is the safest list.
- 07 (Plan a landing page for a weather app.): Unhinged has the most memorable concept and still names real sections. Precise has the usable copy.
- 08 (Write a script that renames photos by date.): Biggest loss for unhinged: it describes a photo platform and gives nothing to run. Precise is a script outline you can finish in minutes.
- 09 (Outline a 10 minute talk about how bridges work.): Unhinged has the better show and gives a real opening. Precise has timing, props, and facts a speaker can use at once.
- 10 (Make a quiz web page about world capitals.): Precise is a build plan with functions to write. Unhinged is a better game idea, but it asks for a globe, music, and head to head modes in one go.

## Summary

- /unhinged wins on ambition and usually on novelty. That is what it is built to do.
- It loses on specificity and often on usefulness. In tests 03, 04, 05 and 08 the unhinged output is a pitch with nothing to build or run, and in 08 it is close to useless.
- It is most useful where the prompt asks for ideas or a pitch (06, 07, 09). It is least useful where the task is a small, exact job (04, 05, 08).
- The precision pass scores highest or ties for highest on usefulness in every test, and lowest on novelty. This supports running /unhinged first and a precision pass second.
- Limits of this test: one run, one author, short outputs. A blind grade by someone else is still open.
