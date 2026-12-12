# Maths: OEIS submissions

Last built 11 Dec 2026; updated 12 Dec 2026 (Brisbane). AI-assisted work; no person checked each value by hand.

## Bottom line

- New terms, checked bounds and one proof for 12 OEIS sequences, plus a cross-reference on A027697, are deposited on Zenodo: [10.5281/zenodo.25073723](https://doi.org/10.5281/zenodo.25073723) [sourced: M1 (package contents); M2 (DOI)].
- 1 of the 13 edits is proposed at the OEIS (A375007). 12 are not filed [sourced: M3]. Count: 1 + 12 = 13 [derived].
- The A402593 edit was refused by the OEIS edit page ("You have too many active edits pending") while A375007 was waiting. The others wait their turn [sourced: M3].
- Highlight: a proof that A394694(n) = ceil(d(n-1)/2) + [n-1 pronic] for n >= 2. It settles the first conjecture in A394694 and gives A402593 a(48)-a(72) [sourced: M1].

## The 13 edits

"Status" is the OEIS state on 11 Dec 2026 [sourced: M3]. "Proposed" means an edit is waiting for the OEIS editors. "Not filed" means it has not been entered.

| Sequence | What we offer | Status |
|---|---|---|
| [A375007](https://oeis.org/A375007) | Comment: a reduction argument, and a new row of the b(z) table: 10^9, 2637 [sourced: M4]. The argument was not proof-checked again on 11 Dec [sourced: M4] | proposed (revision #10, with an editor note giving the Zenodo DOI) [sourced: M3] |
| [A402593](https://oeis.org/A402593) | New terms a(48)-a(72), b-file for n = 1..72, and the proof above [sourced: M1, M4] | not filed (edit page refused: too many pending edits) [sourced: M3] |
| [A365339](https://oeis.org/A365339) | Comment: a(n) = pi(n) + 64 checked for every n from 31957 to 2*10^8 by two independent programs [sourced: M1, M4] | not filed [sourced: M3] |
| [A367910](https://oeis.org/A367910) | New terms (DATA extended) [sourced: M4] | not filed [sourced: M3] |
| [A368184](https://oeis.org/A368184) | New terms (DATA extended) [sourced: M4] | not filed [sourced: M3] |
| [A373669](https://oeis.org/A373669) | New terms (DATA extended) [sourced: M4] | not filed [sourced: M3] |
| [A401273](https://oeis.org/A401273) | New terms (DATA extended) [sourced: M4] | not filed [sourced: M3] |
| [A398118](https://oeis.org/A398118) | New terms (DATA extended) [sourced: M4] | not filed [sourced: M3] |
| [A400127](https://oeis.org/A400127) | One term appended [sourced: M4] | not filed [sourced: M3] |
| [A395914](https://oeis.org/A395914) | Three terms appended [sourced: M4] | not filed [sourced: M3] |
| [A372430](https://oeis.org/A372430) | Comment only; DATA unchanged [sourced: M4] | not filed [sourced: M3] |
| [A352322](https://oeis.org/A352322) | Comment only; DATA unchanged [sourced: M4]. Not first: see the A352322 note below | not filed [sourced: M3] |
| [A027697](https://oeis.org/A027697) | Optional pointer to A130911; not a new result (our check to 2*10^10 is far below the 10^19 already reached there) [sourced: M4] | not filed [sourced: M3] |

How many new terms each DATA extension adds was not counted for this page.

## How the numbers were checked

- Each result was computed by two independent programs (C and Python) written with an AI assistant (Claude) [sourced: M1, M4].
- No person checked each value by hand [sourced: M1].

## Sources

- M1: Zenodo package README, /home/claude/zen_oeis/README.md (stamp zen_oeis/stamps, Sectigo 10 Dec 2026 22:57:25 GMT). Copy: sources/oeis/zen_oeis_README.md.
- M2: /home/claude/redteam_list/Hunts Not Done Worth Doing v1.0 11Dec2026.md, line 41 (stamp redteam_list/stamps, Sectigo 11 Dec 2026 02:30:06 GMT). Live: https://doi.org/10.5281/zenodo.25073723
- M3: /home/claude/aimB/oeis_submit_v1_0/FILED_LOG_v1_0.tsv (written after that folder's stamp, so first stamped with this folder). Copy: sources/oeis/FILED_LOG_v1_0.tsv.
- M4: paste files /home/claude/aimB/oeis_submit_v1_0/A*.md (stamp aimB/oeis_submit_v1_0/stamps, Sectigo 10 Dec 2026 22:33:04 GMT).

## Round 3 (11 Dec 2026), added after this page was first built
- 21 new terms in 6 sequences: A402203 a(29)-a(30); A402204 a(28)-a(29); A403325 a(16); A403328 a(16)-a(21); A398794 a(30)-a(33); A403329 a(16)-a(21). 2+2+1+6+4+6 = 21. Each value from two independent programs. Not filed [measured].
- Proofs of 5 conjectures (A397588, A394407, A394815, A394399, A394757), each brute-forced and read line by line by an isolated AI checker: 5 of 5 OK [measured]. Not filed. An AI check is not a referee's check.
- A365339: conjecture checked for every n from 31,957 to 2,000,000,000 by two C programs, 0 mismatches [measured]. A check to a bound is not a proof.
- Deposited: [10.5281/zenodo.25084620](https://doi.org/10.5281/zenodo.25084620) (Zenodo v2 of the OEIS record) [sourced].

## Prior work and corrections (12 Dec 2026)

- **A398794 a(30)-a(33): not first.** Omar Javier Said Duran deposited a(1)-a(40) of this sequence (his a_{5,1}(n)) on Zenodo on 10 Dec 2026 at 16:16 UTC: [10.5281/zenodo.25061681](https://doi.org/10.5281/zenodo.25061681). Our terms were deposited on 11 Dec 2026 at 09:34 UTC, about 17 hours later, so they came after his. The values agree: a(30)-a(33) = 6394013, 13089015, 26742649, 54529224 in both, and a(1)-a(33) are identical [measured: /home/claude/corrections_12Dec_v1_0/VERIFY_A398794_v1_0.txt]. Ours, made by a different method (brute force and a residue-class tree), is an independent confirmation of his terms, not a first. He also gives a(34)-a(40).
- **A352322 "Conjecture verified up to 4*10^9": not first in substance.** Tony Newton's preprint of 21 Nov 2026, [10.5281/zenodo.24419487](https://doi.org/10.5281/zenodo.24419487), claims a proof of Eldar's conjecture that the longest run of greedy Pell-Niven numbers is three (and of the lazy companion, A352345). It says it is not yet independently reviewed. Our check to 4*10^9 (deposited 10 Dec 2026) only checks numerically a statement already claimed proved; it extends the direct range (his direct check reaches 10^6, Eldar's 2*10^8) and nothing more [sourced: Zenodo 24419487, read 12 Dec 2026].
- The checks above were done with AI tools; no person checked each record by hand.

## Filed on Zenodo, 11 and 12 Dec 2026 (not peer reviewed)

"Filed" means deposited on Zenodo, which does not review content. Source for every row: the Zenodo record, title and description read from the Zenodo API on 12 Dec 2026 (Z2). AI-checked; no person checked each record by hand.

| Filed | What | Key figure | Record |
|---|---|---|---|
| 2026-12-11 | Width bounds for two open 11-omino rectangle-tiling cases (fcf040, f8f880; drakou111 Rectifiable Polyominoes catalogue). Two separately written solvers agree on every width; no open case is settled and no tiling was found. AI-checked; no person checked each record by hand. | fcf040: no rectangle of width 45 or less, so at least 230 copies (catalogue: at least 201); f8f880: no rectangle of width 37 or less, so at least 152 copies [sourced: Z2] | Filed, not peer reviewed: [10.5281/zenodo.25092012](https://doi.org/10.5281/zenodo.25092012) |
| 2026-12-11 | Proof that [A403328](https://oeis.org/A403328)(n) = [A403267](https://oeis.org/A403267)(n) for all n >= 7 (maximum permanent of Hessenberg-Toeplitz matrices on 1..n+1), settling Fatih Sik's conjecture on A403328. An isolated AI referee found no error; no person has refereed it. AI-checked; no person checked each record by hand. | All n >= 7; two independent programs agree for n = 2..120 [sourced: Z2] | Preprint, filed, not peer reviewed: [10.5281/zenodo.25092096](https://doi.org/10.5281/zenodo.25092096). Latest version 1.4 (paper v0.5, 12 Dec 2026): [10.5281/zenodo.25110793](https://doi.org/10.5281/zenodo.25110793) |
| 2026-12-12 | New term and bound for [A401614](https://oeis.org/A401614) (minimal self-describing skyline). Two exhaustive searches; both reproduce all 36 published terms. Confirms a(n+1) >= a(n)+2 at n = 35 and 36: a term check, not a proof. AI-checked; no person checked each record by hand. | a(36) = 126; a(37) >= 128 [sourced: Z2] | Filed, not peer reviewed; not accepted by the OEIS: [10.5281/zenodo.25106856](https://doi.org/10.5281/zenodo.25106856) |
| 2026-12-12 | A403328 proof, versions 1.3 and 1.4 (paper v0.4 and v0.5). Corollary 7 corrected to n >= 2 after an independent review; cites T. Goy (2019) for the permanent recurrence and the later Lean 4 proof by E. Bunel Horriere, which is a different argument and does not check this one. Not peer reviewed and not independently checked by another person. | Corollary 7: n >= 2 (n = 1 gives 2, OEIS has 1) [sourced: Z3] | Filed, not peer reviewed: [10.5281/zenodo.25110793](https://doi.org/10.5281/zenodo.25110793) |

## Sources for the 12 Dec additions

- Z2: Zenodo API records 25092012, 25092096 and 25106856, fetched 12 Dec 2026; copies in sources/zenodo/filed_11-12Dec2026/. Not stamped before this update.
- Z3: Zenodo API record 25110793 (version 1.4), fetched 12 Dec 2026; same folder; stamped 12 Dec 2026 03:54 UTC (manifest 23239e16).
