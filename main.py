import os

ENTRY = (
    "Inspired-by Coco Mademoiselle, 10.00 g concentrate (0.01 g scale): "
    "patchouli 2.20 g (22%), white musk oil 1.50 g (15%), bergamot FCF "
    "1.80 g (18%), sweet orange 1.20 g (12%), jasmine 0.80 g (8%), "
    "vanilla 0.80 g (8%), vetiver 0.70 g (7%), rose 0.60 g (6%), lychee "
    "fragrance oil 0.40 g (4%) = 100%. Mix base, then heart, then citrus "
    "last so it stays bright; rest 14 days dark, shake daily. Add 40 g "
    "perfumer's alcohol (20% parfum), rest 7 more days, chill-filter. "
    "Opens Sicilian-orange/bergamot, blooms rose-jasmine-lychee, dries "
    "patchouli-vetiver-vanilla-musk for 6-8 h. Too sharp: +0.20 g musk, "
    "-0.20 g orange. Too sweet: +0.20 g patchouli, -0.20 g vanilla. "
    "Patch-test; keep off broken skin. Oils: Eden Botanicals; "
    "1 drop = 0.04 g if you have no scale."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
