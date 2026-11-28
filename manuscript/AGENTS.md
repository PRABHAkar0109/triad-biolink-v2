# AGENTS.md — Atherosclerosis·ACE2·Dysbiosis computational triad manuscript

## Goal
Research paper (computational network pharmacology) extending the AIIMS review
"Novel Triad of Atherosclerosis, ACE2, and Dysbiosis" (Life Sci 2026, DOI 10.1016/j.lfs.2025.124168)
into a reproducible in-silico drug-repurposing analysis (Open Targets + MyGene + Semantic Scholar),
with ranked repurposable targets and control-science figures. Deliverable: .docx + .tex via build scripts.

## Key files
- manuscripts/TriadComputational_vN.docx / vN.tex (current deliverable)
- build/build_vN.py (generator; reference DB at top)
- audit/audit_report_rN.md (one per reviewer round)
- figures/ (300-dpi network plot, drug-structure panels, pathway schematic)

## Hard rules
1. Continuous [1]..[N] citations by first appearance, zero in abstract; renumber only by rebuild.
2. Every quantitative claim verified against a real DOI (paper-writing-studio/reference-integrity).
3. Research paper: IMRaD. Narrative-not-novelty; no "first-ever" claims.
4. Search strategy documented in Methods (databases, dates, concept blocks, example strings).
5. New version = new build_vN + new docx + new audit report; never overwrite history.
6. Figures collision-proof at 300 dpi; user-approved previews only then wired in.
7. Reference DB (build/build_vN.py DB dict) is the single source of truth.
