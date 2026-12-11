## Answer labels in the test set

| label | cases |
|---|---|
| north | 7 |
| south | 7 |
| east | 6 |
| west | 6 |
| northeast | 6 |
| northwest | 6 |
| southeast | 6 |
| southwest | 6 |

Majority baseline (always answer `north`): 7/50 = 14.0%

## Accuracy by model and language

| model | language | correct / total | accuracy | invalid |
|---|---|---|---|---|
| gpt-oss-120b | TR | 50 / 50 | 100.0% | 0 |
| gpt-oss-120b | EN | 49 / 50 | 98.0% | 0 |
| gpt-oss-20b | TR | 49 / 50 | 98.0% | 0 |
| gpt-oss-20b | EN | 50 / 50 | 100.0% | 0 |
| qwen3.8-27b | TR | 33 / 50 | 66.0% | 0 |
| qwen3.8-27b | EN | 50 / 50 | 100.0% | 0 |

## Accuracy by number of relations (hops)

| model | language | 1 hop | 2 hop | 3 hop | 4 hop | 5 hop |
|---|---|---|---|---|---|---|
| gpt-oss-120b | TR | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |
| gpt-oss-120b | EN | 10/10 | 10/10 | 10/10 | 10/10 | 9/10 |
| gpt-oss-20b | TR | 10/10 | 9/10 | 10/10 | 10/10 | 10/10 |
| gpt-oss-20b | EN | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |
| qwen3.8-27b | TR | 10/10 | 9/10 | 6/10 | 8/10 | 0/10 |
| qwen3.8-27b | EN | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |

## Same case, different result in TR and EN

| model | both correct | only TR correct | only EN correct | both wrong |
|---|---|---|---|---|
| gpt-oss-120b | 49 | 1 | 0 | 0 |
| gpt-oss-20b | 49 | 0 | 1 | 0 |
| qwen3.8-27b | 33 | 0 | 17 | 0 |

## Most frequent wrong answers (gold -> predicted)

- west -> northwest: 2
- northwest -> north: 2
- south -> southwest: 2
- east -> northeast: 2
- north -> northeast: 2
- southwest -> northwest: 1
- west -> east: 1
- west -> southwest: 1
- east -> southeast: 1
- southeast -> southwest: 1
- south -> southeast: 1
- northeast -> north: 1
