.PHONY: validate test manifest graph clean

validate:
	python scripts/validate.py

test:
	pytest

manifest:
	python scripts/build_manifest.py

graph:
	python scripts/export_graph.py --format csv --output build/graph

clean:
	rm -rf build manifest.json .pytest_cache __pycache__
