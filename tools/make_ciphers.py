# Builds CIPHERS.md from sources/github/prmap.json plus the hand-checked figure lines below.
# Every figure below was found in a hash-verified stamped file (tools/trace2.py, trace3.py); keys S1.. are listed at the foot.
import json,os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pm=json.load(open(D+'/sources/github/prmap.json'))
CON='[10.5281/zenodo.24210369](https://doi.org/10.5281/zenodo.24210369)'
def V(n,label): return f'{label} [10.5281/zenodo.{n}](https://doi.org/10.5281/zenodo.{n})'
v6=V(24267269,'v6'); v7=V(24268383,'v7'); v8=V(24268680,'v8'); v9=V(24275030,'v9'); v11=V(24496173,'v11'); v12=V(24526781,'v12')
R=[
('muzio1550','Girolamo Muzio to Ferrante Gonzaga, Rome, 11 Jan 1550',
 'c. 3r: 0.909 of words read by the word rule; 844 of 860 cipher units read by the key [sourced: S1]',
 'Blind second transcription made; its agreement figure is not traced (GAPS)', v6),
('rossi1537','Pier Maria Rossi to Ferrante Gonzaga, 4 and 8 Nov 1537',
 'Word rule: letter A 0.937, letter B 0.940, both 0.938 [sourced: S1]',
 'Blind shape test agrees with a second look on 82.8% [sourced: S1]', v6),
('augustoni1612','Letter catalogued as Girolamo Augustoni, 9 Oct 1612',
 '82 of 113 cipher words read (72.6%); reviewer strict count by units 537 of 587 (91.5%) [sourced: S1]',
 'Blind second transcription made; agreement figure not traced (GAPS)', v6),
('pagni444','Anonymous to Cristiano Pagni, Mediceo del Principato 444, c. 315 (undated)',
 '1,369 of 1,514 signs (90.4%) [sourced: S1]',
 'Four transcriptions, one blind by a separate session; 138 disputed signs settled [sourced: S1]', v6),
('klingenberg1675','Conrad Biermann to Paul von Klingenberg, 1675 (Klingenberg cipher)',
 '3,648 of 4,709 tokens (77.5%) over eleven letters [sourced: S1]. Later blind sibling decodes (#687, #695, #931): figures not traced (GAPS)',
 'Counted letters: one reader, not blind [sourced: P]', v6),
('starhemberg1721','Starhemberg to Giuseppe Riva, Vienna 1720-1721, three letters',
 '96 of 107 cipher words (89.7%): 21 Dec 1720 6 of 6, 31 May 1721 20 of 21, 14 Jun 1721 70 of 80 [sourced: S1]. First-pass units 372 of 426 (87.32%) [sourced: S4]',
 'None: one transcription, not blind [sourced: P]', v6),
('riva1722','The Riva table: nine cipher letters to Giuseppe Riva, 1721-1727',
 '2,175 of 2,540 groups over the nine letters [sourced: S1]. Per-letter figures not traced (GAPS)',
 'Not traced (GAPS)', v6),
('quemnovit1627',"'Quem novit' to Christian IV, 20 July [1627 or 1628]",
 '70 of 103 cipher units (67.96%), sign values agreed by at least two of three readers [sourced: S1]',
 'Two blind readers among the three; their own figures not traced (GAPS)', v6),
('petkum1665','Petkum 1665-66 and Paulmyer 1664, Danish chancery French syllabary',
 'Figure not traced to a stamped file (GAPS)',
 'Blind second reader used [sourced: P]; figure not traced (GAPS)', v6),
('bonde1676','Bonde and Lillieroot to Louis XIV, 6/16 Oct 1676; Bonde to Charles XI, 1677; Bonde to B. Oxenstierna, 1676 (a001)',
 'Memorial 546 of 764 word units; 1677 despatch 24 of 30; together 570 of 794 [sourced: S1]',
 'Memorial pages: 860 of 863 numerals the same; 1677 despatch: 168 of 169; a001: 82 of 82 [sourced: S5]', v6),
('gerlach1252','Johann Gerlach, Occulta scripta chymica, Wellcome MS.309',
 'pp.7-19: 1,268 of 1,394 words (91.0%) [sourced: S1, S3]. Blind sibling decodes, strict by letters: pp.124-137 92.9%; pp.141-149 99.2%, pp.148a-157 97.5%, pp.151a-160 98.95% [sourced: S3]. After the blind shape recheck, only section H (886/928) and P5 (501/523) stay at or over 95% [sourced: S2]',
 'Blind transcriptions by separate sessions for each batch [sourced: P]; blind k recheck of batch O: 801/832 (96.27%) [sourced: S2]', v6),
('pentz1636','Christian Pentz to Christian IV, Vienna 1636 and Glueckstadt c.1630',
 'Glueckstadt: 25/68 = 36.76% strict, first pass of record [sourced: S7]. Vienna figure not traced (GAPS)',
 'None: one reader, not blind [sourced: P]', v6),
('heespen1676','Heespen/Baudissin code, Danish commissioners at Bremen, 1675-76',
 'Figure not traced to a stamped file (GAPS)', 'None: one reader, not blind [sourced: P]', v6),
('magdeburg1647','Magdeburg envoys at Osnabrueck, 1646-47 (LASA A 1 Nr. 530)',
 'Five held-out slips, first pass: 135/354 = 0.3814 [sourced: S6]',
 'Not traced (GAPS)', v6),
('ormond1678','Duke of Ormond to the Earl of Arran, 24 Jan 1677/8 (twenty code figures)',
 'Strict 10 of 20 figures (0.50); contributor 15 of 20 [sourced: S1]', 'Not applicable (printed figures)', v6),
('gonzaga1549/mcbratney_27may1549','Charles V to Ferrante Gonzaga, 27 May 1549, c. 31r',
 'Decoded, not read: 68.7% letters, 64.1% units, below the line [sourced: S8]', 'Not traced (GAPS)', v6+' (10 Nov working files, unfiled part)'),
('corsi1513',"Giovanni Corsi to Lorenzo de' Medici, 1513-1514",
 'Decoded, not read [sourced: G]. Strict judge figures not traced to a stamped file (GAPS)',
 'Blind reader with a name-only label sheet [sourced: P]', v7+'; '+v8),
('renard1549/vienna',"Renard's dispatch of 12 July 1549: the Vienna original checked against another contributor's reading (a check, not our reading)",
 'No figure of ours (GAPS)', 'Not applicable', v9),
('milan1494/niccolini',"Niccolini's bare passages, 1494, decoded blind with the 1494 key",
 'Attempted, not read [sourced: G]', 'Blind decode [sourced: G]', v6+' (10 Nov working files, unfiled part)'),
('ercole1547',"Ercole II d'Este to Claudio Ariosti, Ferrara, 8 Jan 1547",
 'Strict judge by letters 388/435 (89.2%); held-out lines 7-8 81/92 (88.0%); words 77/98 as filed [sourced: S9]. Later corrected to 76/97 after review (GAPS: correction not traced)',
 'One reader, blind to any key [sourced: P]; separate strict judge [sourced: S9]', v11+'; '+v12),
('ostermann1737',"A. I. Ostermann to I. P. Kalushkin, 17 April 1737 (O.S.)",
 '148 of 152 words, second pass; strict judge 760/770 letters; held-out lines 147 of 148 letters [sourced: S10]',
 'Separate strict judge [sourced: S10]', v12),
('rosenkrantz1629','Palle Rosenkrantz to Frands Rantzau, London, 2 and 15 Feb 1629',
 'Read share 95/179 = 0.531; all letters 432/506; set-aside block 127/136 = 93.4% [sourced: S11]. The 93.4% is a re-check, not a blind held-out figure [sourced: Z v12]',
 'Separate strict judge [sourced: S11]', v12),
('baselanv9','Clavicula Salomonis in a secret alphabet, Basel UB AN V 9',
 'Decoded, not read [sourced: G]. Figures not traced to a stamped file (GAPS)', 'Not traced (GAPS)', v12),
('vocbatavia','VOC Batavia letters to the Heren XVII, 1623-1643',
 '1640 postscript 9 of 11 words (81.82%); 1643 letter 59 of 86 groups (68.60%); sure words 73 of 136 [sourced: S1]',
 'Not traced (GAPS)', 'concept DOI only (version not traced)'),
('fenian1885letter2','Fenian letter No. II, London, 24 June 1885',
 '10 of 18 cipher words [sourced: S1]; 67 of 71 number pairs give the reading (94.4%) [sourced: S12]',
 'Blind AI second reading made; figure not traced (GAPS)', 'concept DOI only (version not traced)'),
('zablocki1780','Bernard Zablocki (Berlin) to Stanislaw August, 1789-1793',
 'No pooled figure of record; per-piece shares not traced as a set (GAPS)',
 'Blind reread agrees 89.0% (1,058/1,189) [sourced: S13]', 'concept DOI only (version not traced)'),
('ogrodzki1774','Ogrodzki to Psarski at Spa, 1774 (AGAD Zbior Popielow 84)',
 'Page B (s584) fresh full pass 337/352 = 95.74% [sourced: S14]; held-out s587L 90/141 = 63.8% by a blind judge [sourced: S15]',
 'Four label-blind readers, 2 of 4 rule, on page B [sourced: S14]', 'concept DOI only (version not traced)'),
('oginski1772',"Oginski's cipher despatches from Vienna, 1772-1774",
 'Letter T3-1 held out: 78/107 = 72.9% strict [sourced: S16]; French block s70R 112/120 = 93.3%; 1 of 4 blocks passes [sourced: S1]',
 'Blind AI judge [sourced: S16]', 'concept DOI only (v14 holds PR #1294; v14 DOI not traced)'),
('jablonowski1791','Prince Jablonowski at Berlin to Stanislaw August, 1791-1792',
 'Blind pairs: No 5 72.5%, No 7 68.5%, No 8 68.4%, No 9 63.9% (under 65%), No 10 70.3%; pooled 69.8% [sourced: S18]',
 'Blind pairs [sourced: S18]', 'concept DOI only (version not traced)'),
]
tz={'zobel1629':1}
out=[]
out.append('# Cipher readings filed at Cyphersolver\n')
out.append('Last built 11 Dec 2026 (Brisbane). Plain list, one row per target. AI-assisted work; no person checked each record by hand.\n')
n_t=len(R)
U={}
for t,*_ in R:
    for r in pm[t]['prs']: U[r['pr']]=r['how']
