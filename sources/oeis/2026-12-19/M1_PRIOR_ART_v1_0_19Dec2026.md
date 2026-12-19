# PRIOR_ART: Task M1 (open conjectures in the integer-sequence literature) v1.0, 19 Dec 2026

Prepared by an AI agent (Claude). Queries run 19 Dec 2026, about 07:00 to 08:30 UTC (17:00 to 18:30 Brisbane). Saved responses are in `dl/` and `dl/pa/`. Scripts are in `scripts/`.

## Bottom line

1. This field is crowded. Of 299 recent OEIS entries (A398000 to A403793 in the mirror) that carry a conjecture or "empirical" line, 51 already have at least one Zenodo record naming the A-number, most of them proofs deposited within days of the entry. [measured: `dl/pa/zen_batch.tsv`, 248 zero-hit + 51 with hits = 299, 0 errors]
2. Of the ten best candidates, seven were already settled by others and were dropped (items 3 to 9 in the table). Three were open as far as these searches show and were proved here: A401496, the trio A400216/A400217/A400218, and A403338.
3. One "empirical" line turned out to be a 1954 theorem: A403084, a(n) == p(11n) (mod 11), is the first congruence in Atkin and Swinnerton-Dyer's list for modulus 11. [sourced: Bilgici and Ekin 2014, Theorem 1.1, `dl/be11.pdf`]
4. Limits. No live oeis.org page was opened (rule). Google Scholar was not queried. GitHub code search was not run (the session proxy blocked GitHub API calls in the earlier P1 task; not retried here). The Zenodo files of other authors were not opened; their titles and descriptions were read. A proof may exist somewhere these searches do not reach.

## Our own deposits (not prior art; listed to avoid duplication)

Zenodo API, query `McBratney AND OEIS` and `McBratney AND sequences` (all versions), 19 Dec 2026. [measured]

1. 25073723 and 25084620, "New terms, checked bounds and a proof for twelve OEIS sequences (A402593, A365339 and others)", 11 Dec 2026. From the description of 25084620 (`dl/zen_25084620.json`), it covers: proof for A394694 / A402593; A365339 checked to 2*10^9; new terms for A367910, A368184, A373669, A401273, A398118, A400127, A395914; bounds or comments for A375007, A372430, A352322; cross-reference A027697 to A130911; version 2 adds terms for A402203, A402204, A403328, A403325, A403329, A398794 and proofs of conjectures in A397588, A394407, A394815, A394399, A394757. The record's own correction note says the A398794 terms and the A352322 check were not first.
2. 25092096, 25109334, 25109437, 25110793: the A403328 proof (versions).
3. 25107935: A401168 (floor formula checked, missing step named). 25107550: A403159 terms. 25106856: A401614 terms.
4. None of the sequences attempted in this task (A401496, A400216, A400217, A400218, A403338) appears in any of these. [measured: text search of the descriptions]

## The ten best candidates

Sources: Z = Zenodo API (`q=<A-number>`, newest first), A = arXiv API (`all:<A-number>`), O = OpenAlex (`search=<A-number>`), MO = MathOverflow and MSE = Math Stack Exchange (Stack Exchange API, search/excerpts).

