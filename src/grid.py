"""Fixed-rule answer program (no AI model involved).

Grid convention: east = +x, north = +y.
Every stated relation is exactly one cell (one diagonal cell for diagonal directions).
"""

DIRS = {
    "north": (0, 1),
    "south": (0, -1),
    "east": (1, 0),
    "west": (-1, 0),
    "northeast": (1, 1),
    "northwest": (-1, 1),
    "southeast": (1, -1),
    "southwest": (-1, -1),
}
LABELS = list(DIRS)


def sign(v):
    return (v > 0) - (v < 0)


def direction_of(dx, dy):
    """Direction of vector (dx, dy); None if not in the same row, column or exact diagonal."""
    if dx == 0 and dy == 0:
        return None
    if dx != 0 and dy != 0 and abs(dx) != abs(dy):
        return None
    step = (sign(dx), sign(dy))
    return next(label for label, vec in DIRS.items() if vec == step)


def solve(facts, target, reference):
    """Answer a case from its structured facts only.

    facts: list of dicts {"subject", "dir", "object"}, meaning
           "subject is one cell <dir> of object".
    Returns the direction of `target` as seen from `reference`,
    or None if it cannot be determined or is not aligned.
    """
    pos = {reference: (0, 0)}
    changed = True
    while changed:
        changed = False
        for f in facts:
            vx, vy = DIRS[f["dir"]]
            s, o = f["subject"], f["object"]
            if o in pos and s not in pos:
                pos[s] = (pos[o][0] + vx, pos[o][1] + vy)
                changed = True
            elif s in pos and o not in pos:
                pos[o] = (pos[s][0] - vx, pos[s][1] - vy)
                changed = True
    if target not in pos:
        return None
    return direction_of(*pos[target])
