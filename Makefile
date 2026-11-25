PY ?= python3

.PHONY: check site preview ship ship-dry

# Tests, then every permanent link (links.json) on the live site and the shared artifact links.
check:
	$(PY) -m unittest discover -s tests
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

# The only way to release the site. Refuses without OWS_SHIP=yes, which is set only after Kentaro approved what is new.
ship: check
	$(PY) scripts/ship_site.py
