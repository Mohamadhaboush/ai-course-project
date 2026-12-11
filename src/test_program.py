"""Tests for the answer program and the scoring rule. Run: python src/test_program.py"""

from grid import direction_of, solve
from parse import parse_answer
from render import render_en, render_tr


def f(subject, d, obj):
    return {"subject": subject, "dir": d, "object": obj}


def test_direction_of():
    assert direction_of(0, 3) == "north"
    assert direction_of(-2, 0) == "west"
    assert direction_of(2, -2) == "southeast"
    assert direction_of(2, 1) is None      # not aligned
    assert direction_of(0, 0) is None      # same cell


def test_solve_hand_examples():
    # Ali north of Ayşe, Can east of Ali -> Can is northeast of Ayşe
    facts = [f("Ali", "north", "Ayşe"), f("Can", "east", "Ali")]
    assert solve(facts, "Can", "Ayşe") == "northeast"
    assert solve(facts, "Ayşe", "Can") == "southwest"
    # Two steps west then one step northwest -> (-3, 1): not aligned
    facts = [f("B", "west", "A"), f("C", "west", "B"), f("D", "northwest", "C")]
    assert solve(facts, "D", "A") is None
    # Opposite steps cancel in x: north, northeast, northwest -> (0, 3) north
    facts = [f("B", "north", "A"), f("C", "northeast", "B"), f("D", "northwest", "C")]
    assert solve(facts, "D", "A") == "north"
    # Unconnected person -> cannot be determined
    assert solve([f("B", "north", "A")], "Z", "A") is None


def test_render():
    case = {"facts": [f("Can", "northeast", "Ali")], "target": "Can", "reference": "Ali"}
    tr, en = render_tr(case), render_en(case)
    assert "Can, Ali'nin hemen kuzeydoğusunda duruyor." in tr
    assert "Soru: Can, Ali'ye göre hangi yöndedir?" in tr
    assert "Can stands immediately northeast of Ali." in en
    assert "Question: In which direction is Can from Ali?" in en


def test_parse():
    assert parse_answer("Cevap: kuzeybatı", "tr") == "northwest"
    assert parse_answer("Cevap: Kuzey", "tr") == "north"          # not northwest
    assert parse_answer("**Cevap:** GÜNEYDOĞU.", "tr") == "southeast"
    assert parse_answer("CEVAP: KUZEYBATI", "tr") == "northwest"  # Turkish dotless I
    assert parse_answer("Answer: North-East", "en") == "northeast"
    assert parse_answer("Answer: north east", "en") == "northeast"
    assert parse_answer("Answer: north", "en") == "north"
    assert parse_answer("<think>maybe east</think>\nAnswer: west", "en") == "west"
    assert parse_answer("Answer: east\nAnswer: west", "en") == "west"  # last line wins
    assert parse_answer("Answer: north or northeast", "en") is None
    assert parse_answer("Cevap: northeast", "tr") is None          # wrong language label
    assert parse_answer("I think it is northeast of him.", "en") is None
    assert parse_answer("Bu yüzden doğudadır. Cevap: doğu ", "tr") == "east"  # same line
    assert parse_answer("So it is east. Answer: east", "en") == "east"
    assert parse_answer("Ece, Zeynep'in kuzeyindedir.", "tr") is None  # no label given
    assert parse_answer("", "en") is None
    assert parse_answer(None, "en") is None


if __name__ == "__main__":
    tests = [v for k, v in dict(globals()).items() if k.startswith("test_")]
    for t in tests:
        t()
        print("PASS", t.__name__)
    print(f"{len(tests)} tests passed")
