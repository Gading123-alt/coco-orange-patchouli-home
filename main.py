"""Coco-inspired home blend: writes the recipe to /output/entry.txt.

Stdlib only, deterministic. MAKEFUN_OUTPUT_DIR stands in for /output locally.
"""
import os
from pathlib import Path

RECIPE = """Orange Rose, Patchouli Spine — a Coco Mademoiselle-inspired spray to mix tonight, 30 ml. You need perfumer's alcohol (or vodka), essential oils, a dropper, a funnel; no lab gear.

Base first, so it anchors: 8 drops patchouli, 4 vetiver, 6 vanilla, 8 white musk fragrance oil. Heart: 10 May rose, 8 jasmine, 5 lychee fragrance oil. Top last, so it stays bright: 14 Sicilian orange, 12 bergamot. Top up with alcohol to 30 ml, cap, shake 30 seconds.

Rest dark 48 hours, shaking daily; wear day 3, best after a week. Two sprays last 4-6 hours. Patch-test first; keep off broken skin, out of sun after citrus.

Fixes: too sharp, add 2 vanilla; too sweet, add 2 bergamot; fades fast, add 2 patchouli, rest 2 more days. Label with the date: orange opens, rose and lychee bloom, patchouli stays."""

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
