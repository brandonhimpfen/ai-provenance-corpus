# Contributing

Contributions should improve the schema, documentation, tooling, or corpus without introducing private, copyrighted, or unverifiable content.

## Record requirements

A contributed record must:

1. validate against the applicable schema;
2. use stable, unique identifiers;
3. declare its dataset layer and collection method;
4. avoid raw prompts or artifact content unless redistribution rights are explicit;
5. identify synthetic records as synthetic;
6. include timestamps in RFC 3339 UTC format;
7. document any confidence or trust calculation; and
8. preserve append-only history rather than rewriting prior events.

## Validation

Run:

```bash
python scripts/validate.py
```

For full JSON Schema validation:

```bash
python -m pip install -e '.[validation]'
python scripts/validate.py --json-schema
```

## Adding an event type

New event types should be proposed through an issue or design note before being added. The proposal should explain the event's semantics, required fields, relationship to existing types, and expected research use.
