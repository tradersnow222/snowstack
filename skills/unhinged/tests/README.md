# unhinged tests

This folder holds the test pack for the `/unhinged` skill.

## Files

| File | Contents |
|---|---|
| `prompts.md` | The 10 test prompts. Prompts 01 to 03 are game-building. |
| `outputs/` | 30 short outputs, one per prompt and version: `NN-plain.md`, `NN-precise.md`, `NN-unhinged.md`. Each file holds the prompt as run and the output. |
| `results.md` | Scores, averages, and a one-line verdict per test. Single run, graded by the author, so not blind. |
| `test_skill_text.py` | Offline checks of the skill text and the test pack. |

## Versions

- **plain**: the prompt as written.
- **precise**: the prompt after a precision reframe pass.
- **unhinged**: the prompt after `/unhinged`.

## Run

From the repository root:

```bash
python3 -m unittest discover -s skills/unhinged/tests -v
```

The tests run offline. They do not call a model or the network.

## Add a test

Contributions are welcome. To add a prompt to the test pack:

1. Add the prompt to `prompts.md` with the next number, for example `11.`.
2. Write the three versions of it: plain as written, after a precision reframe pass, and after `/unhinged`.
3. Save them as `outputs/NN-plain.md`, `outputs/NN-precise.md`, and `outputs/NN-unhinged.md`. Each file holds the rewritten prompt plus the output.
4. In `results.md`, score each version from 1 to 5 on ambition, specificity, novelty, and usefulness. Recompute the averages, and add a one-line verdict for the prompt.
5. Update the counts in `test_skill_text.py`, which currently expect 10 prompts, 30 outputs, and 30 score rows.
6. Run the tests with the command above.
