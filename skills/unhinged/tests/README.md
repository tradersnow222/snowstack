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
