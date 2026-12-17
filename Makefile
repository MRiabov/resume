LATEX_DIR := AI_Engineer
LATEX_MAIN := resume.tex
LATEX_FLAGS := -pdf -interaction=nonstopmode -halt-on-error -file-line-error

.PHONY: pdf watch clean

pdf:
	cd $(LATEX_DIR) && latexmk $(LATEX_FLAGS) $(LATEX_MAIN)

watch:
	cd $(LATEX_DIR) && latexmk $(LATEX_FLAGS) -pvc -view=none $(LATEX_MAIN)

clean:
	cd $(LATEX_DIR) && latexmk -c $(LATEX_MAIN)

# Build a tailored CV under its display name, e.g.
#   make cv DIR=roles/ai-llm-focused
#   make cv ALL=1
.PHONY: cv
cv:
	@if [ "$(ALL)" = "1" ]; then python3 scripts/build_cv.py --all; \
	else python3 scripts/build_cv.py $(DIR); fi

.PHONY: projects
projects:
	python3 scripts/generate_list_of_projects.py

.PHONY: pipeline
pipeline:
	python3 scripts/score_unposted_targets.py

# Joins the register to Ireland's company-level permit file (DETE xlsx).
.PHONY: permits
permits:
	python3 scripts/permit_overlap.py

# FILE=names.txt, one company per line; '-' reads stdin.
.PHONY: screen
screen:
	python3 scripts/screen_candidates.py $(FILE)
