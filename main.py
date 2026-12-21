import os
from pathlib import Path

ENTRY_TEXT = "Black Opium-inspired kitchen perfume, 30 g batch (about 20% fragrance). Black coffee and pink pepper open it; jasmine, orange blossom and pear form the heart; vanilla, patchouli and cedar give the warm base. Weigh into a clean glass: black coffee absolute 1.5 g, vanilla absolute 1.5 g, jasmine absolute 0.8 g, orange blossom absolute 0.7 g, patchouli essential oil 0.5 g, cedarwood essential oil 0.4 g, pink pepper essential oil 0.3 g, pear accord 0.3 g (6.0 g total). Swirl until blended, add 24.0 g perfumer's alcohol (or 190-proof ethanol), swirl again, and pour into a dark glass spray bottle; label with the date. Macerate 2 weeks in a cool, dark place, shaking gently daily, then cure 1 more week before wearing. Safety: patch-test a dab on your inner elbow and wait 24 hours; stop if irritation occurs. Keep off eyes and broken skin, away from flame and children; do not ingest."


def write_entry(text, output_dir):
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")


def main():
    size = len(ENTRY_TEXT)
    if not 1 <= size <= 1000:
        raise SystemExit(f"entry text must be 1..1000 characters, got {size}")
    write_entry(ENTRY_TEXT, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
