import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_structural_validation_passes():
    result = subprocess.run([sys.executable, str(ROOT / "scripts/validate.py")], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def test_identifiers_are_unique():
    paths = [
        (ROOT / "data/artifacts/artifacts.jsonl", "artifact_id"),
        (ROOT / "data/events/events.jsonl", "event_id"),
        (ROOT / "data/sources/sources.jsonl", "source_id"),
        (ROOT / "data/relationships/graph_edges.jsonl", "edge_id"),
    ]
    identifiers = []
    for path, field in paths:
        identifiers.extend(row[field] for row in read_jsonl(path))
    assert len(identifiers) == len(set(identifiers))


def test_sample_chain_is_published():
    artifact = read_jsonl(ROOT / "data/artifacts/artifacts.jsonl")[0]
    events = read_jsonl(ROOT / "data/events/events.jsonl")
    assert artifact["status"] == "published"
    assert events[-1]["event_type"] == "publication"
