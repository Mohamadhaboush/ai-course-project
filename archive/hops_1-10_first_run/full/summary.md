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
| gpt-oss-120b | EN | 50 / 50 | 100.0% | 0 |
| gpt-oss-20b | TR | 44 / 50 | 88.0% | 0 |
| gpt-oss-20b | EN | 50 / 50 | 100.0% | 0 |
| qwen3.8-27b | TR | 24 / 50 | 48.0% | 0 |
| qwen3.8-27b | EN | 45 / 50 | 90.0% | 0 |

## Accuracy by number of relations (hops)

| model | language | 1 hop | 2 hop | 3 hop | 4 hop | 5 hop | 6 hop | 7 hop | 8 hop | 9 hop | 10 hop |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-oss-120b | TR | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| gpt-oss-120b | EN | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| gpt-oss-20b | TR | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 | 3/5 | 4/5 | 3/5 | 5/5 |
| gpt-oss-20b | EN | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| qwen3.8-27b | TR | 5/5 | 4/5 | 2/5 | 1/5 | 3/5 | 1/5 | 2/5 | 3/5 | 1/5 | 2/5 |
| qwen3.8-27b | EN | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 | 3/5 | 5/5 | 3/5 |

## Same case, different result in TR and EN

| model | both correct | only TR correct | only EN correct | both wrong |
|---|---|---|---|---|
| gpt-oss-120b | 50 | 0 | 0 | 0 |
| gpt-oss-20b | 44 | 0 | 6 | 0 |
| qwen3.8-27b | 23 | 1 | 22 | 4 |

## Most frequent wrong answers (gold -> predicted)

- west -> northwest: 4
- northwest -> north: 4
- south -> southwest: 4
- northeast -> southeast: 3
- east -> southeast: 3
- south -> southeast: 2
- north -> northeast: 2
- northwest -> northeast: 2
- east -> northeast: 2
- southwest -> northwest: 1
- southwest -> south: 1
- south -> north: 1
