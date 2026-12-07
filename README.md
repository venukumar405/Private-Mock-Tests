# Private Mock Tests

Mock tests copied from other institutes' papers (IACE, …), kept separate from the TG PC Free Mocktest site.
Every test: 200 questions, 3 hours, +1 for a correct answer, −0.2 for a wrong one, 0 for unattempted. The answer key shows only after submitting.

## Adding a test
1. Transcribe the paper into `tools/papers/<name>/q_*.py` (one tuple per question: number, question text, four options) and the key into `key.py` (`KEY` list and subject `RANGES`).
2. Build: `python3 tools/build.py tools/papers/<name> <name>.html "<Title>" "pvt-<name>" private`
3. Add the file to the `TESTS` list in `index.html`.
