#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "artifacts": (ROOT / "data/artifacts/artifacts.jsonl", ROOT / "schemas/artifact.schema.json", "artifact_id"),
    "events": (ROOT / "data/events/events.jsonl", ROOT / "schemas/event.schema.json", "event_id"),
    "sources": (ROOT / "data/sources/sources.jsonl", ROOT / "schemas/source.schema.json", "source_id"),
    "edges": (ROOT / "data/relationships/graph_edges.jsonl", ROOT / "schemas/edge.schema.json", "edge_id"),
}


def load_jsonl(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{number}: invalid JSON: {exc}") from exc
            if not isinstance(value, dict):
                raise ValueError(f"{path}:{number}: each JSONL row must be an object")
            rows.append(value)
    return rows


def parse_timestamp(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def structural_checks(data: dict[str, list[dict]]) -> list[str]:
    errors: list[str] = []
    all_ids: set[str] = set()
    by_kind: dict[str, set[str]] = {}

    for kind, rows in data.items():
        key = FILES[kind][2]
        ids = [row.get(key) for row in rows]
        missing = [i + 1 for i, value in enumerate(ids) if not value]
        if missing:
            errors.append(f"{kind}: missing {key} on rows {missing}")
        duplicates = sorted({value for value in ids if value and ids.count(value) > 1})
        if duplicates:
            errors.append(f"{kind}: duplicate identifiers: {duplicates}")
        by_kind[kind] = {value for value in ids if value}
        overlap = all_ids.intersection(by_kind[kind])
        if overlap:
            errors.append(f"{kind}: identifiers reused across entity types: {sorted(overlap)}")
        all_ids.update(by_kind[kind])

    artifact_ids = by_kind["artifacts"]
    source_ids = by_kind["sources"]
    event_ids = by_kind["events"]

    events_by_artifact: dict[str, list[dict]] = {}
    for event in data["events"]:
        artifact_id = event.get("artifact_id")
        if artifact_id not in artifact_ids:
            errors.append(f"{event.get('event_id')}: unknown artifact_id {artifact_id}")
        events_by_artifact.setdefault(artifact_id, []).append(event)
        for source_id in event.get("source_ids", []):
            if source_id not in source_ids:
                errors.append(f"{event.get('event_id')}: unknown source_id {source_id}")
        for parent in event.get("parent_event_ids", []):
            if parent not in event_ids:
                errors.append(f"{event.get('event_id')}: unknown parent event {parent}")
        try:
            parse_timestamp(event["timestamp"])
        except Exception as exc:
            errors.append(f"{event.get('event_id')}: invalid timestamp: {exc}")

    for artifact_id, events in events_by_artifact.items():
        events.sort(key=lambda row: parse_timestamp(row["timestamp"]))
        observed_versions = [event.get("output_version") for event in events if event.get("output_version")]
        artifact = next(row for row in data["artifacts"] if row["artifact_id"] == artifact_id)
        if observed_versions and max(observed_versions) != artifact["current_version"]:
            errors.append(f"{artifact_id}: current_version does not match maximum event output_version")

    valid_graph_ids = artifact_ids | source_ids | event_ids
    for edge in data["edges"]:
        if edge.get("subject_id") not in valid_graph_ids:
            errors.append(f"{edge.get('edge_id')}: unknown subject_id {edge.get('subject_id')}")
        if edge.get("object_id") not in valid_graph_ids:
            errors.append(f"{edge.get('edge_id')}: unknown object_id {edge.get('object_id')}")

    return errors


def schema_checks(data: dict[str, list[dict]]) -> list[str]:
    try:
        from jsonschema import Draft202012Validator, FormatChecker
    except ImportError:
        return ["jsonschema is not installed; run: python -m pip install -e '.[validation]'"]

    errors: list[str] = []
    for kind, rows in data.items():
        schema_path = FILES[kind][1]
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for index, row in enumerate(rows, 1):
            for error in sorted(validator.iter_errors(row), key=lambda item: list(item.path)):
                location = ".".join(str(part) for part in error.path) or "<root>"
                errors.append(f"{kind} row {index} at {location}: {error.message}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate AI Provenance Corpus records")
    parser.add_argument("--json-schema", action="store_true", help="Run full JSON Schema validation")
    args = parser.parse_args()

    try:
        data = {kind: load_jsonl(path) for kind, (path, _, _) in FILES.items()}
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    errors = structural_checks(data)
    if args.json_schema:
        errors.extend(schema_checks(data))

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    counts = ", ".join(f"{kind}={len(rows)}" for kind, rows in data.items())
    print(f"Validation passed: {counts}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
