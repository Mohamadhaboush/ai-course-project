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

We test whether large language models can combine several one-step spatial relations ("X stands immediately northeast of Y") into one final direction, and whether the answer depends on the language of the question. A fixed-rule program generated 50 base cases with 1–10 relations (5 cases per relation count) and computed their correct answers. Every case was written in matched Turkish and English versions and given to three models on the Groq API. gpt-oss-120b solved all 100 prompts. gpt-oss-20b solved every English prompt (50/50) but only 45/50 in Turkish, and all 5 errors are on chains of 6 or more relations. Qwen3.8-27b reached 45/50 (90%) in English and 24/50 (48%) in Turkish. The raw responses suggest why: Qwen wrote out its coordinates step by step in 38 of 50 English answers and was correct in 37 of them, but it never did so in Turkish. When it skipped the steps in English on chains of 8–10 relations, it was correct in only 1 of 5 cases. A full repeat of the experiment gave the same label for 297 of 300 answers. We close with follow-up experiments, each derived from one of these results.

## 1. Research question

> How does LLM accuracy change as the number of combined one-step spatial relations grows from 1 to 10, and is it different for matched Turkish and English versions of the same cases?

## 2. Related work

Multi-hop spatial reasoning in text has been studied with synthetic grid stories. StepGame [1] describes object positions with chains of relations in 8 directions and shows that accuracy drops as the number of hops grows. SpaRC and SpaRP [2] characterize spatial relation types and show that LLMs struggle to compose them, with gains from generating explicit reasoning paths. Our design follows the same idea of composing relations with known answers. We add a matched Turkish/English comparison on identical base cases and keep the test set small enough to inspect every error by hand.

## 3. Test set and method

### 3.1 Base problem

People stand on a square grid (north up, east right). Each sentence says that a new person is exactly one cell in one of 8 directions from the previous person. The question asks the direction of the last person from the first person.

Example (case S016, 4 relations):

| Turkish | English |
|---|---|
| Selin, Can'ın hemen batısında duruyor. | Selin stands immediately west of Can. |
| Burak, Selin'in hemen güneybatısında duruyor. | Burak stands immediately southwest of Selin. |
| Emre, Burak'ın hemen doğusunda duruyor. | Emre stands immediately east of Burak. |
| Cem, Emre'nin hemen güneybatısında duruyor. | Cem stands immediately southwest of Emre. |
| Soru: Cem, Can'a göre hangi yöndedir? | Question: In which direction is Cem from Can? |

Positions: Can (0,0), Selin (−1,0), Burak (−2,−1), Emre (−1,−1), Cem (−2,−2). **Answer: güneybatı / southwest.**

### 3.2 Answer program

The answer program (`src/grid.py`) is an ordinary program with fixed rules. It uses no AI model. Each direction is a vector (east = (+1,0), north = (0,+1), northeast = (+1,+1), …). The program places the reference person at (0,0), follows the stated relations, and turns the final offset into one of the 8 labels. Generated cases are kept only when:

- the two queried people are in the same row, column or exact diagonal (unequal offsets such as (2,1) are excluded), and
- no two people share a cell.

The generator (`src/generate.py`, seed 2026) makes 5 cases for each relation count (1–10), so there are 50 base cases. Every case is checked a second time by solving it from its structured facts alone. Correct labels are rotated to keep them balanced:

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

Shared settings (`config.json`): `temperature = 0`, `max_tokens = 4096`, one request per prompt, no system message. No response was cut off by the token limit. All requests of the reported run were sent on 2026-12-12. Each raw record stores the model name returned by the API. Each prompt ends with a fixed answer format: `Yalnızca tek satır yaz: Cevap: <yön>` / `Write only one line: Answer: <direction>`.

### 3.5 Scoring rule

`src/parse.py` was written and tested (`src/test_program.py`) before the full run:

1. Remove any `<think>…</think>` block.
2. Take the text after the last `Cevap:` / `Answer:`, up to the end of that line. If there is none, use the whole response.
3. Lower-case the value (Turkish rules for Turkish, so `KUZEYBATI` becomes `kuzeybatı`), remove markdown and punctuation, and join `north-east` into `northeast`.
4. The value must equal one of the 8 labels of that language **exactly**. So `kuzey` never matches inside `kuzeybatı`, and an English label in a Turkish answer is not accepted.
5. Anything else is **invalid** and counts as incorrect. Invalid answers stay in the total.

Model responses were never edited. No case was removed after seeing results.

### 3.6 Procedure

