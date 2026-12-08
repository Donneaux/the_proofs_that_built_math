.PHONY: manifest setup-hooks note blueprint

manifest:
	python3 scripts/build_manifest.py

setup-hooks:
	printf '#!/bin/sh\npython3 scripts/build_manifest.py\ngit add AI_MANIFEST.md "*/MANIFEST.md" 2>/dev/null || true\n' > .git/hooks/pre-commit
	chmod +x .git/hooks/pre-commit
	@echo "Pre-commit hook updated."

note:
	python3 scripts/new_note.py notes $(TITLE)

blueprint:
	python3 scripts/new_note.py blueprints $(TITLE)

hooks:
	ln -sf ../../scripts/build_manifest.py .git/hooks/pre-commit
	ln -sf ../../scripts/prepare_commit_msg.py .git/hooks/prepare-commit-msg

