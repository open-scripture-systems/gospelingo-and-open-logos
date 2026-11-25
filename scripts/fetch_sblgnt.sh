#!/bin/sh
# Fetch the SBLGNT text files (CC BY 4.0) into data/sources/sblgnt, pinned to one commit of Faithlife/SBLGNT.
# The 27 files are committed, so this is only needed to refresh them. See SOURCES.md.
set -e
cd "$(dirname "$0")/.."
REV=d7f35adca9ec410e1d1499c63b4dd989d76c8d4d   # master on 2026-10-25, SBLGNT v1.2
mkdir -p data/sources/sblgnt
for b in Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet \
         1John 2John 3John Jude Rev; do
  curl -sfL -o "data/sources/sblgnt/$b.txt" "https://raw.githubusercontent.com/Faithlife/SBLGNT/$REV/data/sblgnt/text/$b.txt"
done
curl -sfL -o data/sources/sblgnt/LICENSE "https://raw.githubusercontent.com/Faithlife/SBLGNT/$REV/LICENSE"
ls data/sources/sblgnt | wc -l