1. **First version (1–5 relations):** an earlier version of this experiment used chains of 1–5 relations with the same three models. Both gpt-oss models scored 98–100%, so the test was too easy for them. After seeing those results, the chains were extended to 10 relations and a new set of 50 cases was generated. The first version is kept complete in `archive/hops_1-5/`. Its results are not mixed with the ones below.
2. **Pilot:** 10 cases, one per relation count, in both languages. A smaller model, `allam-2-7b`, was also tried here. 9 of its 10 Turkish answers did not follow the answer format, so it was dropped before the full run (`archive/pilot_allam-2-7b/`) and gpt-oss-120b was kept. The other three models gave no invalid answers.
3. **Full run:** after the pilot the cases, prompts, settings and scoring rule were fixed. All 50 cases × 3 models × 2 languages = 300 requests were run. All raw responses are in `results/raw/full/`.
4. **Repeat:** the pilot and the full run were carried out twice with the same cases and settings. The AI assistant made the first run on 2026-12-11 (`archive/hops_1-10_first_run/`). We repeated both from scratch on 2026-12-12 (`results/`). This report uses our run, and Section 4.6 compares the two. The `allam-2-7b` pilot was part of the first run only.

## 4. Results

### 4.1 Accuracy by model and language

| Model | Language | Correct / total | Accuracy | Invalid |
|---|---|---|---|---|
| gpt-oss-20b | TR | 45 / 50 | 90.0% | 0 |
| gpt-oss-20b | EN | 50 / 50 | 100.0% | 0 |
| gpt-oss-120b | TR | 50 / 50 | 100.0% | 0 |
| gpt-oss-120b | EN | 50 / 50 | 100.0% | 0 |
| qwen3.8-27b | TR | 24 / 50 | 48.0% | 0 |
| qwen3.8-27b | EN | 45 / 50 | 90.0% | 0 |
| majority baseline | — | 7 / 50 | 14.0% | — |

All models are above the majority baseline, and no answer was invalid.

### 4.2 Accuracy by number of relations

| Model | Language | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-oss-20b | TR | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 | 3/5 | 4/5 | 4/5 | 5/5 |
| gpt-oss-20b | EN | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| gpt-oss-120b | TR | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| gpt-oss-120b | EN | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| qwen3.8-27b | TR | 5/5 | 4/5 | 2/5 | 1/5 | 3/5 | 1/5 | 2/5 | 3/5 | 1/5 | 2/5 |
| qwen3.8-27b | EN | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 | 4/5 | 4/5 | 3/5 |

![Accuracy by number of relations](results/full/accuracy_by_hops.svg)

One relation count has only 5 cases, so single cells move in steps of 20 points. Grouped into two bands the trend is clearer:

| Model | Language | 1–5 relations | 6–10 relations |
|---|---|---|---|
| gpt-oss-20b | TR | 25/25 | 20/25 |
| gpt-oss-20b | EN | 25/25 | 25/25 |
| gpt-oss-120b | TR | 25/25 | 25/25 |
| gpt-oss-120b | EN | 25/25 | 25/25 |
| qwen3.8-27b | TR | 15/25 | 9/25 |
| qwen3.8-27b | EN | 25/25 | 20/25 |

The longer chains show what the first version could not: gpt-oss-20b is perfect up to 5 relations in both languages, and beyond that it makes errors only in Turkish.

### 4.3 Same case, different result

| Model | Both correct | Only TR correct | Only EN correct | Both wrong | Exact sign test (p) |
|---|---|---|---|---|---|
| gpt-oss-20b | 45 | 0 | 5 | 0 | 0.062 |
| gpt-oss-120b | 50 | 0 | 0 | 0 | — |
| qwen3.8-27b | 22 | 2 | 23 | 3 | 0.00002 |

The sign test asks how likely such a one-sided split would be if neither language were harder. For Qwen the difference is very clear. For gpt-oss-20b all 5 differences favour English, but 5 cases are too few to be sure (p is above the usual 0.05 limit). It is a hint that needs more data.

### 4.4 Written steps: the main explanation for Qwen

| Model | TR output tokens (min / mean / max) | EN output tokens (min / mean / max) |
|---|---|---|
| gpt-oss-20b | 34 / 138 / 260 | 15 / 120 / 214 |
| gpt-oss-120b | 40 / 164 / 309 | 19 / 142 / 247 |
| qwen3.8-27b | **7 / 9 / 10** | 4 / 279 / 524 |

The gpt-oss models reason in a separate channel in both languages. The API counts those tokens but the visible answer is one short line. Qwen behaves differently. In most English answers it ignored the instruction to write only one line and wrote the solution out ("Let's assign coordinates to each person…") before the answer line. In Turkish it always followed the instruction and wrote only the answer.

