"""Exact finite checks for the note on Erdos 195. Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random


def free_orders(word, unused, forbidden):
    if unused & forbidden:
        return
    if not unused:
        yield word
    for z in sorted(unused - forbidden):
        yield from free_orders(word + (z,), unused - {z},
                               forbidden | {2*z - x for x in word})


def local_parity():
    """Exhaustive over all 3-free orders, including non-binary ones."""
    counts = []
    interior = boundary_errors = 0
    for n in range(3, 14):
        total = 0
        for word in free_orders((), set(range(n)), set()):
            total += 1
            r = [word.index(i) for i in range(n)]
            first = int(r[1] < r[0])
            for z in range(n):
                for d in range(1, n-z, 2):
                    agrees = (r[z] < r[z+d]) == (z % 2 == first)
                    if z >= d:
                        assert agrees
                        interior += 1
                    elif not agrees:
                        boundary_errors += 1
        counts.append(total)
    assert boundary_errors > 0
    print("3-free orders for n=3..13:", counts)
    print("Interior tests:", interior, "failures outside margin:", boundary_errors)


def preimages(shift):
    """Enumerate (a,b) directly, then reverse by counting equal outputs."""
    tests = 0
    for h in range(1, 7):
        k = 1 << h
        for j in range(h):
            p = 1 << j
            s = k // (2*p)
            for i in range(k):
                late = (i+p) % (2*p)
                cs, ds = Counter(), Counter()
                start = shift - 3*k + (late-shift) % (2*p)
                for b in range(start, shift+3*k, 2*p):
                    local = 0
                    twice_b, thrice_b = 2*b, 3*b
                    for a in range(shift-3*k, shift+3*k):
                        c = twice_b-a
                        if c % k != i:
                            continue
                        d = thrice_b-2*a
                        assert a % (2*p) == i % (2*p)
                        assert d % (2*p) == late
                        assert (3*c-2*d, 2*c-d) == (a, b)
                        cs[c] += 1
                        ds[d] += 1
                        local += 1
                    assert local == 6
                    tests += local
                assert max(cs.values()) == 3*s and max(ds.values()) == 2
                for z in range(shift-k, shift+k+1):
                    assert cs[z] == (3*s if z % k == i else 0)
                    assert ds[z] == (2 if z % (2*p) == late else 0)
    print(f"Anchor tests through k=64 at shift {shift}:", tests)


def leaves(order, k):
    def visit(a, p):
        if p == k:
            yield a
        else:
            for bit in (order[a,p], 1-order[a,p]):
                yield from visit(a+bit*p, 2*p)
    return list(visit(0, 1))


def finite_bridge():
    # Test the constructive step of the lemma with genuine holes.
    # Small parameters deliberately replace the polynomial window.
    H = 64
    primes = (67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113)
    assert all(all(p % d for d in range(2, p)) for p in primes)
    rng = Random(195)
    count = exceptional = 0
    for _ in range(12):
        holes = rng.sample(range(-1000, 1001), 8)
        keep = [x for x in range(-30, 31) if x not in holes]
        safe = {x:[p for p in primes if all((y-x) % p for y in holes)]
                for x in keep}
        order = {(a,1<<j):rng.randrange(2) for j in range(6) for a in range(1<<j)}
        label = leaves(order, H)
        pos = {a:i for i,a in enumerate(label)}
        unbridged = Counter()
        for x,y in product(keep, repeat=2):
            u,v = pos[x % H], pos[y % H]
            if u >= v:
                continue
            if u+1 == v:
                p = gcd(H, x-y)
                unbridged[x % p, p] += 1
                exceptional += 1
                continue
            a = safe[x][0]
            b = next(p for p in safe[y] if p != a)
            z = label[u+1]
            z += H * (((x-z)*pow(H, -1, a)) % a)
            z += H*a * (((y-z)*pow(H*a, -1, b)) % b)
            assert z not in holes and 0 <= z < H*a*b
            assert (z-x) % a == (z-y) % b == 0
            assert u < pos[z % H] < v
            count += 1
        assert max(unbridged.values(), default=0) <= 1
    print("Bridged leaf pairs:", count, "adjacent pairs:", exceptional)


def examples():
    """Check both constructions on actual small orders with a prefix."""
    # These are examples of the orderings, not tests of the theorem's scale.
    for r in (9, 17, 33):
        anchors = list(range(-3, 4))
        later = [x for x in range(-r, r+1) if x not in anchors]
        rest = [x for x in range(-10*r, 10*r+1) if abs(x) > r]
        width = (20*r).bit_length()
        binary = sorted(rest, key=lambda x: tuple((x >> j) & 1 for j in range(width)))
        band = [x for x in rest if abs(x) <= 5*r]
        outside = [x for x in binary if abs(x) > 5*r]
        assert len(band) == 8*r
        descending = sorted(band, key=lambda x: -abs(x)) + outside
        for word in (binary, descending):
            pos = {x:i for i,x in enumerate(word)}
            triples = sum(pos[x] < pos[y] < pos[2*y-x]
                          for x in word for y in word if 2*y-x in pos)
            crossing = sum(pos[2*b-a] < pos[3*b-2*a]
                           for a,b in product(anchors, later)
                           if 2*b-a in pos and 3*b-2*a in pos)
            if word is binary:
                assert triples == 0 < crossing
            else:
                assert crossing == 0 < triples
                assert all(min(abs(x), abs(y), abs(2*y-x)) <= 5*r
                           for x in word for y in word if 2*y-x in pos
                           and pos[x] < pos[y] < pos[2*y-x])
            print(f"Small order r={r}, {'binary' if word is binary else 'band then binary'}:",
                  triples, "tail triples,", crossing, "crossings")


def growth():
    assert Q(21, 20)**40 > 5
    assert Q(40,21) - Q(2,3) == Q(26,21) > Q(6,5)
    beta = Q(6,5)
    f = Q(1)
    for _ in range(4):
        f = f*(1+beta*f)/2
    assert f > Q(237,100)
    # log(x) >= 2(x-1)/(x+1) for x >= 1
    y = beta*f/2
    assert y > 1 and 2*(y-1)/(y+1) > Q(16,50)
    print("F4 =", f)
    # Sweep leaves from last to first and impose all sibling-mean
    # constraints with rational multiplicative losses.
    rng = Random(4195)
    tested = 0
    for h in range(1,7):
        k = 1 << h
        for i in range(50):
            factors = {(a,s):1 + Q(rng.randrange(8) if i else 0,10)
                       for j in range(h) for s in [1 << j]
                       for a in range(0,k,2*s)}
            w = [Q(1)] * k
            bounds = {}
            for b in reversed(range(k)):
                for (a,s),factor in factors.items():
                    if a <= b < a+s:
                        # The right sibling is final before any left leaf is visited.
                        if (a,s) not in bounds:
                            bounds[a,s] = beta*sum(w[a+s:a+2*s])/(s*factor)
                        w[b] = max(w[b], bounds[a,s])
            exact = Q(1)
            for _ in range(h):
                exact = exact * (1+beta*exact)/2
            for factor in factors.values():
                exact /= factor
            assert sum(w)/k >= exact
            if i == 0:
                assert sum(w)/k == exact
            tested += 1
    print("Exact rational tree tests:", tested)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    local_parity()
    for shift in (-117, 0, 314):
        preimages(shift)
    finite_bridge()
    examples()
    growth()
