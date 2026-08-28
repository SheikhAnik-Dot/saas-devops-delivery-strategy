.PHONY: test run release-check

test:
	pytest -q

run:
	python -m app.server

release-check:
	python scripts/verify_release.py
