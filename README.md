# Combining One-Step Spatial Relations in Turkish and English: How LLM Accuracy Changes with the Number of Relations

**SEC 401.2 Artificial Intelligence — Course Project 2026 (Project 1: Spatial reasoning, LLM)**
ALKU, Department of Computer Engineering

| Group member | Student no. |
|---|---|
| Mohamad Nour Haboush | 220254002 |
| Ümit Yaşar Süpürgeci | 210254092 |

**Video:** _[link will be added here]_

---

## Abstract

We test whether large language models can combine several one-step spatial relations ("X stands immediately northeast of Y") into one final direction, and whether the answer depends on the language of the question. A fixed-rule program generated 50 base cases with 1–5 relations (10 cases per relation count) and computed their correct answers. Every case was written in matched Turkish and English versions. Three models on the Groq API answered all 100 prompts each. The two reasoning models (gpt-oss-20b, gpt-oss-120b) were almost perfect in both languages (98–100%). Qwen3.8-27b was perfect in English (50/50) but reached only 33/50 (66%) in Turkish, falling to 0/10 on 5-relation cases. Its token counts show why: on the same settings it produced hidden reasoning for English prompts (mean 253 output tokens) but answered Turkish prompts directly (mean 8 tokens). Most of its Turkish errors keep only part of the movement, for example adding or dropping one axis, or repeating the last stated direction. We ran the full experiment twice on consecutive days: 299 of 300 answers had the same label in both runs.

## 1. Research question

> How does LLM accuracy change as the number of combined one-step spatial relations grows from 1 to 5, and is it different for matched Turkish and English versions of the same cases?

## 2. Related work

Multi-hop spatial reasoning in text has been studied with synthetic grid stories. StepGame [1] describes object positions with chains of relations in 8 directions and shows that accuracy drops as the number of hops grows. SpaRC and SpaRP [2] characterize spatial relation types and show that LLMs struggle to compose them, with gains from generating explicit reasoning paths. Our design follows the same idea of composing relations with known answers. We add a matched Turkish/English comparison on identical base cases and keep the test set small enough to inspect every error by hand.

## 3. Test set and method

### 3.1 Base problem

People stand on a square grid (north up, east right). Each sentence says that a new person is exactly one cell in one of 8 directions from the previous person. The question asks the direction of the last person from the first person.

Example (case S034, 4 relations):

| Turkish | English |
|---|---|
| Mert, Ali'nin hemen batısında duruyor. | Mert stands immediately west of Ali. |
| Ayşe, Mert'in hemen güneydoğusunda duruyor. | Ayşe stands immediately southeast of Mert. |
| Ece, Ayşe'nin hemen doğusunda duruyor. | Ece stands immediately east of Ayşe. |
| Burak, Ece'nin hemen güneybatısında duruyor. | Burak stands immediately southwest of Ece. |
| Soru: Burak, Ali'ye göre hangi yöndedir? | Question: In which direction is Burak from Ali? |

Positions: Ali (0,0), Mert (−1,0), Ayşe (0,−1), Ece (1,−1), Burak (0,−2). **Answer: güney / south.**

### 3.2 Answer program

The answer program (`src/grid.py`) is an ordinary program with fixed rules. It uses no AI model. Each direction is a vector (east = (+1,0), north = (0,+1), northeast = (+1,+1), …). The program places the reference person at (0,0), follows the stated relations, and turns the final offset into one of the 8 labels. Generated cases are kept only when:

- the two queried people are in the same row, column or exact diagonal (unequal offsets such as (2,1) are excluded), and
- no two people share a cell.

The generator (`src/generate.py`, seed 2026) makes 10 cases for each relation count (1–5), so there are 50 base cases. Every case is checked a second time by solving it from its structured facts alone. Correct labels are rotated to keep them balanced:

| label | north | south | east | west | northeast | northwest | southeast | southwest |
|---|---|---|---|---|---|---|---|---|
| cases | 7 | 7 | 6 | 6 | 6 | 6 | 6 | 6 |

