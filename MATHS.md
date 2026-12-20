# Maths: OEIS submissions

Last built 11 Dec 2026; updated 12 Dec 2026, 19 Dec 2026 and 20 Dec 2026 (Brisbane). AI-assisted work; no person checked each value by hand.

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
| 2026-12-11 | Proof that [A403328](https://oeis.org/A403328)(n) = [A403267](https://oeis.org/A403267)(n) for all n >= 7 (maximum permanent of Hessenberg-Toeplitz matrices on 1..n+1), settling Fatih Sik's conjecture on A403328. An isolated AI referee found no error; no person has refereed it. AI-checked; no person checked each record by hand. | All n >= 7; two independent programs agree for n = 2..120 [sourced: Z2] | Preprint, filed, not peer reviewed: [10.5281/zenodo.25092096](https://doi.org/10.5281/zenodo.25092096). Latest version 1.4 (paper v0.5, 12 Dec 2026): [10.5281/zenodo.25110793](https://doi.org/10.5281/zenodo.25110793). Correction, 19 Dec 2026: the author declaration in version 1.4 is withdrawn; see the 19 Dec 2026 correction below [sourced: M5] |
| 2026-12-12 | New term and bound for [A401614](https://oeis.org/A401614) (minimal self-describing skyline). Two exhaustive searches; both reproduce all 36 published terms. Confirms a(n+1) >= a(n)+2 at n = 35 and 36: a term check, not a proof. AI-checked; no person checked each record by hand. | a(36) = 126; a(37) >= 128 [sourced: Z2] | Filed, not peer reviewed; not accepted by the OEIS: [10.5281/zenodo.25106856](https://doi.org/10.5281/zenodo.25106856) |
| 2026-12-12 | A403328 proof, versions 1.3 and 1.4 (paper v0.4 and v0.5). Corollary 7 corrected to n >= 2 after an independent review; cites T. Goy (2019) for the permanent recurrence and the later Lean 4 proof by E. Bunel Horriere, which is a different argument and does not check this one. Not peer reviewed and not independently checked by another person. | Corollary 7: n >= 2 (n = 1 gives 2, OEIS has 1) [sourced: Z3] | Filed, not peer reviewed: [10.5281/zenodo.25110793](https://doi.org/10.5281/zenodo.25110793). Correction, 19 Dec 2026: the author declaration in this version is withdrawn; see the 19 Dec 2026 correction below [sourced: M5] |

## Sources for the 12 Dec additions

- Z2: Zenodo API records 25092012, 25092096 and 25106856, fetched 12 Dec 2026; copies in sources/zenodo/filed_11-12Dec2026/. Not stamped before this update.
- Z3: Zenodo API record 25110793 (version 1.4), fetched 12 Dec 2026; same folder; stamped 12 Dec 2026 03:54 UTC (manifest 23239e16).

## Correction, 19 Dec 2026: A403328 author declaration

- **The sentence saying the author checked every step is withdrawn.** The public Zenodo version 1.4 (paper v0.5, record 25110793) says "The author has read and checked every step of the proof". That sentence is wrong and is withdrawn. The author is not a mathematician and has not verified the proof by hand. AI tools (Claude models) produced the proof, the text and the programs, and AI referees reviewed it. No other person has checked it [sourced: M5].
- Paper v0.7 (19 Dec 2026) corrects the declaration. It now reads: "The author is not a mathematician and has not verified the proof independently by hand. No other person has checked it." That is the only change from v0.6 to v0.7; no mathematics, table, reference or number changed [sourced: M5].
- Zenodo version 1.5 (paper v0.7) was published on 19 Dec 2026: [10.5281/zenodo.25414699](https://doi.org/10.5281/zenodo.25414699). Its description withdraws the sentence and replaces the review-status note. Version 1.4 remains on Zenodo as published, with the withdrawn sentence, because Zenodo keeps every version [sourced: M12].
- **Later records by E. Bunel Horriere go further than ours.** Zenodo records 25106912 (v1.0.0, created 11 Dec 2026 22:03 UTC, about 8.5 hours after our first deposit, record 25092096, 11 Dec 2026 13:29 UTC), 25107722 (v2.0.0, 11 Dec 2026), 25151150 (v3.0.0, 13 Dec 2026) and 25155059 (v4.0.0, 13 Dec 2026). Across these versions Bunel Horriere proves more than the equality: that the maximiser is unique for n >= 3, a sharp gap bound, and the top three and top r values. They credit our deposit for the first proof [sourced: M6].
- Bunel Horriere's Lean 4 proof is the machine-checked one. Ours is a written proof that no proof assistant and no person has checked. Bunel Horriere's files were skimmed for these points, not read line by line [sourced: M6].
- An AI referee re-read the proof on 19 Dec 2026 and reported no mathematical error (19 code checks, 0 failures). An AI check is not a referee's check [sourced: M6a].

## 19 Dec 2026: three proofs written here that turned out not to be first

Correction, 19 Dec 2026 (evening): an earlier version of this section, posted the same day, listed these three items as "proofs claimed, not filed" and said the prior-art searches found no earlier proof. That was wrong. The searches had not included GitHub. A GitHub search run later the same day found earlier public proofs of all three. None of the three is ours to claim, and none will be filed as new [sourced: M10, M11].

- **[A401496](https://oeis.org/A401496) (labelled Riordan graphs whose complement, with the same labelling, is also Riordan): not first.** A Lean 4 proof of the entry's conjectured formulas, with the same test on (g, f), is public at github.com/A-guy-with-AI/A401496-proof (repository created 10 Nov 2026 13:38 UTC, 39 days before our note: 20 + 19 = 39). D. Blair's preprint draft (github.com/derekblair/math-proofs, headed 16 Nov 2026) also resolves the labelled case and gives a Lean 4 formalisation; its commit date was not verified. Our written proof of 19 Dec 2026 reaches the same statements and adds nothing new. An isolated AI referee had found it sound after repairs (2 repairable + 7 cosmetic defects = 9; 0 fatal); that does not change who was first [sourced: M9, M10].
- **[A403338](https://oeis.org/A403338) (divisibility by 144): not first.** Three public GitHub repositories carry Lean 4 proofs: joaquinkeonimenendez-ops/oeis-conjecture-proofs (created 11 Dec 2026), southever/oeis-a403338 (12 Dec 2026) and vtrzns-ux/lean-oeis-proofs (13 Dec 2026). Their files were not opened; the repository descriptions were read [sourced: M11].
- **[A400216](https://oeis.org/A400216), [A400217](https://oeis.org/A400217), [A400218](https://oeis.org/A400218) (Boerdijk-Coxeter helix generating functions): very probably not first.** A Lean target for these three generating functions was registered at lean4human on 10 Dec 2026 (repository name dated 20261210), and the-omega-institute/trureturing carries a problem file and a library entry for them. Whether a finished proof is merged in either place was not established; we make no claim [sourced: M11].
- Our error of process: proof work started before a GitHub search for the sequence number [sourced: M10, M11]. OEIS conjectures from late 2026 are being proved by AI proof projects that publish on GitHub, not on Zenodo or arXiv [sourced: M10 item 3 (no Zenodo, arXiv or OpenAlex hit for A401496); M11 (repositories for A403338, A400216)]. "Within days" is [unverified]: OEIS entry dates were not compared with repository dates. The GitHub search now comes first.
- The checks above were done with AI tools; no person checked each record by hand.

### Not first / already known (19 Dec 2026)

- **[A402341](https://oeis.org/A402341): not first.** Levinstein proved it first (Zenodo [24552348](https://doi.org/10.5281/zenodo.24552348), created 26 Nov 2026). Our re-proof is dropped. It was written before the prior-art search was run, which was our error of process [sourced: M7, M8].
- **[A403084](https://oeis.org/A403084): already known.** The entry's "Empirical" line, a(n) == p(11n) (mod 11), is a 1954 theorem of Atkin and Swinnerton-Dyer, as quoted by Bilgici and Ekin (Int. J. Contemp. Math. Sci. 9, 2014, Theorem 1.1). Not re-proved by us. The 1954 paper itself was not opened [sourced: M8].
- **Six further candidates were already settled or claimed by others and were dropped** (seven with A402341 above; 6 + 1 = 7 [derived]): A403080 (Uthkarsha, Zenodo 25142667, 13 Dec 2026, claimed); A402918 (Malek, Zenodo 25321204, 17 Dec 2026, claimed); A400778 (Shtabtsovsky, Zenodo 24546586, 26 Nov 2026; Fan, Zenodo 24655465, 29 Nov 2026); A403164 (Delssin, Zenodo 25135387, 12 Dec 2026, a proposed proof awaiting review); A401899 (Jandhyala, Zenodo 24718634, 1 Dec 2026; Das, Zenodo 24635696, 30 Nov 2026); A400701 with A374338 (Ma, Zenodo 24483900 and 24483571, 23 Nov 2026). The titles and descriptions of these records were read; their files were not opened [sourced: M8].
- The checks above were done with AI tools; no person checked each record by hand.

## Sources for the 19 Dec additions

Each folder below carries four RFC 3161 time-stamps (Sectigo, FreeTSA, DigiCert, GlobalSign) made on 19 Dec 2026; OpenTimestamps failed on all four folders. Only M8 is copied here; the other files are cited by path and hash.

- M5: /home/claude/lead/stamped/F1_v1_0/A403328_v0_7/CHANGES A403328 Proof Paper v0.7 19Dec2026.md, items 1, 2, 5, 6, 7 and 18 (sha256 7d3efc41...; stamp F1_v1_0/stamps, Sectigo 19 Dec 2026 04:20:13 GMT, manifest 3cedc993).
- M6: /home/claude/lead/stamped/P1_A403328_v0_6/PRIOR_ART P1 A403328 v1.0 19Dec2026.md, bottom line items 1-2 and query rows 4, 6, 7, 8, 9 (sha256 81b4cf60...; stamp P1_A403328_v0_6/stamps, Sectigo 19 Dec 2026 03:11:35 GMT, manifest 64a89a77).
- M6a: /home/claude/lead/stamped/P1_A403328_v0_6/REFEREE Report A403328 Proof Paper v0.3 19Dec2026.md, verdict items 1-4 (same stamp as M6).
- M7: /home/claude/lead/stamped/M1/README.md, bottom line items 1-6 and "The three proved statements" (sha256 25a440b1...; stamp M1/stamps, Sectigo 19 Dec 2026 08:27:03 GMT, manifest d1312269).
- M8: /home/claude/lead/stamped/M1/PRIOR_ART.md, the table of the ten best candidates and the detail sections (sha256 8b1c7df5...; same stamp as M7). Copy: sources/oeis/2026-12-19/M1_PRIOR_ART_v1_0_19Dec2026.md.
- M9: /home/claude/lead/stamped/M1_referee/A401496 Referee Report v1.0 19Dec2026.md, bottom line, sections 2, 5 and 7 (sha256 b79cfd2f...; stamp M1_referee/stamps, Sectigo 19 Dec 2026 08:37:56 GMT, manifest 45bcaab8). 
- M10: /home/claude/lead/stamped/M2/zenodo_A401496_v1_1/PRIOR_ART A401496 Filing Day v1.0 19Dec2026.md, verdict NOT FIRST, items 1 and 2 (stamp M2/stamps, Sectigo 19 Dec 2026 09:01:23 GMT, manifest 49688c0a). GitHub search API results; the commits API was not reachable, so only repository creation dates are verified.
- M12: /home/claude/lead/stamped/ZEN2/ZENODO_PUBLISHED_A403328_v1_5.txt (record id, DOI and file md5 values as returned by Zenodo on publication; stamp ZEN2/stamps, 19 Dec 2026).
- M11: /home/claude/lead/stamped/M3/ (GitHub search API responses for A403338, A400216 and A401496, saved 19 Dec 2026; repository names, creation dates and descriptions only).

## Filed on Zenodo, 20 Dec 2026 (not peer reviewed)

"Filed" means deposited on Zenodo, which does not review content. Each row is a proof or a correction offered for review, not a find. The proofs were generated by AI models under my direction and refereed by other AI models; no person has refereed them. Source for every row: the Zenodo record, read from the Zenodo API on 20 Dec 2026 (Z20). AI-checked; no person has checked this by hand.

| Filed | What | Key figure | Record |
|---|---|---|---|
| 2026-12-20 | Two proofs of Peter Bala's conjecture in [A363041](https://oeis.org/A363041) (14 May 2023): (\|A008275\|)^-1 * A164652 * A008277 = I_1 + A363041 (direct sum), with A008275 and A008277 the Stirling numbers of the first and second kind and A164652 the Hultman triangle. Proof 1 (column exponential generating functions) generated by Gemini (Google); Proof 2 (Lah numbers) generated by Grok (xAI); Claude (Anthropic) refereed both line by line and found each sound. Prior-art searches found no earlier proof, as far as checked. The appendix on the A129825 row-sum remark is not part of the OEIS edit and still waits on an outside check. AI disclosure: the proofs are AI-generated. AI-checked; no person has checked this by hand. | Exact checks: 0 mismatches over 400 x 400 entries without an inverse, 200 x 200 with an explicit inverse, 150 x 150 by an independent script; three negative controls fail as they should [sourced: Z20] | Filed, not peer reviewed: [10.5281/zenodo.25439826](https://doi.org/10.5281/zenodo.25439826). OEIS edit submitted for review on 20 Dec 2026 (edit #27, status "proposed"); not accepted [sourced: Z21] |
| 2026-12-20 | Elementary proofs of three "It appears that" statements: [A383915](https://oeis.org/A383915), a(n+1) - a(n) = 4*A162431(n); [A386849](https://oeis.org/A386849), a(2n+3) = A000217(A082183(n+1)) for n >= 1; [A383776](https://oeis.org/A383776), (11(n-2) + 3 + 6/n) Catalan(n-2) lattice points for n >= 2. For A383776 the count also follows from the general results of Pitman and Stanley (arXiv:math/9908029, eq. (33)), Athanasiadis (arXiv:2510.23903) and Correia ([10.5281/zenodo.24949357](https://doi.org/10.5281/zenodo.24949357)); our contribution there is only the direct proof and the closed form. AI disclosure: proofs generated by W-BLIND-01, a Claude Fable 5.2 worker (Anthropic); refereed by Claude (Anthropic) and, separately, Grok (xAI), both finding all three sound. AI-checked; no person has checked this by hand. | Exact checks with negative controls: A383915 to n = 3000, A386849 to n = 1500, A383776 by enumeration to n = 8 and by dynamic programming to n = 400 [sourced: Z20] | Preprint, filed, not peer reviewed (version 1.1): [10.5281/zenodo.25439874](https://doi.org/10.5281/zenodo.25439874). OEIS edits prepared, not yet submitted: the OEIS edit page refuses new edits while the A363041 edit is pending ("too many active edits pending"); to be submitted after it is reviewed [sourced: Z21] |
| 2026-12-20 | Corrections to comments in [A370753](https://oeis.org/A370753) (entry by Stefano Spezia). "The only fifth powers are 1 and a(32)" and "the only seventh powers are 1 and a(128)" are false: Fermat's little theorem gives infinite families n = (5m-3)^5 and n = (7m-5)^7, first new members n = 16807 = 7^5 and n = 4782969 = 9^7. The square comment is false too (a(2) = 4 is a square; a(11) is not); the exact condition, with a short proof: a(n) is a square iff n is even or n = 2k^2 + 1. Grok (xAI), with its own code, is the independent non-Anthropic check (report K11). Whether the families are complete is open; the cube and sixth-power statements are not covered; the fourth-power statement is open. AI disclosure: found and checked with Claude (Anthropic) and Grok (xAI). AI-checked; no person has checked this by hand. | For n <= 1000 the square comment is wrong 478 times (201 + 277); the exact condition has 0 mismatches; Grok: 0 mismatches up to n = 6,000,000 [sourced: Z20] | Preprint, filed, not peer reviewed: [10.5281/zenodo.25440061](https://doi.org/10.5281/zenodo.25440061). OEIS edit prepared, not yet submitted: the OEIS edit page refuses new edits while the A363041 edit is pending ("too many active edits pending"); to be submitted after it is reviewed [sourced: Z21] |

## Sources for the 20 Dec additions

- Z20: Zenodo API records 25439826, 25439874 and 25440061, fetched 20 Dec 2026; copies in sources/zenodo/filed_20Dec2026/ and /home/claude/lead/out/SITES_20Dec/sources/ (stamp SITES_20Dec/sources/stamps, Sectigo 20 Dec 2026 05:36:33 GMT, manifest 3de6213d).
- Z21: /home/claude/lead/out/ZEN_PUB_20Dec/DEPOSITS.md, OEIS lines (A363041 edit #27 "proposed"; the other four edits refused, "too many active edits pending"); stamp ZEN_PUB_20Dec/stamps.
