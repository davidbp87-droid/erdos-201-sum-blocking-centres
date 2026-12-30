# Erdős Problem #201 — sum-blocking centres at m = 40, 50, 53, 57, 62, 70, and closure of the m = 50 family

Finite partial result. It does **not** solve Erdős Problem #201, does not
decide whether `G_3(N) < R_3(N)` for infinitely many `N`, and claims no new
deficient size. No prize is attached to #201 in the sources checked
(see `NOVELTY.md`).

## Definitions

`R_3(N)` is the largest size of a subset of `{0, …, N-1}` with no 3-term
arithmetic progression (3-AP); `f(A)` is the same maximum inside a finite
integer set `A`; `G_3(N) = min f(A)` over `|A| = N`. Erdős #201(ii) asks
whether `R_3(N)/G_3(N) → 1`.

Following the terminology of the December 2026 deficient-host work
(rolottr/erdos-201-deficient-hosts, EPAD submission p2rhht, which treated
`m = 73` and `m = 81`), an odd integer `c` is a **sum-blocking centre** for
`[0, m)` if

```
f(2·[0, m) ∪ {c}) = R_3(m),
```

i.e. adjoining `c` to the dilated interval does not create a 3-AP-free set
one larger than the interval itself allows. (The even part alone gives
`f ≥ R_3(m)`, so this is the statement that no 3-AP-free
`(R_3(m)+1)`-subset exists.)

## Results

Exact centre sets `S_m` (all odd `c`; see the lemma below for `c` outside
the scanned range), with `k = R_3(m) + 1` from OEIS A003002:

| m | R_3(m) | k | S_m |
|---|--------|---|-----|
| 40 | 15 | 16 | 3, 9, 11, 13, 15, 21, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 57, 63, 65, 67, 69, 75 |
| 50 | 16 | 17 | ∅ |
| 53 | 17 | 18 | 41, 49, 51, 53, 55, 63 |
| 57 | 18 | 19 | 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65, 67 |
| 62 | 19 | 20 | 41, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65, 67, 69, 71, 73, 75, 77, 81 |
| 70 | 20 | 21 | ∅ |

In particular there is no sum-blocking centre at `m = 50` or `m = 70`:
the dilated-interval-plus-one-odd construction cannot produce deficient
hosts of sizes 51 or 71. (Other host shapes are not ruled out; sizes 51
and 71 remain undecided by this work.)

**Closure of the m = 50 family.** For every finite set `C` of odd integers,
`f(2·[0, 50) ∪ C) = 16` holds only for `C = ∅`. Indeed `|C| = 1` is the
empty centre set above; for `|C| = 2` with both elements in `[1, 97]` the
repository stores an explicit 3-AP-free 17-subset for each of the
`C(49, 2) = 1176` pairs; if some element lies outside `[1, 97]` the lemma
below applied to that singleton already gives a 17-subset; and
`|C| ≥ 3` contains a pair, and `f` is monotone in the host.

## Lemma (centres outside the scanned range)

Let `c` be odd with `c ≤ -1` or `c ≥ 2m - 1`, and let `T ⊆ [0, m)` be
3-AP-free with `|T| = R_3(m)`. Then `2T ∪ {c}` is 3-AP-free, so `c` is not
a centre. Proof: a 3-AP meeting `c` and two even points either has `c` as
midpoint, giving `x + y = c` with distinct `x, y ∈ T`, whence
`1 ≤ c ≤ 2m - 3`; or has `c` as an endpoint, giving an odd number equal to
an even number (`c + 2y = 4x` or `2x + c = 4y`), impossible. ∎

Hence scanning odd `c ∈ [1, 2m - 3]` (done here; `m = 62, 70` were scanned
for `c < m` and completed by the reflection `x ↦ 2m - 2 - x`, which maps
the host family to itself) decides all odd `c`.

An explicit 16-set in `[0, 50)` for the lemma at `m = 50`:
`{0, 1, 3, 4, 9, 10, 12, 13, 27, 28, 30, 31, 36, 37, 39, 40}`.

## Method and verification

- For each `(m, c)`: SAT instance "host contains a 3-AP-free k-subset"
  (3-AP triple clauses + cardinality), solved with Kissat 4.0.5.
  SAT answers are stored as explicit witnesses in `data/results.json`
  (1440 witnesses including the 1176 pairs) and checked literally by
  `verify.py` (subset, size, distinctness, no 3-AP, by direct triple
  enumeration), with negative controls.
- UNSAT answers (the centres) were computed with a sequential-counter
  at-least-k encoding (equivalence form) and independently re-run with a
  second encoding sharing no cardinality code: Sinz at-most-(n-k)
  sequential counter on negated variables (`verify2.py`). Both encodings
  were validated against brute force on random small instances
  (60 instances each) before use; an earlier defective at-least encoding
  was caught exactly by that validation and discarded.
- `R_3(m)` values are taken from OEIS A003002 (see `NOVELTY.md`); they are
  inputs, not re-proved here. If an `R_3(m)` value were wrong, the
  corresponding row would need recomputation.
- Search was run under `nice -n 10`. Kissat is not bundled.

## Reproduce

```
python3 verify.py                     # literal witness check (fast)
KISSAT=/path/to/kissat python3 verify.py --centres   # + UNSAT rerun, encoding 1
KISSAT=/path/to/kissat python3 verify2.py            # UNSAT rerun, encoding 2
./run_tests.sh                        # witness check + hashes
```

## Attribution and disclosure

Signed: David Balsa <davidbp87@gmail.com>. David authorised this work and
consented to submission under his name; he did not personally verify the
computation. The mathematics, code and text were produced by Muse
(Meta) Spark 1.3. No human peer review. Prior deficient-host work credited
in `NOVELTY.md` (backlands420; rolottr / Nicolas Fernando Martini).