**Majority baseline:** always answering `north` gives 7/50 = **14%**.

### 3.3 Conditions

| Condition | Changes | Stays the same |
|---|---|---|
| TR | standard Turkish wording | base cases, people, fact order, model, settings |
| EN | equivalent English wording | base cases, people, fact order, model, settings |

The Turkish genitive and dative suffixes for all 12 names (e.g. *Can'ın / Can'a*, *Ali'nin / Ali'ye*) were written and checked by hand (`src/render.py`). Full prompts are in `data/cases.json` and `data/cases.csv`.

### 3.4 Models, prompts and settings

| Name | API model ID | Access | Model-specific setting |
|---|---|---|---|
| gpt-oss-20b | `openai/gpt-oss-20b` | Groq API, free tier | `reasoning_effort: low` |
| gpt-oss-120b | `openai/gpt-oss-120b` | Groq API, free tier | `reasoning_effort: low` |
| qwen3.8-27b | `qwen/qwen3.8-27b` | Groq API, free tier | `reasoning_format: hidden` |

These were the only general chat models offered by our Groq account, apart from an Arabic-focused model (`allam-2-7b`). Shared settings (`config.json`): `temperature = 0`, `max_tokens = 4096`, one request per prompt, no system message. All requests of the reported run were sent on 2026-12-08. Each raw record stores the model name returned by the API. Each prompt ends with a fixed answer format: `Yalnızca tek satır yaz: Cevap: <yön>` / `Write only one line: Answer: <direction>`.

### 3.5 Scoring rule

`src/parse.py` was written and tested (`src/test_program.py`) before the full run:

1. Remove any `<think>…</think>` block.
2. Take the last `Cevap:` / `Answer:` line. If there is none, use the whole response.
3. Lower-case the value (Turkish rules for Turkish, so `KUZEYBATI` becomes `kuzeybatı`), remove markdown and punctuation, and join `north-east` into `northeast`.
4. The value must equal one of the 8 labels of that language **exactly**. So `kuzey` never matches inside `kuzeybatı`, and an English label in a Turkish answer is not accepted.
5. Anything else is **invalid** and counts as incorrect. Invalid answers stay in the total.

Model responses were never edited. No case was removed after seeing results.

### 3.6 Procedure

1. **Pilot:** 8 cases covering all relation counts × 3 models × 2 languages. It confirmed that model access, answer format, scoring and rate-limit handling worked. Nothing was changed after the pilot.
2. **Full run:** all 50 cases × 3 models × 2 languages = 300 requests. All raw responses are in `results/raw/full/`.
3. **Repeat:** the pilot and the full run were first carried out on 2026-12-07 (`results_first_run/`) and then repeated from scratch on 2026-12-08 (`results/`). This report uses the second run. Section 4.6 compares the two.

## 4. Results

### 4.1 Accuracy by model and language

| Model | Language | Correct / total | Accuracy | Invalid |
|---|---|---|---|---|
| gpt-oss-20b | TR | 49 / 50 | 98.0% | 0 |
| gpt-oss-20b | EN | 50 / 50 | 100.0% | 0 |
| gpt-oss-120b | TR | 50 / 50 | 100.0% | 0 |
| gpt-oss-120b | EN | 49 / 50 | 98.0% | 0 |
| qwen3.8-27b | TR | 33 / 50 | 66.0% | 0 |
| qwen3.8-27b | EN | 50 / 50 | 100.0% | 0 |
| majority baseline | — | 7 / 50 | 14.0% | — |

All models are far above the majority baseline. Every response followed the answer format, so no answer was invalid.

### 4.2 Accuracy by number of relations

| Model | Language | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| gpt-oss-20b | TR | 10/10 | 9/10 | 10/10 | 10/10 | 10/10 |
| gpt-oss-20b | EN | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |
| gpt-oss-120b | TR | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |
| gpt-oss-120b | EN | 10/10 | 10/10 | 10/10 | 10/10 | 9/10 |
| qwen3.8-27b | TR | 10/10 | 9/10 | 6/10 | 8/10 | **0/10** |
| qwen3.8-27b | EN | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |

