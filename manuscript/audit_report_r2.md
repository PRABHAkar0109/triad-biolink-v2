# Audit Report — TriadComputational_v3 (revision 2)

**Date:** 2026-11-29
**Purpose:** Fold the Hetionet cross-validation + explicit gut-barrier/dysbiosis arm
into the manuscript.

## Changes v2 -> v3
- **Methods 2.8**: Hetionet v1.0 heterogeneous-network cross-validation (47,031 nodes /
  2.25M edges), disease anchor DOID:1936, target expansion, gut-barrier construction,
  curated microbial layer, affinity-plan method.
- **Results 3.7**: 571-gene expanded target space; top centrality targets
  (CRP, TNF, IFNG, IL18, CCL2/5, AGT, APOA1/C3, PON1, CAV1, SERPINC1...); 60 ranked
  repurposable compounds (crizotinib, sirolimus, mebendazole, dabrafenib/trametinib...);
  49-pair target-affinity plan (FMO3/ACE2/TLR4 binders); gut-barrier arm bridging via
  Hetionet paths (TJP1-EGFR-TLR4, CLDN1-HDAC6-ACE2); new Figure 4.
- **Discussion 4.5**: dual-method concordance (Open Targets + Hetionet converge on
  TLR4 + ACE2/MAS1; background validation via statins/ezetimibe/niacin).
- Abstract + Conclusion updated with Hetionet numbers.
- References 26 -> 28 (added hetionet2017 eLife, gutfrontier2016 Gut).

## Mechanical verification (docx-engine)
```
PASS no literal {} placeholders
PASS citations continuous 1..N by first appearance N=28
PASS reference list 1..N complete listed=28
PASS no orphans
PASS abstract citation-free cites=0
info words=4273 tables=3 figures=4
```

## PDF (LaTeX) verification
Pages: 17 | Link annotations: 46 | Unresolved: 0

## Reference integrity
28 references, all Crossref/DOI verified (incl. Himmelstein eLife 10.7554/eLife.26726,
FMO3 Cell Rep, TMAO Nat Med).

## Figures
- Fig 1 network (radial layered), Fig 2 drug structures, Fig 3 pathway, Fig 4 full
  drug-inclusive network (Graphviz force-directed; reused, not regenerated).

## Open reviewer items (author-only)
- User should eyeball Fig 4 (drug nodes now visible in blue boxes).
- Structural coverage statement: Hetionet has no bacterial taxa -> microbial layer curated.
