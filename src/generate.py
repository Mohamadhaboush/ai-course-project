"""Generate the base cases with known answers (fixed rules, fixed random seed).

Each case is a chain of people: E1 is one cell <dir> of E0, E2 is one cell <dir> of E1, ...
The question asks the direction of the last person from the first person.
Only cases where the two queried people end up in the same row, column or exact
diagonal, and where no two people share a cell, are kept.

Usage: python src/generate.py
Writes data/cases.json and data/cases.csv.
"""

import csv
import json
import random
from pathlib import Path

from grid import DIRS, LABELS, direction_of, solve
from render import NAMES, TR_LABEL, render_en, render_tr

SEED = 2026
HOPS = list(range(1, 11))   # number of relations combined: 1 to 10
CASES_PER_HOP = 5           # 10 x 5 = 50 base cases
ROOT = Path(__file__).resolve().parent.parent


def make_case(rng, hops, wanted_label):
    names = list(NAMES)
    for _ in range(100_000):
        people = rng.sample(names, hops + 1)
        dirs = [rng.choice(LABELS) for _ in range(hops)]
        pos = [(0, 0)]
        for d in dirs:
            vx, vy = DIRS[d]
            pos.append((pos[-1][0] + vx, pos[-1][1] + vy))
        if len(set(pos)) != len(pos):        # two people in the same cell
            continue
        if direction_of(*pos[-1]) != wanted_label:  # not aligned, or other label
            continue
        facts = [
            {"subject": people[i + 1], "dir": dirs[i], "object": people[i]}
            for i in range(hops)
        ]
        return {
            "hops": hops,
            "people": people,
            "positions": pos,
            "facts": facts,
            "target": people[-1],
            "reference": people[0],
        }
    raise RuntimeError(f"no case found for hops={hops}, label={wanted_label}")


def main():
    rng = random.Random(SEED)
    cases = []
    i = 0
    for hops in HOPS:
        for _ in range(CASES_PER_HOP):
            wanted = LABELS[i % len(LABELS)]   # rotate labels to keep them balanced
            case = make_case(rng, hops, wanted)
            # Independent check: solve from the facts alone.
            answer = solve(case["facts"], case["target"], case["reference"])
            assert answer == wanted, (case, answer)
            case = {
                "id": f"S{i + 1:03d}",
                **case,
                "answer": answer,
                "answer_tr": TR_LABEL[answer],
            }
            case["prompt_tr"] = render_tr(case)
            case["prompt_en"] = render_en(case)
            cases.append(case)
            i += 1

    data = ROOT / "data"
    data.mkdir(exist_ok=True)
    (data / "cases.json").write_text(
        json.dumps(cases, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    with open(data / "cases.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "hops", "answer", "answer_tr", "prompt_tr", "prompt_en"])
        for c in cases:
            w.writerow([c["id"], c["hops"], c["answer"], c["answer_tr"],
                        c["prompt_tr"], c["prompt_en"]])

    counts = {label: sum(c["answer"] == label for c in cases) for label in LABELS}
    print(f"{len(cases)} cases written to data/cases.json")
    print("answer counts:", counts)


if __name__ == "__main__":
    main()
