"""Draw accuracy by number of relations as an SVG line chart (no extra libraries).

Usage: python src/plot.py
Reads results/full/scored.csv, writes results/full/accuracy_by_hops.svg
"""

import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLORS = ["#2a6fdb", "#d94f30", "#2b9a66", "#8a5cd1"]

W, H = 640, 380
L, R, T, B = 60, 170, 30, 50   # margins


def main():
    rows = list(csv.DictReader(open(ROOT / "results/full/scored.csv", encoding="utf-8-sig")))
    acc = defaultdict(lambda: defaultdict(list))
    for r in rows:
        acc[(r["model"], r["lang"])][int(r["hops"])].append(r["correct"] == "True")
    hops = sorted({int(r["hops"]) for r in rows})
    models = sorted({r["model"] for r in rows})

    def x(h):
        return L + (h - hops[0]) * (W - L - R) / max(1, hops[-1] - hops[0])

    def y(a):
        return T + (1 - a) * (H - T - B)

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'font-family="Arial, sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" fill="white"/>']
    for a in (0, 0.25, 0.5, 0.75, 1.0):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(a)}" y2="{y(a)}" stroke="#ddd"/>')
        s.append(f'<text x="{L - 8}" y="{y(a) + 4}" text-anchor="end">{int(a * 100)}%</text>')
    for h in hops:
        s.append(f'<text x="{x(h)}" y="{H - B + 18}" text-anchor="middle">{h}</text>')
    s.append(f'<text x="{(L + W - R) / 2}" y="{H - 10}" text-anchor="middle">'
             f'number of relations (hops)</text>')
    s.append(f'<text x="{L}" y="{T - 12}" font-weight="bold">Accuracy by number of relations</text>')

    ly = T + 10
    for i, m in enumerate(models):
        color = COLORS[i % len(COLORS)]
        for lang, dash in (("tr", ""), ("en", ' stroke-dasharray="6 4"')):
            pts = [(x(h), y(sum(v) / len(v))) for h in hops if (v := acc[(m, lang)][h])]
            path = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
            s.append(f'<polyline points="{path}" fill="none" stroke="{color}" '
                     f'stroke-width="2.5"{dash}/>')
            s += [f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="{color}"/>' for px, py in pts]
            s.append(f'<line x1="{W - R + 15}" x2="{W - R + 45}" y1="{ly}" y2="{ly}" '
                     f'stroke="{color}" stroke-width="2.5"{dash}/>')
            s.append(f'<text x="{W - R + 52}" y="{ly + 4}">{m} {lang.upper()}</text>')
            ly += 20
    s.append("</svg>")
    out = ROOT / "results/full/accuracy_by_hops.svg"
    out.write_text("\n".join(s), encoding="utf-8")
    print("written", out)


if __name__ == "__main__":
    main()
