# Phase D — Explicit dysbiosis / gut-barrier arm (cross-validated with Hetionet)

**Coverage gap fixed:** the earlier Open Targets-only pipeline (phases A-C) and the
BioLink app did not explicitly include gut dysbiosis topology. This phase adds the
gut arm across both pipelines.

## Contents
- `fig_triad_full_gut_arm.png` — publication figure: Gut lumen (dysbiosis) →
  Gut barrier (host zonulin/TJP1, occludin, claudin, JAM, mucin) → Triad core,
  with microbial-product edges (LPS→TLR4, TMA→FMO3, SCFA→FFAR3), barrier-breach
  edges, and Hetionet-verified bridges (TJP1–EGFR–TLR4 etc.)
- `expanded_targets_top50.csv` — Hetionet-expanded target list (571 genes; top 50)
- `repurposable_candidates_top60.csv` — ranked candidates from Hetionet
- `target_affinity_plan.csv` — docking-ready drug–target pairs (CbG/CdG/CuG)

## Host gut-barrier genes (all in Hetionet): TJP1 (zonulin), OCLN, CLDN1/4,
## JAM2/3, MUC2, MUC5B, CDH1, CTNNB1, PRKCD, PARD6A/B
## Curated microbial layer (not in Hetionet — human-centric): pathobionts
## (Escherichia, Enterococcus, Streptococcus, Parabacteroides) → LPS/flagellin/TMA;
## commensal SCFA producers (Akkermansia, Faecalibacterium, Roseburia,
## Bifidobacterium, Lactobacillus) → butyrate → FFAR3/FFAR2.
