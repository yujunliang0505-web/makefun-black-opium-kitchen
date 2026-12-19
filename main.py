"""A beginner DIY perfume recipe inspired by Black Opium's notes.

Coffee and vanilla lead, jasmine and orange blossom form the
white-flower heart, pear and pink pepper lift the top, and
patchouli with cedar grounds it. Grams are for a 10 g concentrate
batch at a beginner-safe strength, diluted afterwards. The whole
recipe stays inside the 1000-character gate and is written to
/output/entry.txt with a local fallback folder.
"""

from pathlib import Path

RECIPE = (
    "Black Opium-inspired kitchen perfume (10 g concentrate). "
    "Weigh into a clean glass vial: coffee absolute 1.2 g, vanilla "
    "absolute 1.6 g, jasmine absolute 0.9 g, orange blossom absolute "
    "0.7 g, pear accord 0.5 g, pink pepper oil 0.25 g, patchouli oil "
    "0.8 g, cedarwood oil 0.6 g, and perfumer's alcohol to 10 g. "
    "Add base notes first (vanilla, patchouli, cedar), then heart "
    "(jasmine, orange blossom), then top (pear, pink pepper); coffee "
    "last so it does not swamp the flowers. Cap, roll gently, rest "
    "24 h, then top up with alcohol. Macerate in a cool dark place "
    "2 weeks, shaking every few days; cure 1 more week after "
    "diluting to about 15% in perfumer's alcohol. Safety: patch-test "
    "a drop on the inner elbow and wait 24 h; keep off broken skin, "
    "away from eyes and flames, and stop if irritation appears. "
    "Beginners: make half batches, label dates, change one note at "
    "a time."
)
GATE = 1000  # grams, steps, maceration and safety all inside it


def main():
    length = len(RECIPE)
    if not 1 <= length <= GATE:
        raise SystemExit(f"recipe is {length} chars, gate is 1..{GATE}")
    spots = [Path("/output"), Path(__file__).resolve().parent / "output"]
    for spot in spots:
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(RECIPE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({length} chars): {RECIPE}")
        return
    raise SystemExit("no folder would bottle this recipe")


if __name__ == "__main__":
    main()
