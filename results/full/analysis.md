## Accuracy by hop band

| model | language | 1-5 hops | 6-10 hops | 8-10 hops |
|---|---|---|---|---|
| gpt-oss-120b | EN | 25/25 | 25/25 | 15/15 |
| gpt-oss-120b | TR | 25/25 | 25/25 | 15/15 |
| gpt-oss-20b | EN | 25/25 | 25/25 | 15/15 |
| gpt-oss-20b | TR | 25/25 | 20/25 | 13/15 |
| qwen3.8-27b | EN | 25/25 | 20/25 | 11/15 |
| qwen3.8-27b | TR | 15/25 | 9/25 | 6/15 |

## Output tokens and written steps

| model | language | tokens min / mean / max | answers with written steps: correct | bare answers: correct |
|---|---|---|---|---|
| gpt-oss-120b | EN | 19 / 142 / 247 | - | 50/50 |
| gpt-oss-120b | TR | 40 / 164 / 309 | - | 50/50 |
| gpt-oss-20b | EN | 15 / 120 / 214 | - | 50/50 |
| gpt-oss-20b | TR | 34 / 138 / 260 | - | 45/50 |
| qwen3.8-27b | EN | 4 / 279 / 524 | 37/38 | 8/12 |
| qwen3.8-27b | TR | 7 / 9 / 10 | - | 24/50 |

Written steps versus bare answers on the longest chains (8-10 hops):

- qwen3.8-27b EN: written 10/10, bare 1/5

## Turkish versus English on the same cases

| model | only TR correct | only EN correct | exact sign test p |
|---|---|---|---|
| gpt-oss-120b | 0 | 0 | 1 |
| gpt-oss-20b | 0 | 5 | 0.062 |
| qwen3.8-27b | 2 | 23 | 1.9e-05 |

## Error types

| model | language | errors | extra axis | missing axis | other | equals last stated direction | equals first stated direction |
|---|---|---|---|---|---|---|---|
| gpt-oss-120b | EN | 0 | 0 | 0 | 0 | 0 of 0 | 0 of 0 |
| gpt-oss-120b | TR | 0 | 0 | 0 | 0 | 0 of 0 | 0 of 0 |
| gpt-oss-20b | EN | 0 | 0 | 0 | 0 | 0 of 0 | 0 of 0 |
| gpt-oss-20b | TR | 5 | 2 | 1 | 2 | 2 of 5 | 0 of 5 |
| qwen3.8-27b | EN | 5 | 3 | 0 | 2 | 0 of 4 | 0 of 5 |
| qwen3.8-27b | TR | 26 | 14 | 5 | 7 | 9 of 25 | 1 of 21 |

## Correct direction type: straight or diagonal

| model | language | straight | diagonal |
|---|---|---|---|
| gpt-oss-120b | EN | 26/26 | 24/24 |
| gpt-oss-120b | TR | 26/26 | 24/24 |
| gpt-oss-20b | EN | 26/26 | 24/24 |
| gpt-oss-20b | TR | 24/26 | 21/24 |
| qwen3.8-27b | EN | 22/26 | 23/24 |
| qwen3.8-27b | TR | 10/26 | 14/24 |

## Every wrong answer

| model | language | case | hops | correct | model answer | type | written steps | last stated |
|---|---|---|---|---|---|---|---|---|
| gpt-oss-20b | TR | S029 | 6 | northeast | southeast | other | no | southeast |
| gpt-oss-20b | TR | S032 | 7 | southwest | northwest | other | no | north |
| gpt-oss-20b | TR | S034 | 7 | south | southeast | extra axis | no | northeast |
| gpt-oss-20b | TR | S040 | 8 | southwest | south | missing axis | no | south |
| gpt-oss-20b | TR | S041 | 9 | north | northeast | extra axis | no | southeast |
| qwen3.8-27b | EN | S034 | 7 | south | north | other | yes | northeast |
| qwen3.8-27b | EN | S036 | 8 | west | northwest | extra axis | no | north |
| qwen3.8-27b | EN | S041 | 9 | north | northeast | extra axis | no | southeast |
| qwen3.8-27b | EN | S046 | 10 | northwest | southeast | other | no | south |
| qwen3.8-27b | EN | S050 | 10 | south | southeast | extra axis | no | south |
| qwen3.8-27b | TR | S007 | 2 | southeast | northeast | other | no | east |
| qwen3.8-27b | TR | S011 | 3 | east | northeast | extra axis | no | northeast |
| qwen3.8-27b | TR | S012 | 3 | west | northwest | extra axis | no | southwest |
| qwen3.8-27b | TR | S014 | 3 | northwest | north | missing axis | no | northeast |
| qwen3.8-27b | TR | S017 | 4 | north | northeast | extra axis | no | east |
| qwen3.8-27b | TR | S018 | 4 | south | southwest | extra axis | no | southwest |
| qwen3.8-27b | TR | S019 | 4 | east | southeast | extra axis | no | southeast |
| qwen3.8-27b | TR | S020 | 4 | west | northwest | extra axis | no | north |
| qwen3.8-27b | TR | S022 | 5 | northwest | north | missing axis | no | northeast |
| qwen3.8-27b | TR | S023 | 5 | southeast | south | missing axis | no | east |
| qwen3.8-27b | TR | S026 | 6 | south | southwest | extra axis | no | southwest |
| qwen3.8-27b | TR | S027 | 6 | east | southeast | extra axis | no | northeast |
| qwen3.8-27b | TR | S028 | 6 | west | north | other | no | northwest |
| qwen3.8-27b | TR | S030 | 6 | northwest | northeast | other | no | east |
| qwen3.8-27b | TR | S032 | 7 | southwest | north | other | no | north |
| qwen3.8-27b | TR | S033 | 7 | north | southwest | other | no | southwest |
| qwen3.8-27b | TR | S035 | 7 | east | southeast | extra axis | no | southeast |
| qwen3.8-27b | TR | S036 | 8 | west | northwest | extra axis | no | north |
| qwen3.8-27b | TR | S038 | 8 | northwest | north | missing axis | no | northeast |
| qwen3.8-27b | TR | S042 | 9 | south | southwest | extra axis | no | southwest |
| qwen3.8-27b | TR | S043 | 9 | east | northeast | extra axis | no | west |
| qwen3.8-27b | TR | S044 | 9 | west | southwest | extra axis | no | northwest |
| qwen3.8-27b | TR | S045 | 9 | northeast | southeast | other | no | southeast |
| qwen3.8-27b | TR | S046 | 10 | northwest | north | missing axis | no | south |
| qwen3.8-27b | TR | S048 | 10 | southwest | southeast | other | no | east |
| qwen3.8-27b | TR | S050 | 10 | south | southwest | extra axis | no | south |

Responses cut off by the token limit: 0
