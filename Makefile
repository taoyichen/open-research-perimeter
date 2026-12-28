.PHONY: compile verify sync-feeds test

PYTHON ?= python3

sync-feeds:
	$(PYTHON) scripts/sync_upstream_crawler_feeds.py --overlay contracts/banned-entities-overlay.xml

compile:
	open-contract-verifier check-legal \
		--core-smt2 contracts/core-contract.smt2 \
		--overlay contracts/banned-entities-overlay.xml \
		--output-dir .
	cp LEGAL_CONTRACT.md LICENSE
	$(PYTHON) scripts/render_corporate_closure_diagrams.py

test:
	$(PYTHON) -m pytest -v

verify: test
	open-contract-verifier check-legal \
		--core-smt2 contracts/core-contract.smt2 \
		--overlay contracts/banned-entities-overlay.xml \
		--output-dir . \
		--check
	$(PYTHON) scripts/render_corporate_closure_diagrams.py --check
	open-contract-verifier check-publish-readiness --repo-root .
	$(PYTHON) guards/verify_clean_repository_perimeter.py .
