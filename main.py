#!/usr/bin/env python3
"""Emit the Baccarat Rouge 540 home-recipe entry.

Writes entry.txt to /output/entry.txt after checking the gate
(UTF-8 text, 1-1000 characters) and the brief's required content:
the nine public notes (saffron, jasmine; amberwood, ambergris;
fir balsam, cedar, sugar cane, ambroxan, oakmoss), measurable
proportions, mixing order, dilution to a wearable strength,
maceration, and apply/store notes.

Formula logic (gram-exact): 3.00 g aromatics weighed on a 0.01 g
scale, architecture top 40 / heart 21 / base 39 by active weight,
diluted to 15.00 g = 20% EDP. Every restricted material finishes
under its IFRA category-4 cap (51st Amendment dataset): safranal
0.008% (cap 0.012%; stricter 0.01% lot cap keeps 13% margin after
a +0.01 g scale error), jasmine grandiflorum absolute 0.37% (cap
0.46% conservative lot certificate), Amberwood F 1.1% (cap 1.5%),
cedarwood Virginia 1.2% (cap 3.75%), Iso E Super 3.1% (cap 20%).
The saffron spine is two-layer: safranal plus Safraleine (0.100%
finished, 0.50% of concentrate — mid Givaudan 0.1-3% use level,
no IFRA category-4 restriction), so the opening gains
saffron-leather body while safranal stays under its cap. The
oakmoss note is Veramoss 0.7% (no IFRA restriction, atranol-free
per SDS); natural oakmoss (cap 0.10%) is omitted. Trace actives
are weighed as stocks (safranal / Safraleine 1%, ethyl maltol /
jasmine / fir balsam 10%, made warm) so every weighing is
>= 0.10 g. Two-stage maceration: 7-day sealed concentrate rest,
then dilution and 3 weeks, chill + cold filter, crystal remedy.
"""
from pathlib import Path

GATE_MIN, GATE_MAX = 1, 1000
REQUIRED = ["saffron", "jasmine", "amberwood", "ambergris", "fir",
            "cedar", "maltol", "ambroxan", "veramoss",
            "macerat", "20%", "patch", "flammable", "store"]
# material -> (active g, weighed g, stock % or None)
FORMULA = {
    "Hedione": (1.13, 1.13, None),
    "Jasmine absolute": (0.055, 0.55, 10),
    "Safranal": (0.0012, 0.12, 1),
    "Safraleine": (0.015, 1.50, 1),
    "Iso E Super": (0.47, 0.47, None),
    "Amberwood F": (0.16, 0.16, None),
    "Ambroxan": (0.76, 0.76, None),
    "Cedarwood Virginia": (0.18, 0.18, None),
    "Veramoss": (0.10, 0.10, None),
    "Ethyl Maltol": (0.07, 0.70, 10),
    "Fir balsam absolute": (0.06, 0.60, 10),
}
FINISHED_G = 15.00
IFRA_CAT4_CAP = {"Safranal": 0.012, "Jasmine absolute": 0.46,
                 "Amberwood F": 1.5, "Cedarwood Virginia": 3.75,
                 "Iso E Super": 20.0}  # % of finished product

def verify_formula() -> None:
    actives = sum(a for a, _, _ in FORMULA.values())
    weighed = sum(w for _, w, _ in FORMULA.values())
    if abs(actives - 3.00) > 0.005:
        raise SystemExit(f"actives sum to {actives:.4f} g, not 3.00 g")
    if abs(actives / FINISHED_G - 0.20) > 0.001:
        raise SystemExit("finished concentration is not 20%")
    if weighed > FINISHED_G:
        raise SystemExit("weighed mass exceeds finished batch")
    for mat, (a, w, s) in FORMULA.items():
        if s and abs(w * s / 100 - a) > 1e-9:
            raise SystemExit(f"{mat}: stock math broken")
        if w < 0.10:  # 0.10 g = 10 scale steps; only uncapped Veramoss sits here
            raise SystemExit(f"{mat}: weighing {w} g too small for 0.01 g scale")
    for mat, cap in IFRA_CAT4_CAP.items():
        a, w, s = FORMULA[mat]
        pct = a / FINISHED_G * 100
        if pct > cap:
            raise SystemExit(f"{mat} finishes at {pct:.3f}%, over IFRA cat-4 cap {cap}%")
        a_err = a + (0.01 * s / 100 if s else 0.01)  # +1 scale step
        if a_err / FINISHED_G * 100 > cap:
            raise SystemExit(f"{mat}: +0.01 g scale error breaches cap {cap}%")
    top = FORMULA["Hedione"][0] + FORMULA["Jasmine absolute"][0] + FORMULA["Safranal"][0] + FORMULA["Safraleine"][0]
    heart = FORMULA["Iso E Super"][0] + FORMULA["Amberwood F"][0]
    base = actives - top - heart
    arch = (round(top / actives * 100), round(heart / actives * 100), round(base / actives * 100))
    if arch != (40, 21, 39):
        raise SystemExit(f"architecture {arch} != stated 40/21/39")

def entry_text() -> str:
    text = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit(f"entry is {len(text)} characters; gate allows {GATE_MIN}-{GATE_MAX}")
    low = text.lower()
    missing = [r for r in REQUIRED if r.lower() not in low]
    if missing:
        raise SystemExit(f"entry lost required brief content: {missing}")
    verify_formula()
    for fragment in ("3.00g actives(.01g)", "=15g", ".008/.012",
                     ".37/.46", "1.1/1.5", "cedar1.2/3.75",
                     "Veramoss0.7+Safraleine.10", "(oakmoss)", "(sugar)",
                     "Top40%:", "Heart21%", "Base39%", "Hedione classic",
                     "grandifl.", "decant30ml+3g alc/15g=16.7%", "clear cool",
                     "Safraleine1%1.5g", "safranal+Safraleine last",
                     "coolest/AC22C", "crystals?warm,filter",
                     "lot<cap?max=cap×15÷stock%"):
        if fragment not in text:
            raise SystemExit(f"entry lost its exact math ({fragment})")
    return text

def main() -> None:
    text = entry_text()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")

if __name__ == "__main__":
    main()
