"""triad_network Module — build the atherosclerosis-ACE2-dysbiosis network from curated
data (gut-barrier + Hetionet enrichment) inside the BioLink v2 repo, rank targets,
and render a publication-grade Graphviz figure.

Usage:
    python triad_network/build_triad_network.py            # DOCX-safe JSON + GEXF + dot
    python triad_network/build_triad_network.py --figure   # also render PNG via sfdp/neato
"""
import os, json, sys, math
from pathlib import Path
from collections import defaultdict
import networkx as nx

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data_triad"
OUT  = ROOT / "results" / "triad_network"
OUT.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------------
#  1. Curated node/edge spec (from review mechanism + Hetionet)
# ------------------------------------------------------------------
SEEDS = ["ACE2", "MAS1", "FMO3", "TLR4", "FFAR3"]
DISEASE = "Atherosclerosis"

# clinical drug candidates (from Open Targets drug-evidence, Phase B)
DRUGS = {
    "TLR4": ["Resatorvid (TAK-242)", "Eritoran (E5564)"],
    "MAS1": ["AVE0991"],
    "ACE2": ["DIZE (diminazene)"],
}

BARRIER = ["TJP1/ZO-1", "OCLN", "CLDN1", "CLDN4", "JAM2", "JAM3", "MUC2", "MUC5B",
           "CDH1", "CTNNB1", "PRKCD", "PARD6A", "PARD6B"]
PATHO   = ["Escherichia", "Enterococcus", "Streptococcus", "Parabacteroides"]
COMMEN  = ["Akkermansia", "Faecalibacterium", "Roseburia", "Bifidobacterium", "Lactobacillus"]
PRODS   = ["LPS", "Flagellin", "TMA(gut)", "TMAO", "SCFA"]
CORE    = ["CRP", "TNF", "IL18", "CCL2", "AGT", "APOA1", "PON1"]

# curated edges (kind = evidence class)
EDGES = [
    # microbial taxa -> products
    ("Escherichia","LPS","curated-microbial"), ("Streptococcus","LPS","curated-microbial"),
    ("Enterococcus","Flagellin","curated-microbial"), ("Parabacteroides","TMA(gut)","curated-microbial"),
    ("Escherichia","TMA(gut)","curated-microbial"),
    # commensals -> SCFA
    *[(c,"SCFA","curated-microbial") for c in COMMEN],
    # products -> triad seeds
    ("LPS","TLR4","product-receptor"), ("Flagellin","TLR4","product-receptor"),
    ("TMA(gut)","FMO3","product-receptor"), ("TMA(gut)","TMAO","metabolic"),
    ("SCFA","FFAR3","product-receptor"),
    # barrier breach -> products
    ("TJP1/ZO-1","LPS","barrier-breach"), ("OCLN","LPS","barrier-breach"),
    ("CLDN1","LPS","barrier-breach"), ("MUC2","LPS","barrier-breach"),
    # barrier scaffolding (Hetionet-verified adjacency)
    ("TJP1/ZO-1","OCLN","barrier"), ("CLDN1","CLDN4","barrier"), ("JAM2","JAM3","barrier"),
    ("MUC2","MUC5B","barrier"), ("CDH1","CTNNB1","barrier"), ("PRKCD","PARD6A","barrier"),
    ("TJP1/ZO-1","CDH1","barrier"),
    # Hetionet-verified bridges barrier -> triad seeds
    ("TJP1/ZO-1","TLR4","hetnet-bridge"), ("OCLN","TLR4","hetnet-bridge"),
    ("CLDN1","ACE2","hetnet-bridge"), ("CLDN1","MAS1","hetnet-bridge"),
    ("CLDN1","FMO3","hetnet-bridge"), ("MUC2","TLR4","hetnet-bridge"),
    ("JAM3","TLR4","hetnet-bridge"), ("CTNNB1","ACE2","hetnet-bridge"),
    ("CTNNB1","TLR4","hetnet-bridge"), ("CDH1","TLR4","hetnet-bridge"),
    # seeds -> core inflammatory genes -> disease
    *[(s,"CRP","inflammation") for s in SEEDS],
    *[(c,"Atherosclerosis","disease") for c in CORE],
    *[(s,"Atherosclerosis","seed-disease") for s in SEEDS],
    # clinical drug candidates -> their triad target (Open Targets evidence)
    *[(d, t, "drug-target") for t, ds in DRUGS.items() for d in ds],
]