![Accuracy by number of relations](results/full/accuracy_by_hops.svg)

### 4.3 Same case, different result

| Model | Both correct | Only TR correct | Only EN correct | Both wrong |
|---|---|---|---|---|
| gpt-oss-20b | 49 | 0 | 1 | 0 |
| gpt-oss-120b | 49 | 1 | 0 | 0 |
| qwen3.8-27b | 33 | 0 | 17 | 0 |

Only one case was solved in Turkish but failed in English (S048, gpt-oss-120b). All 17 Qwen flips go in the other direction.

### 4.4 Output length: the main explanation

| Model | TR output tokens (min / mean / max) | EN output tokens (min / mean / max) |
|---|---|---|
| gpt-oss-20b | 34 / 99 / 199 | 15 / 86 / 202 |
| gpt-oss-120b | 37 / 106 / 269 | 19 / 96 / 167 |
| qwen3.8-27b | **7 / 8 / 10** | 4 / 253 / 512 |

Output tokens include hidden reasoning. The visible answer is always one short line. The gpt-oss models reasoned briefly in both languages. Qwen3.8-27b used hidden reasoning for English prompts, but for Turkish prompts its whole output was the answer line itself (7–10 tokens). It did not reason before answering. So in this experiment the Turkish/English gap for Qwen is not only a difference in understanding the language. **The language changed whether the model reasoned at all**, and accuracy without reasoning fell quickly as the number of relations grew.

### 4.5 Error analysis

There were 19 wrong answers: 17 by Qwen in Turkish, 1 by gpt-oss-20b in Turkish and 1 by gpt-oss-120b in English. We compared each wrong label with the correct offset and grouped the errors:

