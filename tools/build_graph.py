#!/usr/bin/env python3
"""Build graphify artifacts from a single semantic chunk.

Usage: python3 tools/build_graph.py
Reads graphify-out/.graphify_chunk_01.json, writes graph.json,
GRAPH_REPORT.md, graph.html and prints community composition.
"""
import json
from pathlib import Path

from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.analyze import god_nodes, surprising_connections, suggest_questions
from graphify.report import generate
from graphify.export import to_json

OUT = Path("graphify-out")
chunk = json.loads((OUT / ".graphify_chunk_01.json").read_text(encoding="utf-8"))
detection = json.loads((OUT / ".graphify_detect.json").read_text(encoding="utf-8"))
INPUT_PATH = (OUT / ".graphify_root").read_text(encoding="utf-8-sig").strip()

nodes = chunk.get("nodes", [])
edges = chunk.get("edges", [])
hyperedges = chunk.get("hyperedges", [])

ids = {n["id"] for n in nodes}
missing = [(e["source"], e["target"]) for e in edges if e["source"] not in ids or e["target"] not in ids]
if missing:
    raise SystemExit(f"edges with missing endpoints: {len(missing)}; first: {missing[:3]}")

extraction = {
    "nodes": nodes,
    "edges": edges,
    "hyperedges": hyperedges,
    "input_tokens": chunk.get("input_tokens", 0),
    "output_tokens": chunk.get("output_tokens", 0),
}
(OUT / ".graphify_extract.json").write_text(json.dumps(extraction, ensure_ascii=False, indent=2), encoding="utf-8")

G = build_from_json(extraction, root=INPUT_PATH, directed=False)
if G.number_of_nodes() == 0:
    raise SystemExit("graph is empty")

communities = cluster(G)
cohesion = score_all(G, communities)
tokens = {"input": extraction["input_tokens"], "output": extraction["output_tokens"]}
gods = god_nodes(G)
surprises = surprising_connections(G, communities)
labels = {cid: f"Community {cid}" for cid in communities}
questions = suggest_questions(G, communities, labels)

wrote = to_json(G, communities, str(OUT / "graph.json"))
if not wrote:
    raise SystemExit("refused to shrink graph.json")

report = generate(G, communities, cohesion, labels, gods, surprises, detection, tokens, INPUT_PATH, suggested_questions=questions)
(OUT / "GRAPH_REPORT.md").write_text(report, encoding="utf-8")

analysis = {
    "communities": {str(k): v for k, v in communities.items()},
    "cohesion": {str(k): v for k, v in cohesion.items()},
    "gods": gods,
    "surprises": surprises,
    "questions": questions,
}
(OUT / ".graphify_analysis.json").write_text(json.dumps(analysis, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges, {len(communities)} communities")
for cid, members in sorted(communities.items(), key=lambda kv: -len(kv[1]))[:12]:
    names = [G.nodes[n].get("label", n) for n in members][:8]
    print(f"  C{cid} ({len(members)}): " + "; ".join(names))
print("god nodes:")
for item in gods[:10]:
    print(f"  {item['label']} — {item['degree']}")
