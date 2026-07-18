# Concepts and scope

## Provenance event

A provenance event is a time-stamped assertion that an actor performed an operation affecting an artifact or its production context. Events are append-only observations. A correction should normally be represented by a new event rather than deletion of the original record.

## Artifact

An artifact is the object whose history is described. The corpus does not require the artifact's content. A cryptographic hash or external URI can bind metadata to content stored elsewhere.

## Source

A source is an information resource used during retrieval, citation, generation, editing or verification. Source records describe identity and access context, not a universal quality judgment.

## Actor

An actor may be a human, model, tool, system, or organization. Actor identifiers should be pseudonymous when disclosure is unnecessary.

## Observation versus assessment

Timestamps, software versions, source identifiers, and event relationships are observations when captured directly. Confidence values, authority observations, and support labels are assessments. Producers must document assessment methods.

## Non-goals

The corpus does not attempt to prove that an artifact is true, determine whether every model output is safe, redistribute generated content, or create a universal trust score.
