.PHONY: manifest setup-hooks note

manifest:
	python3 scripts/build_manifest.py

setup-hooks:
	printf '#!/bin/sh\npython3 scripts/build_manifest.py\ngit add AI_MANIFEST.md\n' > .git/hooks/pre-commit
	chmod +x .git/hooks/pre-commit
	@echo "Pre-commit hook installed."

note:
	python3 scripts/new_note.py $(TITLE)