# ------------------------------------------------------------------
#  2. Build NetworkX graph
# ------------------------------------------------------------------
def build_graph():
    G = nx.Graph()
    drugnames = [d for ds in DRUGS.values() for d in ds]
    for n in SEEDS + BARRIER + PATHO + COMMEN + PRODS + CORE + drugnames + [DISEASE]:
        kind = ("seed" if n in SEEDS else "barrier" if n in BARRIER else
                "pathogen" if n in PATHO else "commensal" if n in COMMEN else
                "product" if n in PRODS else "inflammation" if n in CORE else
                "drug" if n in drugnames else "disease")
        G.add_node(n, kind=kind)
    for a, b, k in EDGES:
        G.add_edge(a, b, kind=k)
    return G

# ------------------------------------------------------------------
#  3. Rank targets (degree centrality + reach from disease)
# ------------------------------------------------------------------
def rank_targets(G):
    cent = nx.degree_centrality(G)
    out = sorted(G.nodes(), key=lambda n: -cent.get(n, 0))
    return [(n, G.nodes[n]["kind"], round(cent.get(n, 0), 4)) for n in out if n != DISEASE]

def main():
    G = build_graph()
    print(f"[triad_network] built graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
    ranks = rank_targets(G)
    print("\nTop targets by degree centrality:")
    for n, kind, c in ranks[:18]:
        seed = "  \u2605 seed" if kind == "seed" else ""
        print(f"   {c:.4f}  {n:<12s} ({kind}){seed}")

    # ----- exports -----
    nx.write_gexf(G, OUT / "triad_network.gexf")
    # node table
    rows = [f"node,kind,degree_centrality"]
    for n, kind, c in ranks:
        rows.append(f"{n},{kind},{c}")
    (OUT / "triad_nodes.csv").write_text("\n".join(rows))
    # edge table
    erows = ["source,target,kind"]
    for u, v, d in G.edges(data=True):
        erows.append(f"{u},{v},{d.get('kind','')}")
    (OUT / "triad_edges.csv").write_text("\n".join(erows))
    print(f"\nExported to {OUT}/ : triad_network.gexf, triad_nodes.csv, triad_edges.csv")

    # ----- Graphviz DOT (for publication render) -----
    dotlines = ["graph triad {"]
    colmap = {"disease":"#c2185b", "seed":"#f2a03d", "barrier":"#e67e22",
              "pathogen":"#8e44ad", "commensal":"#1e8449", "product":"#1abc9c",
              "inflammation":"#e74c3c", "drug":"#5dade2"}
    for n, kind, c in ranks:
        color = colmap.get(kind, "#95a5a6")
        fs = max(11, 10 + 16 * c)
        if kind == "seed":
            dotlines.append(f'  "{n}" [style=filled,fillcolor="{color}",fontcolor=white,shape=circle,fontsize={fs:.0f},penwidth=2];')
        elif kind == "disease":
            dotlines.append(f'  "{n}" [style=filled,fillcolor="{color}",fontcolor=white,shape=doublecircle,fontsize=17,penwidth=2.5];')
        elif kind in ("pathogen","commensal","drug"):
            dotlines.append(f'  "{n}" [style=filled,fillcolor="{color}",fontcolor=white,shape=box,fontsize=10,penwidth=1.2];')
        else:
            dotlines.append(f'  "{n}" [style=filled,fillcolor="{color}",fontcolor=white,shape=ellipse,fontsize={fs:.0f}];')
    # edges colored by kind
    for u, v, d in G.edges(data=True):
        k = d.get("kind", "")
        ec = {"curated-microbial":"#8e44ad","product-receptor":"#1abc9c","barrier-breach":"#c0392b",
              "barrier":"#ca6f1e","hetnet-bridge":"#e67e22","inflammation":"#e74c3c",
              "disease":"#c2185b","seed-disease":"#f2a03d","metabolic":"#2980b9",
              "drug-target":"#2471a3"}.get(k, "#bdc3c7")
        style = "dashed" if k == "hetnet-bridge" else "dotted" if k == "barrier-breach" else "solid"
        dotlines.append(f'  "{u}" -- "{v}" [color="{ec}",style="{style}",penwidth=1.1];')
    dotlines.append("}")
    (OUT / "triad_network.dot").write_text("\n".join(dotlines))
    print("Wrote Graphviz DOT ->", OUT / "triad_network.dot")

    if "--figure" in sys.argv:
        import subprocess
        for eng in ("neato", "sfdp", "dot"):
            png = OUT / f"triad_network_{eng}.png"
            r = subprocess.run([eng, "-Tpng", "-Gdpi=300", "-Goverlap=false",
                                "-Gsplines=true", str(OUT / "triad_network.dot"), "-o", str(png)],
                               capture_output=True, text=True)
            if r.returncode == 0 and png.exists():
                print(f"Rendered {png} ({png.stat().st_size//1024} KB)")
                break
            else:
                print(f"  {eng} failed: {r.stderr[-200:]}")

if __name__ == "__main__":
    main()
