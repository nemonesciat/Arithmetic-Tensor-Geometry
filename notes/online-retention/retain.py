"""Online binary linear retention. Rows are (public bitmask, observed bit).
A menu consists of (positive integer price, nonzero bitmask) pairs.
No external dependencies. Row selection uses masks only.
"""
from itertools import groupby


def rank(rows):
    pivots = {}
    for x in rows:
        if x < 0:
            raise ValueError("negative mask")
        while x:
            j = x.bit_length()
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def chain(menu):
    E = []
    yield ()
    for _, group in groupby(sorted(menu), key=lambda p: p[0]):
        E.extend(v for _, v in group)
        yield tuple(E)


def retain(rows, k, menus):
    """Keep at most k observations for one or two spanning menus.
    Caller supplies mutually consistent observations on the same state.
    Temporary processing of inputs and public labels is free.
    """
    if not 1 <= len(menus) <= 2 or k < 0:
        raise ValueError("expected one or two menus and a nonnegative capacity")
    if any(c <= 0 or v <= 0 for menu in menus for c, v in menu):
        raise ValueError("expected positive prices and masks")
    pool = list(rows)
    if any(v < 0 or b not in (0, 1) for v, b in pool):
        raise ValueError("invalid observation")
    W = []
    for _ in range(k):
        avoid = []
        for menu in menus:
            for E in chain(menu):
                span = E + tuple(v for v, _ in W)
                r = rank(span)
                if all(rank(span + (v,)) == r for v, _ in pool):
                    break
                last = span, r
            else:
                raise ValueError("menu fails to span input rows")
            if not E:
                return W
            avoid.append(last)
        def useful(v):
            return all(rank(s + (v,)) > r for s, r in avoid)
        choice = next((row for row in pool if useful(row[0])), None)
        if choice is None:
            # Two subspaces. Pick one row outside each, then add the rows.
            a, b = (next(row for row in pool if rank(s + (row[0],)) > r)
                    for s, r in avoid)
            choice = a[0] ^ b[0], a[1] ^ b[1]
            assert useful(choice[0])
        W.append(choice)
    return W


def finish(rows, menu, n):
    """Return a minimum price and forms to buy for full reconstruction."""
    known = [v for v, _ in rows]
    price, needed = 0, []
    for c, v in sorted(menu):
        if rank(known + [v]) > rank(known):
            known.append(v)
            price += c
            needed.append(v)
    if rank(known) != n:
        raise ValueError("menu fails to span ambient space")
    return price, needed


def observe(x, forms):
    return [(v, (v & x).bit_count() % 2) for v in forms]


if __name__ == "__main__":
    menus = [[(1, 1), (9, 2)], [(9, 1), (1, 2)]]
    saved = retain(observe(2, [1, 2]), 1, menus)
    print("saved", saved, "completion", [finish(saved, m, 2) for m in menus])
