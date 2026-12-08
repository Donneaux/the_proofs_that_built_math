.PHONY: manifest setup-hooks hooks note blueprint

manifest:
	python3 scripts/build_manifest.py

setup-hooks:
	@rm -f .git/hooks/pre-commit
	@printf '#!/bin/sh\nset -e\npython3 scripts/build_manifest.py\ngit add AI_MANIFEST.md "*/MANIFEST.md" 2>/dev/null || true\n' > .git/hooks/pre-commit
	@chmod +x .git/hooks/pre-commit scripts/build_manifest.py scripts/prepare_commit_msg.py
	@ln -sf ../../scripts/prepare_commit_msg.py .git/hooks/prepare-commit-msg
	@echo "✅ Git hooks installed (pre-commit & prepare-commit-msg)."

note: setup-hooks
	python3 scripts/new_note.py notes $(TITLE)

blueprint: setup-hooks
	python3 scripts/new_note.py blueprints $(TITLE)

clean: setup-hooks
	@find . -type f \( \
		-name "AI_MANIFEST.md" -o -name "MANIFEST.md" -o \
		-name "*.aux" -o -name "*.log" -o -name "*.out" -o \
		-name "*.toc" -o -name "*.lof" -o -name "*.lot" -o \
		-name "*.fls" -o -name "*.fdb_latexmk" -o -name "*.synctex.gz" -o \
		-name "*.bbl" -o -name "*.blg" -o -name "*.idx" -o \
		-name "*.ilg" -o -name "*.ind" -o -name "*.bcf" -o \
		-name "*.run.xml" -o -name "*.pyc" -o -name "*.swp" -o \
		-name ".DS_Store" \
	\) -delete
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	@echo "🧹 Cleaned generated manifests, LaTeX build artifacts, Python cache, and temp files."

distclean: clean
	@find . -type f -name "*.pdf" -delete
	@echo "🗑️  Removed generated PDFs."
