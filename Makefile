.PHONY: manifest setup-hooks

manifest:
python3 scripts/build_manifest.py

setup-hooks:
printf '#!/bin/sh\npython3 scripts/build_manifest.py\ngit add AI_MANIFEST.md\n' > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
@echo "Pre-commit hook installed. AI_MANIFEST.md will auto-update on every commit."
