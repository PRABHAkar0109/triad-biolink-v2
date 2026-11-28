# Audit Report — TriadComputational_v1 (build round 0)

**Date:** 2026-11-29
**Deliverables:** `manuscripts/TriadComputational_v1.docx`, `.tex`, `.pdf`

## Mechanical verification (docx-engine/verify_manuscript.py)
```
PASS no literal {} placeholders
PASS citations continuous 1..N by first appearance N=11
PASS reference list 1..N complete listed=11
PASS no orphans
PASS abstract citation-free cites=0
info words=1920 tables=1 figures=3
```

## PDF link verification (pypdf)
- Pages: 9
- Link annotations: 17 (all citations clickable)
- Unresolved link annotations: 0
- All links target `cite.<key>` destinations that resolve in the bibliography.

## Reference integrity (reference-integrity/verify_refs.py)
All 11 references verified OK against Crossref + DOI resolution:
1. libby2002 — 10.1038/nature01323
2. falk2006 — 10.1016/j.jacc.2005.09.068
3. triad2026 — 10.1016/j.lfs.2025.124168
4. santos2011 — 10.1113/expphysiol.2011.060335
5. tang2013 — 10.1056/nejmoa1109400
6. koeth2013 — 10.1038/nm.3145
7. opentargets2020 — 10.1093/nar/gkaa1027
8. networkx2008 — 10.25080/tcwv9851
9. mygene2014 — 10.1101/009332
10. europepmc2015 — 10.1093/nar/gku1061
11. s2_2018 — 10.5195/jmla.2018.280

## Figures (300 dpi, preview — user approval required before final wire-in)
- fig1_network.png 2112×1618 @300dpi (Cytoscape-style disease-gene-drug network)
- fig2_drugs.png 1280×1280 @300dpi (RDKit structures: resatorvid, eritoran, AVE0991, diminazene)
- fig3_pathway.png 3870×2130 @300dpi (triad feedback loop schematic)
- All built from live Phase A/B/C data; structures from PubChem canonical SMILES.

## Front matter
- Dark Nference logo verified (54,395 dark pixels on white) — correct variant placed.
- Author block follows front_matter_template.md (degree string contains AIIMS; affiliation Nference; unicode superscript ¹).

## Notes / open reviewer items (author-only)
- Figure 3 (pathway) needs author eyeball (session model cannot view images).
- Talferastide intentionally omitted from structures (undisclosed); AVE0991 shown as MAS1 representative.
- Composite-score weights are transparent but investigator-chosen (disclosed in Methods 2.4).

## Humanization pass (prose-humanizer)
- Removed staged run-ups ("Strikingly", "The gap is therefore not data but translation").
- Rephrased "This is consistent with the review's thesis" → "This pattern is itself the finding the review predicted" (avoids formulaic consistency closer while keeping the claim + citation).
- Rebuild verified: DOCX 5/5 PASS, 1912 words; PDF 8 pages, 17 links, 0 unresolved.
