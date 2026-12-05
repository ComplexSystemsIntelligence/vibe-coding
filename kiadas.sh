#!/usr/bin/env bash
# Kiadás előkészítése: a teljes webhely fordítása, majd a PDF- és EPUB-fájlok bemásolása a kiadas/ mappába,
# hogy a GitHub-kiadás forráscsomagjával a Zenodo az olvasható könyvet is archiválja.
# Előtte frissítendő: a CITATION.cff (version, date-released) és a _shared/latex/preamble.tex \peverzio sora.
set -euo pipefail
cd "$(dirname "$0")"
./build.sh
mkdir -p kiadas
cp _site/kezikonyv/vibe-coding.pdf kiadas/vibe-coding-kezikonyv.pdf
cp _site/kezikonyv/vibe-coding.epub kiadas/vibe-coding-kezikonyv.epub
cp _site/gyakorlat/vibe-coding-gyakorlat.pdf kiadas/vibe-coding-gyakorlat.pdf
ls -la kiadas
