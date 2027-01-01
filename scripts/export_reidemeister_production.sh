#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/diagramas/producao"
mkdir -p "$OUT"

for roman in I II III; do
  source="$ROOT/diagramas/reidemeister-${roman}.svg"
  test -s "$source"
  inkscape "$source" --export-area-page --export-text-to-path --export-type=pdf --export-filename="$OUT/reidemeister-${roman}.pdf"
  inkscape "$source" --export-area-page --export-text-to-path --export-type=eps --export-filename="$OUT/reidemeister-${roman}.eps"
  test -s "$OUT/reidemeister-${roman}.pdf"
  test -s "$OUT/reidemeister-${roman}.eps"
done

source="$ROOT/diagramas/reidemeister-I-mirror.svg"
test -s "$source"
inkscape "$source" --export-area-page --export-text-to-path --export-type=pdf --export-filename="$OUT/reidemeister-I-mirror.pdf"
inkscape "$source" --export-area-page --export-text-to-path --export-type=eps --export-filename="$OUT/reidemeister-I-mirror.eps"
test -s "$OUT/reidemeister-I-mirror.pdf"
test -s "$OUT/reidemeister-I-mirror.eps"
printf 'PASS: exported PDF and EPS for Reidemeister I, mirrored I, II and III.\n'
