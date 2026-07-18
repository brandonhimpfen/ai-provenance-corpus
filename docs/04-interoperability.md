# Interoperability notes

The corpus uses a deliberately compact internal model. Future mappings may translate records into broader standards.

## W3C PROV

Artifacts can map to entities, actors to agents, and events to activities. Relationships such as `used`, `was_generated_by`, and `was_derived_from` intentionally resemble common provenance predicates.

## C2PA

Content bindings, actors, software, and event assertions can support a future mapping to signed content provenance claims. This repository does not create or validate C2PA manifests.

## OpenTelemetry

Workflow events can be transformed into trace spans. `parent_event_ids`, timestamps, duration, software, and attributes provide a basis for trace reconstruction.

## Property graphs

`graph_edges.jsonl` can be exported to node and edge CSV files for graph databases. The included exporter creates generic tables without requiring a specific graph engine.
