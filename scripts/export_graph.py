#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(description="Export corpus graph tables")
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("--output", type=Path, default=ROOT / "build/graph")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    artifacts = read_jsonl(ROOT / "data/artifacts/artifacts.jsonl")
    sources = read_jsonl(ROOT / "data/sources/sources.jsonl")
    events = read_jsonl(ROOT / "data/events/events.jsonl")
    edges = read_jsonl(ROOT / "data/relationships/graph_edges.jsonl")

    nodes = []
    for kind, rows, key in [
        ("artifact", artifacts, "artifact_id"),
        ("source", sources, "source_id"),
        ("event", events, "event_id"),
    ]:
        for row in rows:
            nodes.append({"id": row[key], "type": kind, "label": row.get("title") or row.get("event_type") or row[key], "properties": json.dumps(row, separators=(",", ":"))})

    if args.format == "json":
        (args.output / "nodes.json").write_text(json.dumps(nodes, indent=2) + "\n", encoding="utf-8")
        (args.output / "edges.json").write_text(json.dumps(edges, indent=2) + "\n", encoding="utf-8")
    else:
        with (args.output / "nodes.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["id", "type", "label", "properties"])
            writer.writeheader(); writer.writerows(nodes)
        with (args.output / "edges.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["edge_id", "subject_id", "predicate", "object_id", "created_at", "dataset_layer", "attributes"], extrasaction="ignore")
            writer.writeheader()
            for edge in edges:
                item = dict(edge); item["attributes"] = json.dumps(item.get("attributes", {}), separators=(",", ":")); writer.writerow(item)
    print(f"Exported {len(nodes)} nodes and {len(edges)} edges to {args.output}")


if __name__ == "__main__":
    main()
