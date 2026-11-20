# Per-book browser check of the Study Workspace

Checks all 27 New Testament books in headless Chrome, at phone width (390) and desktop width (1280).

    make site && python3 -m http.server 8779 --bind 127.0.0.1 --directory site &
    node --experimental-websocket scripts/workspace_check/books.mjs http://127.0.0.1:8779/workspace/ /tmp/wbcheck [Book ...]

For each book it walks every chapter through the data layer (SBLGNT, Kougo-yaku and BSB must have every verse the
manifest lists, or a pointer note saying where the words are), then opens the first and last chapter at both widths and
checks: no horizontal scroll, panels inside the viewport and not overlapping, no empty panel, words present, tapping the
first Greek word opens Word Study with a Strong's number, no console errors. A screenshot per book, chapter and width
goes to the output folder, and results.json holds the details. Needs Chrome or Chrome for Testing and Node 20+ with
`--experimental-websocket` (Node 22 does not need the flag).

Result 2026-11-20 (build of the unified-study-system branch): 27 of 27 books pass at both widths. The only verses a text
lacks are the ones the critical texts leave out (BSB has no Matt 17:21, 18:11, 23:14; Mark 7:16, 9:44, 9:46, 11:26, 15:28;
Luke 17:36, 23:17; John 5:4; Acts 8:37, 15:34, 24:7, 28:29; Rom 16:24; Rev 12:18), which the panels show as "not in this text".

Old Testament (`--ot`, Hebrew TAHOT, 39 books, same two widths, the Hebrew panel opened from the Greek tab's button): 39 of 39 pass
the render checks. Verses a text lacks, all differences in how the editions divide verses and shown as "not in this text":
Num 15:5, 1 Chr 16:13, Prov 26:19, Isa 4:4 and ten Psalms verses (49:9, 58:5, 63:6, 65:3, 76:9, 89:51, 105:6, 106:22, 132:4, 132:5) in the Kougo-yaku, which joins them to a neighbour; Josh 21:36-37 (not in the
Hebrew text); Ps 47:10 (Hebrew and BSB). On an Old Testament chapter the draft-alignment banner is now hidden, because the alignment is
New Testament only.
