"""Shared label placement: put each label where it fits without touching its neighbours, or say it can't.

Labels are never shrunk below the slide's type size and never merged into a number the spec doesn't have.
A label that doesn't fit beside its mark moves to a lower row (with a leader line drawn by the caller)."""


def rows_1d(items, lo, hi, max_rows=3, gap=8, partial=False, first=()):
    """items: [(centre, width)] in drawing order. Returns ([(row, x)], rows_used) where x is the label centre,
    kept inside [lo, hi]; row 0 is next to the mark. Each label takes the first row where it clears the
    last label placed in that row. Returns None if some label fits in no row, or with partial=True gives
    that label (None, None) instead. Indexes in `first` are placed before the rest (the focal label)."""
    taken = []         # placed spans per row: [(left, right)]
    out = [None] * len(items)
    order = list(first) + [i for i in range(len(items)) if i not in first]
    for i in order:
        c, w = items[i]
        x = min(max(c, lo + w / 2), hi - w / 2)
        for r in range(max_rows):
            if r == len(taken):
                taken.append([])
            if all(x + w / 2 + gap <= a or x - w / 2 >= b + gap for a, b in taken[r]):
                taken[r].append((x - w / 2, x + w / 2))
                out[i] = (r, x)
                break
        else:
            if not partial:
                return None
            out[i] = (None, None)
    return out, len([t for t in taken if t])
