"""Exact finite replay for Arithmetic homotopy and the cost of a proof.

Run with Python 3.9+ and assertions enabled. This enumerates schedules,
not the components of a continuous mapping space.
"""
from collections import deque
from itertools import combinations


def schedules(n):
    for positions in combinations(range(2*n), n):
        word = ["B"] * (2*n)
        for k in positions:
            word[k] = "A"
        yield "".join(word)


def collisions(word, modulus):
    x = y = 1
    hits = []
    for k, op in enumerate(word[:-1], 1):
        if op == "A":
            x = 2*x % modulus
        else:
            y = 2*y % modulus
        if x == y:
            hits.append(k)
    return hits


def swaps(word):
    for i in range(len(word)-1):
        if word[i] != word[i+1]:
            yield word[:i] + word[i+1] + word[i] + word[i+2:]


def search(start, allowed):
    if start not in allowed:
        return {}
    pred = {start: None}
    queue = deque([start])
    while queue:
        w = queue.popleft()
        for v in swaps(w):
            if v in allowed and v not in pred:
                pred[v] = w
                queue.append(v)
    return pred


def experiment(n, modulus):
    assert n >= 2 and modulus > 1 and modulus % 2
    costs = {w: len(collisions(w, modulus)) for w in schedules(n)}
    clean = {w for w in costs if costs[w] == 0}
    components = 0
    while clean:
        clean.difference_update(search(min(clean), clean))
        components += 1
    if modulus == 3:
        assert components == 0
        return []
    assert components == 2
    start = "A" + "AB"*(n-1) + "B"
    goal = "B" + "BA"*(n-1) + "A"
    assert costs[start] == costs[goal] == 0
    for cap in range(3):
        pred = search(start, {w for w in costs if costs[w] <= cap})
        if goal in pred:
            break
    assert goal in pred and cap == min(2, n-1)
    chain = [goal]
    while chain[-1] != start:
        chain.append(pred[chain[-1]])
    chain.reverse()
    assert len(chain)-1 == 3*n-2
    assert max(costs[w] for w in chain) == cap
    assert all(y in swaps(x) for x, y in zip(chain, chain[1:]))
    return chain


if __name__ == "__main__":
    for size in range(2, 8):
        for m in (3, 5, 7, 9, 11, 25):
            path = experiment(size, m)
            if (size, m) == (3, 5):
                for word in path:
                    print(word, "colliding prefix lengths", collisions(word, m))
    print("Passed 36 cases with 2 through 7 copies of each operation.")
