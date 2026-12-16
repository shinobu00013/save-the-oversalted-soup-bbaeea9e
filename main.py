"""Save the Oversalted Soup: a tasting-ladder rescue plan.

Writes the entry text to /output/entry.txt (falling back to ./entry.txt
when /output is not writable, e.g. a local test run).
"""

import os

ENTRY = """1. Four cups, 100 ml soup each; add 0, 25, 50, 75 ml hot water. Cool 2 minutes to serving warmth.
2. Shuffle, taste blind, bread and water between sips. First right-tasting cup sets ratio; interpolate between neighbours. Still salty at 75 ml? Test 100, 125 ml.
3. Biggest pot: add hot water at that ratio (1.05 litres per 3 litres), 300 g grated potato and carrot; simmer 10 minutes.
4. Add 1 tablespoon olive oil, 1 teaspoon lemon juice, handful chopped herbs; simmer 2 minutes.
5. Mini-ladder: cup as-is beside cup plus 10 ml water per 100 ml; adjust once, serve.
Why it works: measured dilution cuts salt by a known fraction, landing right first time, nothing wasted.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    words = len(text.split())
    assert words <= 120, f"entry is {words} words, over the 120-word limit"
    assert 1 <= len(text) <= 780, f"entry is {len(text)} characters, outside 1-780"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(f"wrote {path}: {words} words, {len(text)} characters")


if __name__ == "__main__":
    main()
