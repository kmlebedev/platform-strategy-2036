#!/usr/bin/env bash
# OCR a scanned PDF into per-page text files.
# Usage: tools/ocr_pdf.sh sources/raw/289fz.pdf sources/pages/289fz
set -euo pipefail
pdf="$1"; out="$2"
tmp="$(mktemp -d)"
mkdir -p "$out"
pdftoppm -r 300 -gray -png "$pdf" "$tmp/p"
for img in "$tmp"/p-*.png; do
  n="$(basename "$img" .png | sed 's/^p-//')"
  tesseract "$img" "$out/page-$n" -l rus --psm 3 >/dev/null 2>&1
done
rm -rf "$tmp"
echo "OCR done: $(ls "$out"/page-*.txt | wc -l | tr -d ' ') pages -> $out"