| Qwen answers | With written steps | Answer line only |
|---|---|---|
| EN, all cases | **37/38** | 8/12 |
| EN, 8–10 relations | **10/10** | **1/5** |
| TR, all cases | — (never) | 24/50 |

So the language changed *how* Qwen answered, and the way of answering goes together with accuracy even inside English. The repeat run adds a small piece of evidence on identical prompts. Two English answers of Qwen changed between the runs, and both changed together with the steps: S038 was wrong without steps and correct with steps, and S041 was correct with steps and wrong without. This is still an observation, not proof of a cause, because Qwen itself chose when to write steps. Section 11 describes the experiment that would test it.

### 4.5 Error analysis

There were 36 wrong answers: 26 by Qwen in Turkish, 5 by Qwen in English and 5 by gpt-oss-20b in Turkish. Every one is listed in `results/full/analysis.md`.

| Error type | Qwen TR | Qwen EN | gpt-oss-20b TR | Example |
|---|---|---|---|---|
| **Extra axis:** correct answer is straight, model gives a neighbouring diagonal | 14 | 3 | 2 | S018 (Qwen TR): west, southeast, southeast, southwest → offset (0,−3) = **south**; model: *güneybatı* (southwest) |
| **Missing axis:** correct answer is diagonal, model gives one of its two parts | 5 | 0 | 1 | S040 (gpt-oss-20b TR): **southwest**; model: *güney* (south) |
| **Other:** an axis is reversed, or both axes are wrong | 7 | 2 | 2 | S029 (gpt-oss-20b TR): **northeast**; model: *güneydoğu* (southeast) |

Further patterns:

- **Cancelling movements.** An extra-axis error means that east and west (or north and south) steps cancelled out and the model kept a part that should be gone. This is Qwen's most common Turkish error (14 of 26). It also solved fewer straight cases (10/26) than diagonal cases (14/24) in Turkish.
- **Repeating the last stated direction.** In 25 of Qwen's 26 Turkish errors the last sentence names a direction that is not the answer. In 9 of those 25 the model answered exactly that direction. Guessing evenly among the 7 wrong labels would give about 3.6. For gpt-oss-20b it is 2 of 5. S018 above is an example.
- **An arithmetic slip.** The only wrong English answer with written steps (S034) can be read line by line. Every step is right until "southeast of Ali: (−2+1, −1+1) = (−1,0)", where the second part should be −1−1 = −2. The model understood the sentence but computed it wrongly, and the answer became north instead of south.

### 4.6 Repeat run

| Model | Language | First run (2026-12-11) | Reported run (2026-12-12) |
|---|---|---|---|
| gpt-oss-20b | TR | 44 / 50 | **45 / 50** |
| gpt-oss-20b | EN | 50 / 50 | 50 / 50 |
| gpt-oss-120b | TR | 50 / 50 | 50 / 50 |
| gpt-oss-120b | EN | 50 / 50 | 50 / 50 |
| qwen3.8-27b | TR | 24 / 50 | 24 / 50 |
| qwen3.8-27b | EN | 45 / 50 | 45 / 50 |

297 of 300 answers had the same label in both runs. The three changes are gpt-oss-20b on S045 in Turkish (wrong, then correct) and Qwen on S038 and S041 in English (Section 4.4). Qwen gave the same 50 Turkish labels both times. The main results are therefore stable, but the gpt-oss-20b case shows how much a single answer matters: its sign test moved from p = 0.031 in the first run to p = 0.062 in the reported one.

## 5. Optional improvement study

Not carried out. It is not required for full credit. Section 11 lists what it would contain.

## 6. Conclusion

Accuracy depends on the number of relations, the language and the model together. gpt-oss-120b handled up to 10 relations in both languages without an error. gpt-oss-20b was perfect in English, but in Turkish it fell from 25/25 on chains of 1–5 relations to 20/25 on chains of 6–10, which is a hint rather than a firm result. Qwen3.8-27b had the largest gap: 90% in English and 48% in Turkish. Its raw responses show that it usually wrote the solution step by step in English and never in Turkish, and that skipping the steps on long chains was also costly in English. For a Turkish user this means that a model which looks reliable in English tests may answer the same question in Turkish in a different and weaker way.

## 7. Limitations

