"""Error analysis of the full run: every number used in the report's discussion.

Usage: python src/analyze.py
Reads  data/cases.json, results/raw/full/*.jsonl
Writes results/full/analysis.md
"""

import json
from collections import defaultdict
from math import comb
from pathlib import Path

from grid import DIRS
from parse import parse_answer

ROOT = Path(__file__).resolve().parent.parent
BANDS = [(1, 5), (6, 10), (8, 10)]
WRITTEN_STEPS_MIN_CHARS = 40   # a bare answer line is always shorter than this


def error_type(gold, pred):
    """Compare the two axes of the correct and the predicted direction."""
    g, p = DIRS[gold], DIRS[pred]
    same = sum(a == b for a, b in zip(g, p))
    if same == 1 and 0 in g and 0 not in p:
        return "extra axis"
    if same == 1 and 0 not in g and 0 in p:
        return "missing axis"
    return "other"


def frac(rows):
    return f"{sum(r['correct'] for r in rows)}/{len(rows)}" if rows else "-"


def sign_test(a, b):
    """Exact two-sided sign test for a versus b cases that flipped in each direction."""
    n, k = a + b, min(a, b)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def matches(errors, key):
    """Errors that repeat a stated direction, out of those where it was not the answer."""
    eligible = [r for r in errors if r[key] != r["gold"]]
    return f"{sum(r['pred'] == r[key] for r in eligible)} of {len(eligible)}"


def main():
    cases = {c["id"]: c for c in json.loads((ROOT / "data/cases.json").read_text(encoding="utf-8"))}
    groups = defaultdict(list)
    for path in sorted((ROOT / "results/raw/full").glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            c = cases[r["id"]]
            pred = parse_answer(r["response"], r["lang"])
            groups[(r["model"], r["lang"])].append({
                "id": r["id"], "hops": c["hops"], "gold": c["answer"], "pred": pred,
                "correct": pred == c["answer"],
                "first": c["facts"][0]["dir"], "last": c["facts"][-1]["dir"],
                "tokens": r["usage"]["completion_tokens"],
                "steps": len(r["response"] or "") >= WRITTEN_STEPS_MIN_CHARS,
                "finish": r["finish_reason"],
            })

    md = ["## Accuracy by hop band", "",
          "| model | language | " + " | ".join(f"{a}-{b} hops" for a, b in BANDS) + " |",
          "|---|---|" + "---|" * len(BANDS)]
    for (m, lg), g in groups.items():
        cells = [frac([r for r in g if a <= r["hops"] <= b]) for a, b in BANDS]
        md.append(f"| {m} | {lg.upper()} | " + " | ".join(cells) + " |")

    md += ["", "## Output tokens and written steps", "",
           "| model | language | tokens min / mean / max | answers with written steps: correct | bare answers: correct |",
           "|---|---|---|---|---|"]
    for (m, lg), g in groups.items():
        t = [r["tokens"] for r in g]
        md.append(f"| {m} | {lg.upper()} | {min(t)} / {sum(t) / len(t):.0f} / {max(t)} | "
                  f"{frac([r for r in g if r['steps']])} | {frac([r for r in g if not r['steps']])} |")

    md += ["", "Written steps versus bare answers on the longest chains "
               f"({BANDS[-1][0]}-{BANDS[-1][1]} hops):", ""]
    for (m, lg), g in groups.items():
        far = [r for r in g if r["hops"] >= BANDS[-1][0]]
        if any(r["steps"] for r in far):
            md.append(f"- {m} {lg.upper()}: written {frac([r for r in far if r['steps']])}, "
                      f"bare {frac([r for r in far if not r['steps']])}")

    md += ["", "## Turkish versus English on the same cases", "",
           "| model | only TR correct | only EN correct | exact sign test p |", "|---|---|---|---|"]
    for m in sorted({m for m, _ in groups}):
        tr = {r["id"]: r["correct"] for r in groups[(m, "tr")]}
        en = {r["id"]: r["correct"] for r in groups[(m, "en")]}
        a = sum(tr[i] and not en[i] for i in tr)
        b = sum(en[i] and not tr[i] for i in tr)
        md.append(f"| {m} | {a} | {b} | {sign_test(a, b):.2g} |")

    md += ["", "## Error types", "",
           "| model | language | errors | extra axis | missing axis | other | equals last stated direction | equals first stated direction |",
           "|---|---|---|---|---|---|---|---|"]
    for (m, lg), g in groups.items():
        e = [r for r in g if not r["correct"] and r["pred"]]
        kinds = [error_type(r["gold"], r["pred"]) for r in e]
        md.append(f"| {m} | {lg.upper()} | {len(e)} | {kinds.count('extra axis')} | "
                  f"{kinds.count('missing axis')} | {kinds.count('other')} | "
                  f"{matches(e, 'last')} | {matches(e, 'first')} |")

    md += ["", "## Correct direction type: straight or diagonal", "",
           "| model | language | straight | diagonal |", "|---|---|---|---|"]
    for (m, lg), g in groups.items():
        straight = [r for r in g if 0 in DIRS[r["gold"]]]
        diagonal = [r for r in g if 0 not in DIRS[r["gold"]]]
        md.append(f"| {m} | {lg.upper()} | {frac(straight)} | {frac(diagonal)} |")

    md += ["", "## Every wrong answer", "",
           "| model | language | case | hops | correct | model answer | type | written steps | last stated |",
           "|---|---|---|---|---|---|---|---|---|"]
    for (m, lg), g in groups.items():
        for r in g:
            if not r["correct"]:
                kind = error_type(r["gold"], r["pred"]) if r["pred"] else "invalid"
                md.append(f"| {m} | {lg.upper()} | {r['id']} | {r['hops']} | {r['gold']} | "
                          f"{r['pred']} | {kind} | {'yes' if r['steps'] else 'no'} | {r['last']} |")

    cut = sum(r["finish"] != "stop" for g in groups.values() for r in g)
    md += ["", f"Responses cut off by the token limit: {cut}"]
    (ROOT / "results/full/analysis.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
