# Novelty check (2026-12-30, before computing and refreshed before publishing)

Negative search results are not proof of priority; gaps are listed.

## What was already known

- Erdős #201(ii) is open (whether `R_3(N)/G_3(N) → 1`, and whether
  `G_3(N) < R_3(N)` infinitely often). EPAD submissions checked
  2026-12-30: p2rhht (PARTIAL 2026-12-23, deficient sizes
  60, 64, 76, 77; exact sum-blocking centres at m = 73,
  S_73 = {53, 61, 69, 71, 73, 75, 83, 91}; exact 22-set classification at
  m = 73; no centre at m = 81), 8x4smr (VERIFIED 2026-12-23, deficient
  sizes 26, 27, 30–38, 40–46, 54, 55, 58, 59, 63, 74, 75), vq22v3,
  wgh9zb, bc6vwn, q45r2n, nfehyz (other k / constants / Lean).
  No EPAD row found giving centres at m = 40, 50, 53, 57, 62 or 70, or
  the m = 50 pair closure.
- GitHub: rolottr/erdos-201-deficient-hosts (created 2026-12-23) is the
  m = 73 / m = 81 source above; backlands420/erdos-201-separations is
  the earlier deficient-size source. Web/GitHub search 2026-12-30 found
  no other centre table.
- OEIS A003002 (r_3(n)), entry read 2026-12-30 including its Links:
  terms give R_3(40)=15, R_3(50)=16, R_3(53)=17, R_3(57)=18,
  R_3(62)=19, R_3(70)=20, R_3(71)=21, R_3(77)=22; b-file table
  n = 0..211 linked from the entry (Cariboni). A003002 is about R_3
  itself, not about centres; no centre sequence was identified in its
  cross-references (A003003, A003004, A003005, A065825, …).
- Zenodo / DataCite: web searches 2026-12-30 for Erdős #201 deficient
  hosts / sum-blocking centres returned no record beyond the EPAD/GitHub
  items above. Gap: searches were by web index, not exhaustive API
  metadata queries; metadata-only records could be missed.
- teorth/erdosproblems database: #201 listed open; no prize found for
  #201 in the sources checked. Gap: the erdosproblems.com forum thread
  for #201 was not read in full (site restricts AI agents), and GitHub
  code search was not exhaustive.

## Claim made here

Exact sum-blocking centre sets at m = 40, 50, 53, 57, 62, 70 (extending
the m = 73 and m = 81 cases of p2rhht), emptiness at m = 50 and m = 70,
and closure of the m = 50 dilated family (only C = ∅ keeps f = 16).
No new deficient size, no exact G_3 value, and no asymptotic claim.
