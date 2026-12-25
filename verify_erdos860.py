#!/usr/bin/env python3
"""Verify lower bounds h(103)>=220, h(107)>=230, h(109)>=246 for Erdos #860.

h(n) = least L such that every open interval (m, m+L), m>=1, contains
distinct integers a_i with p_i | a_i for every prime p_i <= n.
The integers in (m, m+L) are m+1 .. m+L-1 (W = L-1 of them).

For each case we give a set S of primes <= n and offsets a_p such that,
for m built by CRT with m = -a_p (mod p), the positions x in 1..W with
p | m+x for some p in S number fewer than |S|.  Distinct representatives
for the primes in S would need distinct such positions, so the interval
(m, m+W+1) fails; hence h(n) > W+1, i.e. h(n) >= W+2.

Standard library only; runs in well under a second.
"""
import sys

# (n, W, {p: a_p}, expected union positions)
CASES = [
    (103, 218, {73: 0, 79: 73, 83: 63, 89: 63, 97: 49, 101: 73, 103: 49},
     [49, 63, 73, 146, 152, 174]),
    (107, 228, {73: 10, 79: 77, 83: 0, 89: 77, 97: 83, 101: 83, 103: 77, 107: 77},
     [10, 77, 83, 156, 166, 180, 184]),
    (109, 244, {79: 0, 83: 79, 89: 79, 97: 61, 101: 61, 103: 59, 107: 61, 109: 59},
     [59, 61, 79, 158, 162, 168, 237]),
]

def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, int(p ** 0.5) + 1))

def crt(offsets):
    """m with m = -a_p (mod p) for all p; returns (m, product)."""
    r, M = 0, 1
    for p, a in offsets.items():
        t = ((-a - r) * pow(M, -1, p)) % p
        r += M * t
        M *= p
        r %= M
    return r, M

def union_positions(m, W, primes):
    return [x for x in range(1, W + 1) if any((m + x) % p == 0 for p in primes)]

def main():
    for n, W, offsets, expected in CASES:
        S = sorted(offsets)
        assert all(is_prime(p) and p <= n for p in S), (n, S)
        assert max(S) == n
        m, prod = crt(offsets)
        assert m >= 1
        for p, a in offsets.items():
            assert (m + a) % p == 0
        union = union_positions(m, W, S)
        assert union == expected, (n, union, expected)
        assert len(union) < len(S), (n, union, S)
        # Sensitivity control: shifting m by 1 destroys the deficiency.
        shifted = union_positions(m + 1, W, S)
        assert len(shifted) >= len(S), (n, shifted)
        print(f"n={n}: W={W}, |S|={len(S)}, union={union} (size {len(union)}), "
              f"m={m}, shifted union size={len(shifted)}")
        print(f"       => interval (m, m+{W+1}) has no distinct representatives "
              f"for S, so h({n}) >= {W+2}")
    # Positive control: the published h(97)=202 witness shape (W=200,
    # 7 primes, 6 positions) is detected by the same code path.
    off = {67: 0, 71: 61, 73: 61, 79: 53, 83: 67, 89: 61, 97: 53}
    m, _ = crt(off)
    union = union_positions(m, 200, sorted(off))
    assert union == [53, 61, 67, 132, 134, 150] and len(union) < len(off)
    print("control: n=97, W=200 witness reproduced (6 positions, 7 primes)")
    print("PASS: h(103) >= 220, h(107) >= 230, h(109) >= 246")
    return 0

if __name__ == "__main__":
    sys.exit(main())
