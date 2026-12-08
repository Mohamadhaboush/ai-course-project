"""Turns a structured base case into matched Turkish and English prompts."""

TR_LABEL = {
    "north": "kuzey", "south": "güney", "east": "doğu", "west": "batı",
    "northeast": "kuzeydoğu", "northwest": "kuzeybatı",
    "southeast": "güneydoğu", "southwest": "güneybatı",
}

# "X, Y'nin hemen <...> duruyor."
TR_LOC = {
    "north": "kuzeyinde", "south": "güneyinde", "east": "doğusunda", "west": "batısında",
    "northeast": "kuzeydoğusunda", "northwest": "kuzeybatısında",
    "southeast": "güneydoğusunda", "southwest": "güneybatısında",
}

# Names with hand-checked Turkish suffixes: (genitive, dative).
NAMES = {
    "Ali": ("Ali'nin", "Ali'ye"),
    "Ayşe": ("Ayşe'nin", "Ayşe'ye"),
    "Can": ("Can'ın", "Can'a"),
    "Deniz": ("Deniz'in", "Deniz'e"),
    "Elif": ("Elif'in", "Elif'e"),
    "Emre": ("Emre'nin", "Emre'ye"),
    "Selin": ("Selin'in", "Selin'e"),
    "Mert": ("Mert'in", "Mert'e"),
    "Zeynep": ("Zeynep'in", "Zeynep'e"),
    "Burak": ("Burak'ın", "Burak'a"),
    "Cem": ("Cem'in", "Cem'e"),
    "Ece": ("Ece'nin", "Ece'ye"),
}

TR_OPTIONS = "kuzey, güney, doğu, batı, kuzeydoğu, kuzeybatı, güneydoğu, güneybatı"
EN_OPTIONS = "north, south, east, west, northeast, northwest, southeast, southwest"


def render_tr(case):
    facts = [
        f"{f['subject']}, {NAMES[f['object']][0]} hemen {TR_LOC[f['dir']]} duruyor."
        for f in case["facts"]
    ]
    return "\n".join([
        "Kişiler kare bir ızgara üzerinde duruyor. Kuzey yukarı, doğu sağ taraftır.",
        "Her cümle, bir kişinin diğerinden tam bir birim uzakta olduğunu söyler "
        "(çapraz yönlerde bir çapraz birim).",
        "",
        *facts,
        "",
        f"Soru: {case['target']}, {NAMES[case['reference']][1]} göre hangi yöndedir?",
        f"Seçenekler: {TR_OPTIONS}.",
        "Yalnızca tek satır yaz: Cevap: <yön>",
    ])


def render_en(case):
    facts = [
        f"{f['subject']} stands immediately {f['dir']} of {f['object']}."
        for f in case["facts"]
    ]
    return "\n".join([
        "People stand on a square grid. North is up and east is to the right.",
        "Each sentence says that one person is exactly one unit away from another "
        "(one diagonal unit for diagonal directions).",
        "",
        *facts,
        "",
        f"Question: In which direction is {case['target']} from {case['reference']}?",
        f"Options: {EN_OPTIONS}.",
        "Write only one line: Answer: <direction>",
    ])
