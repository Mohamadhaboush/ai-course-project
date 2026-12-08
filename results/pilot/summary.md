## Answer labels in the test set

| label | cases |
|---|---|
| north | 2 |
| south | 1 |
| east | 1 |
| west | 0 |
| northeast | 1 |
| northwest | 1 |
| southeast | 1 |
| southwest | 1 |

Majority baseline (always answer `north`): 2/8 = 25.0%

## Accuracy by model and language

| model | language | correct / total | accuracy | invalid |
|---|---|---|---|---|
| gpt-oss-120b | TR | 8 / 8 | 100.0% | 0 |
| gpt-oss-120b | EN | 8 / 8 | 100.0% | 0 |
| gpt-oss-20b | TR | 8 / 8 | 100.0% | 0 |
| gpt-oss-20b | EN | 8 / 8 | 100.0% | 0 |
| qwen3.8-27b | TR | 6 / 8 | 75.0% | 0 |
| qwen3.8-27b | EN | 8 / 8 | 100.0% | 0 |

## Accuracy by number of relations (hops)

| model | language | 1 hop | 2 hop | 3 hop | 4 hop | 5 hop |
|---|---|---|---|---|---|---|
| gpt-oss-120b | TR | 2/2 | 2/2 | 2/2 | 1/1 | 1/1 |
| gpt-oss-120b | EN | 2/2 | 2/2 | 2/2 | 1/1 | 1/1 |
| gpt-oss-20b | TR | 2/2 | 2/2 | 2/2 | 1/1 | 1/1 |
| gpt-oss-20b | EN | 2/2 | 2/2 | 2/2 | 1/1 | 1/1 |
| qwen3.8-27b | TR | 2/2 | 2/2 | 1/2 | 1/1 | 0/1 |
| qwen3.8-27b | EN | 2/2 | 2/2 | 2/2 | 1/1 | 1/1 |

## Same case, different result in TR and EN

| model | both correct | only TR correct | only EN correct | both wrong |
|---|---|---|---|---|
| gpt-oss-120b | 8 | 0 | 0 | 0 |
| gpt-oss-20b | 8 | 0 | 0 | 0 |
| qwen3.8-27b | 6 | 0 | 2 | 0 |

## Most frequent wrong answers (gold -> predicted)

- north -> northeast: 1
- south -> southwest: 1
