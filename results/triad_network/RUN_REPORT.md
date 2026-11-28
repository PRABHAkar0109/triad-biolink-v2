# BioLink v2 & triad_network pipeline — live run (2026-11-29)

## A. Authentic BioLink v2 MLP (`core/model.py` + cached embeddings, device mps)
Ranked drug candidates by raw logit for triad-relevant disease inputs:

### "atherosclerosis" -> mapped to cache 'Atherosclerosis'
Top: Probucol, Atorvastatin, Pravastatin, Simvastatin, Fluvastatin,
Valsartan, Losartan (ARB/RAS), Fibrates, Pioglitazone, Resveratrol

### "coronary artery disease"
Top: Nitroglycerin, Aspirin, Clopidogrel, Nifedipine, Heparin, Pravastatin,
Cilostazol, Valsartan, Losartan, Metoprolol, Atenolol

### "dysbiosis"
Top: Resveratrol, Cannabidiol, Rifaximin, Capsaicin, Metronidazole,
Carvacrol, Curcumin, Polyphenols, Eugenol, Niacin, Naringenin, Lubiprostone
=> the text-embedding model already captures the gut/microbiome arm.

Note: pipeline keyed on disease vocabulary (7164 drugs x 2526 diseases in cache).
The LLM intent-mapper (`map_disease`) needs ANTHROPIC_API_KEY; here we ran the
model directly by name index (keyless).

## B. triad_network module (network builder, ran inside this repo)
- Built graph: 40 nodes / 53 edges (seeds + gut barrier + pathobionts +
  commensals + products + inflammatory core)
- Top targets by degree centrality:
  TLR4(0.256) > LPS(0.18) > SCFA(0.15) = CRP(0.15) > CLDN1(0.13) >
  ACE2 = FMO3 = TJP1/ZO-1(0.10) ...
- Exports: triad_network.gexf, triad_nodes.csv, triad_edges.csv, triad_network.dot
- Render: triad_network.png (neato, 300 dpi, Graphviz)

## Reproduce
```
# venv (python 3.11 for torch+gensim wheels)
python3.11 -m venv .venv311 && ./.venv311/bin/pip install -r requirements.txt
./.venv311/bin/python /tmp/run_biolink_direct.py      # MLP rankings
# network builder (pure python/graphviz):
python triad_network/build_triad_network.py --figure
```