| # | Sequence and statement | Z | A | O | MO / MSE | Verdict |
|---|---|---|---|---|---|---|
| 1 | A401496, five formula lines for the number of labelled Riordan graphs with Riordan complement | 1 hit: Mesinga Mwafise, riordan-graph-enumerator (23979734; software by the entry's author; description has no proof) | 0 | 1 (same software) | 0 / 0 | Open as far as found. Proved here |
| 2 | A400216, A400217, A400218, conjectured g.f.s | 0, 0, 0 | 0, 0, 0 (first run: timeouts and HTTP 429; retry clean) | 0, 1 unrelated, 0 | 0 / 0 each | Open as far as found. Proved here (routine) |
| 3 | A402341, 2-adic valuation of central coefficients | 1 hit: Levinstein, 24552348, created 2026-11-26T07:14 UTC, proves it for all 2^r, Lean 4 | 0 | not run by number | 0 / 0 | Already proved. Dropped |
| 4 | A403080, T(n, n(n-1)) = n!^2 or (n-1)!(n+1)! | 1 hit: Uthkarsha, 25142667, created 2026-12-13T04:18 UTC; description says the Lean part verifies only a lower bound | 0 | 2 | 0 / 0 | Claimed proved. Dropped |
| 5 | A402918, area formula and g.f. for right-angle spirolaterals | 1 hit: Malek, 25321204, created 2026-12-17T08:56 UTC | 0 | 1 | 0 / 0 | Claimed proved. Dropped |
| 6 | A400778, mirror-curve recurrences and bound | 2 hits: Shtabtsovsky 24546586 (26 Nov 2026, product formula); Fan 24655465 (29 Nov 2026, Lean) | 0 | 2 | 0 / 0 | Already proved. Dropped |
| 7 | A403164, conjectured g.f. | 1 hit: Delssin, 25135387, created 2026-12-12T20:06 UTC ("proposed" proof, awaiting review) | 0 | not run | 0 / 0 | Claimed proved. Dropped |
| 8 | A401899, eigenvalue count for Fibonacci-weighted cycles | 2 hits: Jandhyala 24718634 (1 Dec 2026); Das 24635696 (30 Nov 2026) | 0 | not run | 0 / 0 | Already proved (the a(4F(k)) part; the "sparse set" part is treated computationally there). Dropped |
| 9 | A400701 with A374338, lattice growth formulas | Ma, 24483900 and 24483571 (23 Nov 2026) | 0 | 3 | 0 / 0 | Already proved. Dropped |
| 10 | A403338, divisibility by 144 | 0 | 0 | 1 unrelated | 0 / 0 | Open as far as found. Proved here |
| 11 (extra) | A403084, a(n) == p(11n) mod 11 | 0 | 0 | not run | 0 / 0 | Known since 1954 (see below). Not re-proved |

Positive controls. Zenodo: `A403328` returns our own record and Bunel Horriere's (3 hits). arXiv: `"Hessenberg-Toeplitz"` returns 4 papers. Stack Exchange: `A000108` returns 5 items on each site; note that a search for `A403328` returns 0 on both, so Stack Exchange is a weak check for A-numbers this recent. OpenAlex: `A401496` returns the author's software record. [measured: `dl/pa/run1.txt`, `dl/pa/arxiv_retry.txt`]

## Detail by attempted statement

### A401496 (Riordan graphs with Riordan complement)

1. Mirror entry: revision #9, 4 Nov 2026; five "Conjecture" formula lines, no proof link. [measured]
2. Source of the problem: Cheon, Jung, Kitaev, Mojallal, "Riordan graphs I: Structural properties", arXiv:1710.04604v2 (Linear Algebra Appl. 579 (2019) 89-135). Section 2.6 notes that complements of Appell-type Riordan graphs are Riordan and that in general the complement need not be. Section 5, Problem 3: "Characterize Riordan graphs whose complements are Riordan in labelled and unlabelled cases." [sourced: `dl/rg1.txt` lines 1036-1049 and 2317-2318]
3. Zenodo `"Riordan graphs" AND complement`: 1 hit (the author's software). arXiv `"Riordan graphs" AND complement`: 0. arXiv `"Riordan graph" complement` (control): the five Riordan-graph papers appear. OpenAlex: 10 works, the Riordan-graph papers and unrelated ones. [measured: `dl/pa/run2.txt`]
4. Works citing the 2019 paper (OpenAlex `cites:W2962762546`): 11, read by title only: Riordan graphs II; Counting independent sets in Riordan graphs; Word-representability of Toeplitz graphs; Diameter of io-decomposable Riordan graphs of the Bell type; Encoding labelled p-Riordan graphs by words; Families of integral cographs within a triangular array; Riordan posets; Riordan-Krylov matrices; two Riordan-group papers; a history of a combinatorics group. None is about complements by title. Abstracts and full texts were not read. [measured: `dl/oa_rg1_cites.json`]
5. Not checked: Google Scholar's citing list (longer than OpenAlex's), MathSciNet, the journal version of the 2019 paper (the arXiv v2 text was used).

### A400216, A400217, A400218

1. Mirror entries: g.f. lines end "(conjectured)". No links to proofs. [measured]
2. All five sources: nothing relevant (table row 2).
3. The recurrence used is the textbook construction of the helix. I did not search for the generating functions as formulas.

### A403338

1. Mirror entry revision #9, 8 Dec 2026: "Empirical: a(n) is divisible by 144 for n >= 1 (checked for n <= 10000)". Sibling entries A403129, A403197, A401816, A403337, A403396 state 48, 72, 96, 24, 24 without the word "empirical" and without proof. [measured]
2. All five sources: nothing relevant (table row 10).
3. Not checked: Andrews and Berndt, Ramanujan's Lost Notebook Part II, chapter 14, and Berndt and Yee's paper on these series, which may contain the remark.

### A403084 (not attempted: already a theorem)

1. Statement in the entry: "Empirical: a(n) == A000041(11*n) (mod 11) ... (checked for n <= 3000)", where the g.f. is (q^11;q^11)_inf / ((q;q^11)_inf (q^10;q^11)_inf).
2. Bilgici and Ekin, "11-Dissection and modulo 11 congruences properties for partition generating function", Int. J. Contemp. Math. Sci. 9 (2014) 1-10, doi 10.12988/ijcms.2014.310116, quote as their Theorem 1.1 ("For m = 11, Atkin and Swinnerton-Dyer gave"): F(0,11) == P(0)/P(1) (mod 11), with y = q^11, F(0,11) = Sum p(11n) y^n, P(0) = (y^11;y^11)_inf and P(1) = (y;y^11)_inf (y^10;y^11)_inf. That is the statement, with y in place of q. [sourced: `dl/be11.txt` lines 100-112]
3. The primary source (Atkin and Swinnerton-Dyer, Some properties of partitions, Proc. London Math. Soc. (3) 4 (1954) 84-106) was not opened. [unverified at the primary source]
4. Numeric confirmation for n <= 600: 0 mismatches (`A403084_known/check_output.txt`). [measured]
5. A possible draft comment for the entry is in the README. It is a draft only.

## The Zenodo sweep

`scripts/zen_batch.py` took every entry in the mirror folders A398 to A403 whose comment or formula lines match "Conjectur", "conjectured", "It appears that" or "Empirical" (299 entries), and queried the Zenodo API once per A-number, 2.1 seconds apart. Result file `dl/pa/zen_batch.tsv` (sha256 begins 36fbbca9d744c7c4). 51 entries have hits; a hit is not always a proof (some are the entry author's own data deposit, some are our own records). Zero hits does not mean open: authors also post proofs on GitHub, arXiv or only in the OEIS entry.

Mirror state: shallow sparse clone of github.com/oeis/oeisdata, commit f18a7c94008e535ffaad9ba958205dc95e3faf75 (2026-12-18T03:03:37-05:00), folders seq/A398 to seq/A403 (983 + 984 + 922 + 909 + 750 + 390 = 4,938 entries).

AI-checked; no person has checked this by hand.