| Error type | Count | Example |
|---|---|---|
| **Extra axis:** correct answer is straight, model gives a diagonal | 11 | S050: south, south-east, south, south, south-west → offset (0,−5) = **south**; Qwen: *güneybatı* (southwest) |
| **Missing axis:** correct answer is diagonal, model gives a straight direction | 4 | S047: offset (3,−3) = **southeast**; Qwen: *güney* (south) |
| **Reversed axis:** one axis points the wrong way (Qwen's S048 answer also drops an axis) | 4 | S020 (gpt-oss-20b): west, west → offset (−2,0) = **west**; model: *doğu* (east) |

Two further patterns:

- **Repeating the last stated direction:** 8 of Qwen's 17 Turkish errors are exactly the direction of the last sentence (e.g. S050 ends with *güneybatısında* and the answer was *güneybatı*). The model appears to follow the most recent relation instead of the sum.
- **Cancelling movements are missed:** in all 11 extra-axis errors, east and west (or north and south) parts of the steps cancel out, for example S041 with west, northeast, west, north, east → (0,2) = north. The answer *kuzeydoğu* keeps a sideways part that the other steps removed.

The two gpt-oss errors are single sign flips. gpt-oss-20b answered *doğu* (east) for S020, a simple 2-step case whose answer is west. gpt-oss-120b answered *northwest* in English for S048, a 5-step case whose offset (−1,−1) is southwest. S048 is also one of Qwen's Turkish errors. Neither error appears in the other language.

### 4.6 Repeat run

| Model | Language | First run (2026-12-07) | Reported run (2026-12-08) |
|---|---|---|---|
| gpt-oss-20b | TR | 49 / 50 | 49 / 50 |
| gpt-oss-20b | EN | 50 / 50 | 50 / 50 |
| gpt-oss-120b | TR | 50 / 50 | 50 / 50 |
| gpt-oss-120b | EN | 50 / 50 | **49 / 50** |
| qwen3.8-27b | TR | 33 / 50 | 33 / 50 |
| qwen3.8-27b | EN | 50 / 50 | 50 / 50 |

Across both runs, 299 of 300 responses gave the same label. The only change is gpt-oss-120b on S048 in English. 8 responses differed in wording only, for example letter case. Qwen failed the same 17 Turkish cases in both runs. So the main results are stable even though hosted models at temperature 0 are not guaranteed to be deterministic.

## 5. Optional improvement study

Not carried out. It is not required for full credit. A natural next step would be to ask Qwen to "think step by step" in Turkish and check whether the gap closes. This would test the explanation in Section 4.4 directly.

## 6. Conclusion

When the models reasoned before answering, combining up to 5 one-step relations was easy in both languages (≥ 98%). Without reasoning, accuracy dropped sharply with the number of relations: Qwen3.8-27b fell from 10/10 at 1 relation to 0/10 at 5 relations in Turkish. The large Turkish/English gap for Qwen (66% vs 100%) was linked to its output length: under identical settings it reasoned in English but answered Turkish prompts directly. For Turkish users this suggests that the same model may silently skip reasoning for Turkish input, and that output length should be checked whenever languages are compared.

## 7. Limitations

- **Small test set:** 50 base cases (10 per relation count), so one case is 2 percentage points (10 points within one relation count).
- **Two runs only, temperature 0:** the two runs agreed on 299 of 300 answers, but hosted models may still change over time. Results are tied to the Groq versions of 2026-12-07 and 2026-12-08.
- **Unequal reasoning settings:** the gpt-oss models used `reasoning_effort: low`, while Qwen used the provider default with hidden reasoning. The models are therefore compared with different reasoning budgets. The language comparison inside each model is fair, because settings were identical for TR and EN.
- **Hidden reasoning:** Qwen's reasoning text was hidden by the API, so we can only measure its length, not read it.
- **Ceiling effect:** the gpt-oss models are near 100%, so this test set cannot separate them. Longer chains would be needed.
- **No Turkish-specific model:** none was available on the free API we used.
- **Fixed fact order:** facts always appear in chain order. Shuffled order, reversed relations ("Y is south of X") and irrelevant facts were not tested.

## 8. Reproduction

Requirements: Python 3.10+ and the standard library only. Running the models needs a Groq API key.

```bash
python src/test_program.py         # tests for answer program and scoring rule
python src/generate.py             # regenerates data/cases.json (seed 2026)
setx GROQ_API_KEY "<your key>"      # Windows; use export on Linux/macOS
python src/run_models.py --pilot   # 8-case pilot
python src/run_models.py           # full run (resumes if interrupted)
python src/score.py                # results/full/summary.md, scored.csv
python src/plot.py                 # results/full/accuracy_by_hops.svg
```

## 9. Repository contents

| Path | Content |
|---|---|
| `src/grid.py` | fixed-rule answer program |
| `src/render.py` | Turkish and English wording |
| `src/generate.py` | base case generator |
| `src/parse.py` | automatic scoring rule |
| `src/test_program.py` | tests |
| `src/run_models.py` | model runner |
| `src/score.py`, `src/plot.py` | result tables and figure |
| `config.json` | models and settings |
| `data/cases.json`, `data/cases.csv` | 50 base cases, correct answers, TR and EN prompts |
| `results/raw/pilot/`, `results/raw/full/` | unedited model responses |
| `results/pilot/`, `results/full/` | scored results, summary tables, figure |
| `results_first_run/` | raw and scored results of the first run (Section 4.6) |
| `PLAN.md` | project plan |

## 10. Use of AI assistants

We used Claude as an AI assistant to help us write the code and prepare the report. We made the project decisions, ran the tests and experiments ourselves, checked the Turkish sentences and example cases by hand, and reviewed all results.

## References

[1] Z. Shi, Q. Zhang, A. Lipani. "StepGame: A New Benchmark for Robust Multi-Hop Spatial Reasoning in Texts." AAAI 2022. doi:10.1609/aaai.v36i10.21383

[2] M. I. Rizvi, X. Zhu, I. Gurevych. "SpaRC and SpaRP: Spatial Reasoning Characterization and Path Generation for Understanding Spatial Reasoning Capability of Large Language Models." ACL 2024 (2024.acl-long.261).
