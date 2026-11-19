# Links that must never die

People outside hold links to this work. On 2026-11-17 a seminary professor in Japan was given two of them and said
he would show them to his students:

- https://vadneyk.github.io/open-scripture-systems/?lang=ja (the public site, in Japanese)
- https://claude.ai/artifact/VXGHt4hkf5s7SsPuBJpAfP (the Study Workspace prototype)

## The rule

1. A page that has been published is never removed. Every path in `links.json` under `permanent` must exist in every
   release.
2. If a page moves, the old path stays as a small page that sends the reader to the new one (as the `/ja/` paths do),
   and the move is written into `links.json` under `redirects`.
3. The query forms are part of the promise: `?lang=ja`, `?lang=en` and `?text=large` keep working on every page.
4. A shared claude.ai artifact is never deleted. An artifact page cannot redirect by itself: its frame does not let
   a page send the reader's tab elsewhere. When its content moves to the site, the artifact becomes a short notice
   with a plain link to the new page (`frontends/workspace/moved.html`).
5. A new link given to someone outside is added to `links.json` the same day.

## The check

`make check` runs the tests and then `scripts/check_links.py`, which asks the live site for every permanent path and
the shared artifact links, and fails if one does not answer. `scripts/site_overlay.py` and `scripts/ship_site.py`
refuse a release that would delete a file or leave a permanent path missing, and a release rolls itself back if the
live check fails afterwards.

What the check cannot see: whether a claude.ai artifact is still shared with the people who hold its link. That is a
setting in the artifact's Share menu, and only Kentaro can see and change it.
