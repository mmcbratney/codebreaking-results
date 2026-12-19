# Gaps: items not traced to a time-stamped file

Last built 11 Dec 2026; updated 12 Dec 2026 (Brisbane). These figures or facts exist in unstamped files, PR titles or upstream profiles, but no hash-checked stamped file holding them was found by tools/trace2.py and tools/trace3.py. They are left off the pages until a stamped source is found or made.

## Cipher figures (CIPHERS.md)

| Target | Missing item | Where it is stated now (not stamped) |
|---|---|---|
| muzio1550 | Blind second transcription differed on 10 of 861 units | upstream profile at a613365 |
| rossi1537 | Unit figures 2,204 and 2,247 of 2,368; blind agreement 2,247 of 2,363 aligned units | upstream profile |
| augustoni1612 | Blind second transcription agreement figure | not found as a figure |
| pagni444 | Blind third transcription alone 1,347 of 1,521 | upstream profile |
| klingenberg1675 | Blind sibling decodes: #687 88.5%, #695 95.0%, #931 88.89% strict; only the 1 June letter at 95% (90 of 94) | PR titles; Zenodo v9 description; evidence bundle v4 README (manifest not stamped) |
| riva1722 | Per-letter range 73.7% to 90.9% | upstream profile |
| quemnovit1627 | Blind reader figures 62/104 and 49/110; reader 1 93/103 | upstream profile (the stamped README gives reader 1's 93 of 103 as the first count, withdrawn as the headline) |
| petkum1665 | Pooled 562 of 819 (559 of 819 with the blind reader); #1297 near-miss "5 of 7 at the 65% line, none read" | upstream profile; PR title |
| pentz1636 | Vienna 17/33 = 51.52% (maintainer 16/33 = 48.48%) | PR #522 title; upstream profile |
| heespen1676 | 9 of 60 word units (15.0%) | PR #523 title; upstream profile |
| magdeburg1647 | Blind reader agreement | not found as a figure |
| gonzaga1549 (27 May) | Blind reader | not found |
| corsi1513 | Strict judge 633 of 847 (doc 620), 370 of 668 (doc 623), 457 of 616 = 74.2% (doc 633) | upstream profile; Zenodo v8 description |
| renard1549/vienna | Any figure of ours | none stated |
| ercole1547 | Corrected word figure 76 of 97 = 0.784 after review of #933 | upstream profile |
| baselanv9 | 113 of 225 words; strict judge 747/1,138 = 0.656; pass 3 389/415 (93.7%) on f. 25r | upstream profile; Zenodo v12 description |
| vocbatavia, fenian1885letter2, zablocki1780, ogrodzki1774, jablonowski1791 | Which Zenodo version holds each | not stated in the Zenodo descriptions saved here |
| fenian1885letter2 | Blind AI second reading 70/71 pairs | upstream profile |
| zablocki1780 | Per-piece shares 0.657 to 0.846 as a set | upstream profile |
| zobel1629 | Any figure | not looked for |
| oginski1772, gerlach1252, zablocki1780 | Zenodo v14 DOI (v14 holds PRs #1294, #1282, #1284) | /home/claude/zen14/README_v14.md gives v13 only (10.5281/zenodo.24849348), not stamped |

## Other gaps

- PR numbers, merge dates and merge route come from a GitHub search snapshot of 11 Dec 2026 (sources/github/pr1.json). It was not stamped before this folder; this folder's stamp is its first.
- Zenodo version DOIs come from a Zenodo API snapshot and saved record descriptions (sources/zenodo/). Not stamped before this folder.
- The OEIS filing log (FILED_LOG_v1_0.tsv) was written after its folder's stamp; this folder's stamp is its first.
- For the 8 PRs under "Other PRs" that were closed without a GitHub merge, whether their content landed upstream was not checked.
- The new Zenodo cipher omnibus (v4.0, folder /home/claude/zen_omnibus_v4) was still being built when this page was made; its DOI is not known and it is not cited.
- The project's EN-DECISIONS files (merged and PR lines) could not be read from this agent (no Projects tool). PR facts were taken from GitHub instead. A cross-check against EN-DECISIONS is still to do.
- How many new terms each OEIS DATA extension adds was not counted.
- Added 12 Dec 2026: the figures for the eleven Zenodo records filed on 11 and 12 Dec 2026 (MATHS.md, OTHER.md) are taken from the Zenodo descriptions, not traced to the stamped working folders; the API copies (sources/zenodo/filed_11-12Dec2026/) are first stamped with this update.
- Added 12 Dec 2026: quemnovit1627, PR #1785 figures (0.875 against 0.548, 16 of 16) come from the Cyphersolver NOTES.md on main at 6d72874, an upstream file not stamped by us before this update.
- Added 19 Dec 2026: the MATHS.md additions of 19 Dec cite files stamped that day (four RFC 3161 stamps each; OpenTimestamps failed). Only the M1 prior-art file is copied into sources/; the paper v0.7 CHANGES file, the A403328 prior-art file and referee report, the M1 README and the A401496 referee report are cited by path and hash only (the last two hold proof text that is not filed). Corrected the same evening: the three proofs first listed as claimed are not first (see MATHS.md); the GitHub evidence is search-API results only (repository names, creation dates, descriptions), the earlier proofs' files were not opened or checked, and commit dates were not verifiable. The Zenodo records of other authors named there were read by title and description only, and the live OEIS pages were not read.
- Added 19 Dec 2026: tools/check_pages.py stops at its first traced figure on this machine, because the stamped folder /home/claude/gerlach_source185/ cited in tools/TRACE.tsv is not present here. The check was not completed for this update.
