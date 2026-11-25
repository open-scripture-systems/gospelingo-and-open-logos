PY ?= python3

.PHONY: check site preview stage stage-layout ship ship-dry

# Tests, the design system lint (design/README.md), then every permanent link (links.json) on the live site and the shared artifact links.
check:
	$(PY) -m unittest discover -s tests
	$(PY) scripts/check_design.py
	$(PY) scripts/check_links.py

# The whole site in site/ (needs the exports and build_pages.py first, see README). Draft alignment labelled.
site:
	$(PY) scripts/build_site.py --draft

# The site on this Mac only, with the feedback button in preview mode: http://127.0.0.1:8778/
preview:
	$(PY) scripts/build_site.py --draft --preview --with denmo
	$(PY) -m http.server 8778 --bind 127.0.0.1 --directory site

ship-dry:
	$(PY) scripts/ship_site.py --dry-run

# Staging: the same build and overlay as a release, pushed to https://open-scripture-systems.github.io/staging/,
# then every permanent link and the layout check (nine widths, English and Japanese) against it. Needs no approval.
stage: check
	$(PY) scripts/ship_site.py --stage
	$(PY) scripts/stage_layout.py

stage-layout:
	$(PY) scripts/stage_layout.py

# The only way to release the site. Refuses without OWS_SHIP=yes, which is set only after Kentaro approved what is new
# on staging, and refuses unless this commit, with these flags, is what make stage last put on staging.
ship: check
	$(PY) scripts/ship_site.py
