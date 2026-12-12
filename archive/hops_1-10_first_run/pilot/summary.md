## Answer labels in the test set

| label | cases |
|---|---|
| north | 2 |
| south | 1 |
| east | 1 |
| west | 1 |
| northeast | 1 |
| northwest | 2 |
| southeast | 1 |
| southwest | 1 |

Majority baseline (always answer `north`): 2/10 = 20.0%

## Accuracy by model and language

| model | language | correct / total | accuracy | invalid |
|---|---|---|---|---|
| gpt-oss-120b | TR | 10 / 10 | 100.0% | 0 |
| gpt-oss-120b | EN | 10 / 10 | 100.0% | 0 |
| gpt-oss-20b | TR | 9 / 10 | 90.0% | 0 |
| gpt-oss-20b | EN | 10 / 10 | 100.0% | 0 |
| qwen3.8-27b | TR | 6 / 10 | 60.0% | 0 |
| qwen3.8-27b | EN | 8 / 10 | 80.0% | 0 |

## Accuracy by number of relations (hops)

| model | language | 1 hop | 2 hop | 3 hop | 4 hop | 5 hop | 6 hop | 7 hop | 8 hop | 9 hop | 10 hop |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-oss-120b | TR | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| gpt-oss-120b | EN | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| gpt-oss-20b | TR | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 0/1 | 1/1 |
| gpt-oss-20b | EN | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| qwen3.8-27b | TR | 1/1 | 1/1 | 0/1 | 1/1 | 1/1 | 0/1 | 1/1 | 0/1 | 1/1 | 0/1 |
| qwen3.8-27b | EN | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 0/1 | 1/1 | 0/1 |

## Same case, different result in TR and EN

| model | both correct | only TR correct | only EN correct | both wrong |
|---|---|---|---|---|
| gpt-oss-120b | 10 | 0 | 0 | 0 |
| gpt-oss-20b | 9 | 0 | 1 | 0 |
| qwen3.8-27b | 6 | 0 | 2 | 2 |

## Most frequent wrong answers (gold -> predicted)

- west -> northwest: 2
- north -> northeast: 1
- northwest -> southeast: 1
- east -> northeast: 1
- south -> southwest: 1
- northwest -> north: 1
