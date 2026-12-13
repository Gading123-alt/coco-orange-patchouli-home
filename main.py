import os

ENTRY = (
    "Orange-Patchouli Home Perfume (inspired-by, not a copy). In a clean 10 ml "
    "vial on a 0.01 g scale, add the base first: patchouli oil 0.84 g (28%), "
    "vanilla oleoresin 0.42 g (14%), vetiver 0.27 g (9%), white-musk fragrance "
    "oil 0.27 g (9%). Heart: rose absolute 10% 0.45 g (15%), jasmine absolute "
    "10% 0.30 g (10%), lychee fragrance oil 0.15 g (5%). Top last: bergamot "
    "0.18 g (6%), sweet orange 0.12 g (4%). Total 3.00 g = 100%. Swirl, rest "
    "48 hours in the dark, then stir into 17 ml perfumer's alcohol (15% "
    "strength), rest 7 days, shaking daily. Wear: orange-bergamot sparkle "
    "0-15 min, rose-jasmine-lychee 1-3 h, patchouli-vanilla-musk 6-8 h. "
    "Too sharp? Add 0.15 g vanilla. Too sweet? Add 0.10 g vetiver. "
    "Label it with the date. Patch-test first; keep off broken skin."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
