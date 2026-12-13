from os import environ
from pathlib import Path
text = """Orange Rose, Patchouli Spine — 10 ml inspired-by spray
Weigh 2.00 g concentrate (0.01 g scale; 1 drop ≈0.04 g), %/grams:
Base first: patchouli 18/.36, white musk 14/.28, vanilla 8/.16, vetiver 6/.12.
Heart: May rose 16/.32, jasmine 12/.24, lychee 6/.12.
Top last: Sicilian orange 12/.24, bergamot 8/.16. Total 100%/2.00 g.
Cap in glass, rest dark 48 h; add 8 ml perfumer's alcohol (20%), rest 7 days, shake daily. Patch-test 24 h on inner elbow; avoid eyes, broken skin, flame; obey each oil's IFRA/SDS leave-on limit.
Wear: citrus sparkle 0–20 min, rose-jasmine-lychee 20 min–3 h, patchouli-musk-vanilla trail 3–8 h.
Fix: sharp +vanilla .04 g; sweet +vetiver .04 g; fades +musk .08 g, rest 3 days; earthy +orange .08 g. Label date/batch, use in 6 months. Oils: Eden Botanicals."""
out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(text, encoding="utf-8")
