"""Fixed automatic scoring rule: extract the answer label from a raw model response.

Rule:
1. Remove any <think>...</think> block.
2. Take the text after the LAST "Cevap:" (Turkish) or "Answer:" (English), up to the
   end of that line. It may follow other text on the same line.
   If there is no such marker, use the whole response.
3. Normalize X: lower-case (Turkish rules for Turkish), remove markdown/punctuation,
   join "north-east" / "north east" into "northeast".
4. X must be EXACTLY one of the 8 labels of that language. Otherwise the answer is
   invalid (counted as incorrect). Exact equality means "kuzey" never matches
   inside "kuzeybatı".
"""

import re

from grid import LABELS
from render import TR_LABEL

LABELS_BY_LANG = {"en": set(LABELS), "tr": set(TR_LABEL.values())}
TR_TO_EN = {v: k for k, v in TR_LABEL.items()}
KEY = {"en": "answer", "tr": "cevap"}


def lower(text, lang):
    if lang == "tr":
        text = text.replace("I", "ı").replace("İ", "i")
    return text.lower()


def normalize(value, lang):
    v = lower(value, lang)
    v = re.sub(r"[*_`\"'.,;:!?()\[\]<>]", " ", v)
    v = re.sub(r"[-\s]+", " ", v).strip()
    joined = v.replace(" ", "")
    return joined if joined in LABELS_BY_LANG[lang] else v


def parse_answer(response, lang):
    """Return the English label (e.g. 'northeast') or None if invalid."""
    if response is None:
        return None
    text = re.sub(r"<think>.*?</think>", "", response, flags=re.S | re.I)
    pattern = re.compile(rf"^.*\b{KEY[lang]}\W*:\s*(.+)$", re.I | re.M)
    if lang == "tr":
        matches = [m.group(1) for m in pattern.finditer(lower(text, "tr"))]
    else:
        matches = [m.group(1) for m in pattern.finditer(text)]
    value = matches[-1] if matches else text
    label = normalize(value, lang)
    if label not in LABELS_BY_LANG[lang]:
        return None
    return TR_TO_EN[label] if lang == "tr" else label
