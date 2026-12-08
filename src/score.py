"""Score raw responses and write result tables.

Usage: python src/score.py [--pilot]
Reads  results/raw/<run>/*.jsonl
Writes results/<run>/scored.csv, results/<run>/summary.md, results/<run>/summary.json
Invalid or missing answers stay in the total and count as incorrect.
"""

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

from grid import LABELS
from parse import parse_answer

ROOT = Path(__file__).resolve().parent.parent


def pct(a, b):
    return f"{100 * a / b:.1f}%" if b else "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", action="store_true")
    args = ap.parse_args()
    run = "pilot" if args.pilot else "full"

    cases = {c["id"]: c for c in json.loads((ROOT / "data/cases.json").read_text(encoding="utf-8"))}
    rows = []
    for path in sorted((ROOT / "results/raw" / run).glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line:
                continue
            r = json.loads(line)
            c = cases[r["id"]]
            pred = parse_answer(r["response"], r["lang"])
            rows.append({
                "id": r["id"], "model": r["model"], "lang": r["lang"], "hops": c["hops"],
                "gold": c["answer"], "pred": pred if pred else "INVALID",
                "valid": pred is not None, "correct": pred == c["answer"],
                "response": r["response"],
            })

    out = ROOT / "results" / run
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "scored.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    models = sorted({r["model"] for r in rows})
    langs = ["tr", "en"]
    hops = sorted({r["hops"] for r in rows})
    group = defaultdict(list)
    for r in rows:
        group[(r["model"], r["lang"])].append(r)
        group[(r["model"], r["lang"], r["hops"])].append(r)

    md = []
    # Label balance and majority baseline
    used_ids = sorted({r["id"] for r in rows})
    label_counts = Counter(cases[i]["answer"] for i in used_ids)
    top_label, top_n = label_counts.most_common(1)[0]
    md += ["## Answer labels in the test set", "",
           "| label | cases |", "|---|---|"]
    md += [f"| {l} | {label_counts.get(l, 0)} |" for l in LABELS]
    md += ["", f"Majority baseline (always answer `{top_label}`): "
               f"{top_n}/{len(used_ids)} = {pct(top_n, len(used_ids))}", ""]

    # Main table
    md += ["## Accuracy by model and language", "",
           "| model | language | correct / total | accuracy | invalid |", "|---|---|---|---|---|"]
    summary = {}
    for m in models:
        for lg in langs:
            g = group[(m, lg)]
            if not g:
                continue
            ok = sum(r["correct"] for r in g)
            inv = sum(not r["valid"] for r in g)
            summary[f"{m}|{lg}"] = {"correct": ok, "total": len(g), "invalid": inv}
            md.append(f"| {m} | {lg.upper()} | {ok} / {len(g)} | {pct(ok, len(g))} | {inv} |")

    # By number of relations
    md += ["", "## Accuracy by number of relations (hops)", "",
           "| model | language | " + " | ".join(f"{h} hop" for h in hops) + " |",
           "|---|---|" + "---|" * len(hops)]
    for m in models:
        for lg in langs:
            cells = []
            for h in hops:
                g = group[(m, lg, h)]
                ok = sum(r["correct"] for r in g)
                cells.append(f"{ok}/{len(g)}" if g else "-")
            md.append(f"| {m} | {lg.upper()} | " + " | ".join(cells) + " |")

    # Turkish vs English flips on the same base cases
    md += ["", "## Same case, different result in TR and EN", "",
           "| model | both correct | only TR correct | only EN correct | both wrong |",
           "|---|---|---|---|---|"]
    flips = {}
    for m in models:
        by = {(r["id"], r["lang"]): r["correct"] for r in rows if r["model"] == m}
        ids = sorted({i for i, _ in by if (i, "tr") in by and (i, "en") in by})
        cnt = Counter((by[(i, "tr")], by[(i, "en")]) for i in ids)
        flips[m] = {
            "only_tr": [i for i in ids if by[(i, "tr")] and not by[(i, "en")]],
            "only_en": [i for i in ids if by[(i, "en")] and not by[(i, "tr")]],
        }
        md.append(f"| {m} | {cnt[(True, True)]} | {cnt[(True, False)]} | "
                  f"{cnt[(False, True)]} | {cnt[(False, False)]} |")

    # Confusions (gold -> predicted) for wrong answers
    md += ["", "## Most frequent wrong answers (gold -> predicted)", ""]
    conf = Counter((r["gold"], r["pred"]) for r in rows if not r["correct"])
    md += [f"- {g} -> {p}: {n}" for (g, p), n in conf.most_common(12)]

    (out / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out / "summary.json").write_text(json.dumps(
        {"accuracy": summary, "flips": flips,
         "majority_baseline": {"label": top_label, "count": top_n, "total": len(used_ids)}},
        indent=2), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