n_links=sum(len(pm[t]['prs']) for t,*_ in R); n_pr=len(U)
import collections
how=collections.Counter(U.values())
p_all=json.load(open(D+'/sources/github/pr1.json'))['items']
n_all=len(p_all); n_other=len([i for i in p_all if i['number'] not in U])
a,b,c=how["merged on GitHub"],how["integrated by maintainer commit"],how["closed; content on main, landing date not found by commit search"]
out.append('## Bottom line\n')
out.append(f'- {n_t} targets carry pull requests (PRs) from this project at Cyphersolver (github.com/dbourdeau/cyphersolver) [derived: count of rows below, from sources/github/prmap.json].')
out.append(f'- {n_pr} distinct PRs are mapped to these targets ({n_links} target links; #558 serves two targets): {a} merged on GitHub, {b} taken in by a maintainer commit, {c} closed with the content on main but no landing date found [derived: sources/github/prmap.json]. Sum: {a} + {b} + {c} = {a+b+c}.')
out.append(f'- The GitHub search on 11 Dec 2026 lists {n_all} PRs by this account, all closed [sourced: sources/github/pr1.json]. The {n_other} not in the table are under "Other PRs". {n_pr} + {n_other} = {n_pr+n_other} [derived].')
out.append('- Most results are partial. A figure here is never called a find. "Read" follows the maintainer\'s 95% bar; anything under it is "read in part" or "decoded, not read" [sourced: S1].\n')
out.append('## How to read the table\n')
out.append('- Figure: the per-letter or per-passage share as stated in a stamped file. Where no stamped file holds the figure, the row says so and the item is in GAPS.md.')
out.append('- Blind reader: agreement between our transcription and a blind second reader, where we have it.')
out.append(f'- Zenodo: every target is in the versioned record "Decipherments 2026: evidence bundle", concept DOI {CON} (all versions) [sourced: Z]. The version named is the one whose description names the target [sourced: Z].')
out.append('- Dates: the day the first PR for the target landed upstream [sourced: G].\n')
out.append('| Target | First landed | PRs | Figure | Blind reader | Zenodo |')
out.append('|---|---|---|---|---|---|')
for t,title,fig,blind,zen in R:
    prs=pm[t]['prs']; dates=sorted(r['date'] for r in prs if r['date'])
    pl=', '.join(f"[#{r['pr']}](https://github.com/dbourdeau/cyphersolver/pull/{r['pr']})" for r in prs)
    out.append(f"| **{t}**: {title} | {dates[0] if dates else 'not found'} [sourced: G] | {pl} [sourced: G] | {fig} | {blind} | {zen} |")
