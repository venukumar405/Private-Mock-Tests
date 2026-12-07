# Private Mock Tests

Mock tests copied from other institutes' papers (IACE, I Rise, …), kept separate from the TG PC Free Mocktest site.
Every test: 200 questions, 3 hours, +1 for a correct answer, −0.2 for a wrong one, 0 for unattempted. The answer key shows only after submitting.

## Adding a test
1. Transcribe the paper into `tools/papers/<name>/q_*.py` (one tuple per question: number, question text, four options) and the key into `key.py` (`KEY` list and subject ranges).
2. Add explanations in `tools/papers/<name>/x_*.py`: `E = {n: ("explanation", ["point", "point", "point"])}`. They show after the test is submitted.
3. Build: `python3 tools/build.py tools/papers/<name> <name>.html "<Title>" "pvt-<name>" private`
4. Add one line for the test to the `TESTS` list at the top of `nav.js` (its third field is the section, e.g. "IACE" or "I Rise"; a new name makes a new section). The home-page sections and the Menu both read that list.

A key entry of 0 marks a question the official key cancelled (*): everyone gets +1 for it.
