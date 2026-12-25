# Erdős #860 — lower bounds h(103) ≥ 220, h(107) ≥ 230, h(109) ≥ 246

## Claim

With h(n) as in the Formal Conjectures statement (least L such that every
open interval (m, m+L), m ≥ 1, contains distinct integers a_i with
p_i | a_i for every prime p_i ≤ n):

**h(103) ≥ 220,  h(107) ≥ 230,  h(109) ≥ 246.**

Each bound is a Hall witness: a set S of primes ≤ n and an explicit m
such that the integers in (m, m+W+1) divisible by some p ∈ S occupy
fewer than |S| positions (W = 218, 228, 244 respectively), so distinct
representatives for the primes of S cannot exist in that interval and
h(n) ≥ W+2.

| n | W | S | positions of multiples of S in m+1..m+W |
|---|---|---|---|
| 103 | 218 | 73, 79, 83, 89, 97, 101, 103 | 49, 63, 73, 146, 152, 174 (6 < 7) |
| 107 | 228 | 73, 79, 83, 89, 97, 101, 103, 107 | 10, 77, 83, 156, 166, 180, 184 (7 < 8) |
| 109 | 244 | 79, 83, 89, 97, 101, 103, 107, 109 | 59, 61, 79, 158, 162, 168, 237 (7 < 8) |

The m values are built by CRT in the verifier (m = 7558663774521,
313788122542195, 4936894216062231 respectively) and every divisibility
is rechecked on the actual integers.

## Why this is new (checked 2026-12-25)

The VERIFIED submission 462j38 on erdosproblemaday.com (reviewed
2026-12-24) gives exact h(n) for primes n ≤ 97 (h(97) = 202) and the
certified lower bounds h(101) ≥ 214, h(113) ≥ 292, h(131) ≥ 310.
It states no bound for n = 103, 107 or 109, and monotonicity only
gives h(103), h(107), h(109) ≥ 214 from h(101). A web search for
h(109) in this problem on 2026-12-25 located no value or bound for
the intermediate primes. Novelty is claimed only as "not located in
the sources above as of 2026-12-25".

Scope, honestly: these are lower bounds only. No exact value is
claimed for any n ≥ 101, and the asymptotic question is untouched.
Attempts in the same session to improve h(101) ≥ 214 (annealing over
offsets; SAT over all 7-subsets of primes ≥ 53 and all 8-subsets of
primes ≥ 43 at window W = 213, all UNSAT) found no witness, which is
evidence — not proof — that 214 may be exact there.

## How the witnesses were found

Simulated annealing over first-multiple offsets a_p for the large
primes, minimising |union of multiple positions| − |S|, then extended
to the largest window the offsets allow and checked by SAT
(CaDiCaL via python-sat) that the same S admits no larger window.
The verifier below does not depend on the search: it rebuilds m by
CRT and recounts on the integers.

## Verification

```
python3 verify_erdos860.py   # standard library only, < 1 s
```

Controls: shifting each m by 1 destroys the deficiency (union size
rises to ≥ |S|), and the same code path reproduces a W = 200,
7-prime/6-position witness of the published h(97) = 202 shape.

## Licence

MIT (see LICENSE).