- **Small test set:** 50 base cases with 5 per relation count. One case is 2 percentage points overall and 20 points within one relation count, so single cells in Section 4.2 should not be over-read.
- **Two runs, temperature 0:** the two runs agreed on 297 of 300 labels, so the answers are not fully deterministic, and hosted models may change over time.
- **Design changed after the first version:** the chains were made longer after seeing the earlier results. The new cases, prompts and scoring rule were fixed before the new full run.
- **Different reasoning settings:** the gpt-oss models used `reasoning_effort: low`. Qwen was called with `reasoning_format: hidden`, but it still wrote its steps into the visible answer. Comparisons *between* models therefore mix model and reasoning style. The TR/EN comparison *within* each model uses identical settings.
- **Ceiling effect:** gpt-oss-120b made no error, so this test cannot show its limit.
- **No Turkish-specific model** was available on the free API used here.
- **Fixed fact order:** facts always appear in chain order. Shuffled order, reversed relations and irrelevant facts were not tested.

## 8. Reproduction

Requirements: Python 3.10+ and the standard library only. Running the models needs a Groq API key.

```bash
python src/test_program.py         # tests for answer program and scoring rule
python src/generate.py             # regenerates data/cases.json (seed 2026)
setx GROQ_API_KEY "<your key>"      # Windows; use export on Linux/macOS
python src/run_models.py --pilot   # 10-case pilot
python src/run_models.py           # full run (resumes if interrupted)
python src/score.py                # results/full/summary.md, scored.csv
python src/plot.py                 # results/full/accuracy_by_hops.svg
python src/analyze.py              # results/full/analysis.md (Sections 4.2-4.5)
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
| `src/analyze.py` | error analysis, written steps, sign test |
| `config.json` | models and settings |
| `data/cases.json`, `data/cases.csv` | 50 base cases, correct answers, TR and EN prompts |
| `results/raw/pilot/`, `results/raw/full/` | unedited model responses |
| `results/pilot/`, `results/full/` | scored results, summary tables, figure |
| `archive/hops_1-10_first_run/` | first run of the reported experiment (Section 4.6) |
| `archive/hops_1-5/` | first version of the experiment: cases, settings, both runs |
| `archive/pilot_allam-2-7b/` | pilot answers of the model that was dropped |
| `PLAN.md` | project plan |

## 10. Use of AI assistants

We used Claude as an AI assistant to help us write the code and prepare the report. We made the project decisions, ran the tests and experiments ourselves, checked the Turkish sentences and example cases by hand, and reviewed all results.

## 11. With more time: next experiments

Each idea below starts from a result in this report and says what would be measured. None of them has been carried out yet.

| What we found | What we would do | What it would tell us |
|---|---|---|
| Qwen wrote steps in 38/50 English answers (37 correct) and in 0/50 Turkish answers (24 correct). Without steps on 8–10 relations in English: 1/5. | Run the same 50 cases in both languages with two prompts: "first write the coordinates step by step" and "write only the answer". | If Turkish with steps rises close to 45/50, the gap comes from skipping the steps. If it stays low, Turkish itself is harder for the model. |
| 9 of 25 Qwen Turkish errors repeat the last stated direction (about 3.6 expected by chance). | Shuffle the sentence order of the same cases and score them again. | If the wrong answers follow whichever sentence comes last, the model is relying on position instead of adding up the steps. |
| 14 of Qwen's 26 Turkish errors keep an axis that should cancel out. | Build pairs of cases with the same length, one with cancelling steps and one without. | How much of the error comes from cancelling and how much from length. |
| gpt-oss-20b fails only in Turkish and only from 6 relations on (20/25), but with 5 cases the difference is not statistically clear (p = 0.062). | Add 20 or more cases per length for 6–10 relations, and repeat with `reasoning_effort` medium and high. | Whether the Turkish drop is real and whether more reasoning removes it. |
| gpt-oss-120b solved 100/100. | Extend the chains to 15, 20 and 30 relations. This needs more than the current 12 names. | The length at which the largest model starts to fail, and whether Turkish fails first. |
| The one English error with written steps (S034) was a wrong addition, not a wrong reading. | Let the model only translate the sentences into a list of relations, and let `src/grid.py` do the calculation. | Separates language understanding from arithmetic, and could be a practical improvement. |
| allam-2-7b broke the Turkish answer format in 9/10 pilot cases, and no Turkish-specific model was tested. | Test models trained for Turkish (for example Trendyol or Kumru) on the same cases. | Whether training on Turkish closes the gap that Qwen and gpt-oss-20b show. |

We would start with the first one. It targets the largest gap in our results, needs no new cases and would take 200 requests.

## References

[1] Z. Shi, Q. Zhang, A. Lipani. "StepGame: A New Benchmark for Robust Multi-Hop Spatial Reasoning in Texts." AAAI 2022. doi:10.1609/aaai.v36i10.21383

[2] M. I. Rizvi, X. Zhu, I. Gurevych. "SpaRC and SpaRP: Spatial Reasoning Characterization and Path Generation for Understanding Spatial Reasoning Capability of Large Language Models." ACL 2024 (2024.acl-long.261).
