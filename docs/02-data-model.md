# Data model

## Artifact lifecycle

An artifact begins with an identifying record. Events then describe actions such as retrieval, generation, citation, editing, verification, human review and publication. `input_version` and `output_version` capture version transitions where applicable.

## Event ordering

`timestamp` provides chronological order. `parent_event_ids` captures causal or workflow dependencies. Graph edges may additionally express `preceded` relationships when an explicit sequence is useful.

## Confidence

Confidence is represented as a set of optional dimensions. Each value must be between zero and one and should include a method description. Scores are local to the producing protocol unless independently calibrated.

## Content binding

A content binding contains a hash algorithm and digest. It permits integrity checks without storing the content. Hashes can still reveal whether two parties possess the same artifact, so they should not be used where even equality disclosure is sensitive.

## Extensibility

Unstructured extension data belongs in `metadata`. Widely used fields should be promoted into a versioned schema through the contribution process.