out.append('')
out.append('## Issue only (no PR)\n')
out.append('- zobel1629: filed as issue [#456](https://github.com/dbourdeau/cyphersolver/issues/456); no PR [sourced: G]. In Zenodo '+v6+' [sourced: Z]. No figure traced (GAPS).\n')
out.append('## Other PRs (not mapped to a reading above)\n')
p=json.load(open(D+'/sources/github/pr1.json'))['items']; mapped={r['pr'] for v in pm.values() for r in v['prs']}
for i in sorted(p,key=lambda x:x['number']):
    if i['number'] in mapped: continue
    m=(i['pull_request'].get('merged_at') or '')[:10]
    st=f'merged {m}' if m else f"closed {i['closed_at'][:10]}, not merged on GitHub; whether the content landed was not checked"
    t=i['title'].replace('|','/')
    t=t if len(t)<140 else t[:137]+'...'
    out.append(f"- [#{i['number']}](https://github.com/dbourdeau/cyphersolver/pull/{i['number']}): {t} ({st}) [sourced: G]")
out.append('')
out.append('## Sources\n')
SRC=[
('G','GitHub search of PRs by this account, fetched 11 Dec 2026, and the PR-to-target map built from it: sources/github/pr1.json, prmap.json, prmap.py. Live: https://github.com/dbourdeau/cyphersolver/pulls?q=author%3Ammcbratney . Not stamped before this folder.'),
('Z','Zenodo record descriptions and API snapshot: sources/zenodo/. Concept record https://doi.org/10.5281/zenodo.24210369 . Not stamped before this folder.'),
('P','Cyphersolver target profiles at upstream commit a613365d (11 Dec 2026): sources/profiles/<target>.profile.json, https://github.com/dbourdeau/cyphersolver/tree/a613365d610c0a9078df5e25ac523ccfc8ab4257/targets . Used for descriptions only, never for a figure.'),
('S1','Cyphersolver README.md at commit a613365d, stamped copy /home/claude/gerlach_source185/check_v1_0/src_gerlach/repo/README.md (stamp stamps_prev_1, Sectigo 11 Dec 2026 04:15:31 GMT). Live: https://github.com/dbourdeau/cyphersolver/blob/a613365d610c0a9078df5e25ac523ccfc8ab4257/README.md'),
('S2','Same stamped snapshot: targets/gerlach1252/NOTES.md'),
('S3','/home/claude/fr_gerlach/pr3/targets/gerlach1252/NOTES.md (stamp fr_gerlach/pr3/stamps)'),
('S4','/home/claude/fr_starhemberg/pr/targets/starhemberg1721/NOTES.md (stamp fr_starhemberg/pr/stamps)'),
('S5','/home/claude/trackB/bonde_sisters_v1_0/pr_a001_v1_0/top_level/NOTES.md (stamp trackB/bonde_sisters_v1_0/pr_a001_v1_0/stamps)'),
('S6','/home/claude/fr_magdeburg/stamps/s4_pr_folder/pr/targets/magdeburg1647/profile.json (stamp s4_pr_folder/stamps)'),
('S7','/home/claude/fable25/bundles/stage_nojolanka/decipherments-2026-v12-25Nov/targets/pentz1636_retry/retry/PLAN_RETRY.md (stamp pentz1636_retry/stamps)'),
('S8','/home/claude/stamp_3dec_finds/item8/FINDS-REGISTER.csv, row CIP-030 (stamp item8/stamps)'),
('S9','/home/claude/fable25/bundles/stage_nojolanka/decipherments-2026-v12-25Nov/targets/ercole1547/PR_BODY.md (stamp ercole1547/stamps)'),
('S10','/home/claude/fr_ostermann/pr/targets/ostermann1737/NOTES.md (stamp fr_ostermann/pr/stamps)'),
('S11','/home/claude/fable25/bundles/stage_nojolanka/decipherments-2026-v12-25Nov/targets/rosenkrantz1629/pass4/PLAN.md (stamp pass4/stamps)'),
('S12','/home/claude/pr_fenian/repo/targets/fenian1885letter2/result/READING.md (stamp result/stamps)'),
('S13','/home/claude/zablocki1780/stamp_freeze_v6_2b/RUN_LOG.md (stamp stamp_freeze_v6_2b/stamps)'),
('S14','/home/claude/aimB/nearmiss_finish_11Dec/verdict/Near-miss Finishers Status and Prior-art Verdict v1.0 11Dec2026.md (stamp verdict/stamps)'),
('S15','/home/claude/aimB/nearmiss_finish_11Dec/cs/targets/ogrodzki1774/judge/r2_heldout/JUDGE_STRICT.md (stamp r2_heldout/stamps)'),
('S16','/home/claude/bb_oginski/pr2/targets/oginski1772/NOTES.md (stamp bb_oginski/pr2/stamps)'),
('S18','/home/claude/bb_jablonowski/pr_full/targets/jablonowski1791/NOTES.md (stamp bb_jablonowski/pr_full/stamps)'),
]
for k,v in SRC: out.append(f'- {k}: {v}')
out.append('\nEach S-file was checked: its current SHA-256 equals the line in its stamped MANIFEST.sha256 (tools/build_corpus.py), and the figure string is in it (tools/trace2.py, trace3.py, check_pages.py).')
open(D+'/CIPHERS.md','w').write('\n'.join(out)+'\n')
print('rows',n_t,'prs',n_pr,'links',n_links,dict(how),'all',n_all,'other',n_other)
