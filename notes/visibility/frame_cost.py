"""Paper XIX finite checks. Standard Python integers only."""
from math import gcd


def denominators(H, y):
    a, b = 0, 1
    ds = [1]
    while y:
        c, z = divmod(H, y)
        H, y, a, b = y, z, b, c*b+a
        ds.append(b)
    return ds


def frontier(N):
    # Ignore row signs, order and duplication. The radius and error are unchanged.
    rows = [(a, b) for a in range(0, N+1) for b in range(-N, N+1)
            if gcd(a, b) == 1 and (a or b > 0)]
    frames = [(a, b, c, d, max(abs(a), abs(b), abs(c), abs(d)))
              for j, (a, b) in enumerate(rows) for c, d in rows[:j]
              if abs(a*d-b*c) == 1]
    count = 0
    for H in range(2, N+1):
        for y in range(1, H):
            if gcd(H, y) != 1:
                continue
            ds = denominators(H, y)
            best = [H]*(H+1)
            for a, b, c, d, M in frames:
                if M <= H:
                    R = max(abs(a*H+b*y), abs(c*H+d*y))
                    best[M] = min(R, best[M])
            for M in range(1, H+1):
                best[M] = min(best[M-1], best[M])
                R = best[M]
                assert 2*M*R >= H
                assert any(q <= 2*M and 2*q*R >= H for q in ds)
                assert max(q for q in ds if q <= M)*R <= H
                if y == 1:
                    assert R == max(1, H-M)
                count += 1
    print(count, "exact vector/budget checks on", len(frames), "frames up to signs and order")


if __name__ == '__main__':
    frontier(32)
