#!/usr/bin/env bash
# prep_legal_file.sh — Convert .docx/.doc/.rtf to plain text via macOS textutil,
# verify PDF text-layer (OCR) legibility via native macOS PDFKit, and report
# size/page/chunking metrics without dumping large payloads to stdout.
#
# Usage:
#   prep_legal_file.sh <input_file> [output_txt_path]

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <input_file> [output_txt_path]" >&2
  exit 2
fi

INPUT="$1"
if [[ ! -f "$INPUT" ]]; then
  echo "ERROR: File not found: $INPUT" >&2
  exit 1
fi

BASENAME="$(basename "$INPUT")"
EXT_LOWER="$(printf '%s' "${BASENAME##*.}" | tr '[:upper:]' '[:lower:]')"
OUT_TXT="${2:-/tmp/legal_prep_${BASENAME%.*}.txt}"
mkdir -p "$(dirname "$OUT_TXT")"

PAGES="N/A"

case "$EXT_LOWER" in
  docx|doc|rtf|odt|html|htm)
    /usr/bin/textutil -convert txt "$INPUT" -output "$OUT_TXT"
    ;;
  pdf)
    PDF_META="$(/usr/bin/swift - "$INPUT" "$OUT_TXT" <<'SWIFT'
import Foundation
import PDFKit

let args = CommandLine.arguments
let inURL = URL(fileURLWithPath: args[1])
let outURL = URL(fileURLWithPath: args[2])

guard let doc = PDFDocument(url: inURL) else {
    fputs("PDF_OPEN_FAILED\n", stderr)
    exit(3)
}

let pageCount = doc.pageCount
var fullText = ""
var nonEmptyPages = 0

for i in 0..<pageCount {
    if let page = doc.page(at: i) {
        let t = (page.string ?? "").trimmingCharacters(in: .whitespacesAndNewlines)
        if !t.isEmpty {
            nonEmptyPages += 1
        }
        fullText += "\n=== PAGE \(i + 1) ===\n\(page.string ?? "")\n"
    }
}

try fullText.write(to: outURL, atomically: true, encoding: .utf8)
print("\(pageCount) \(nonEmptyPages)")
SWIFT
)" || {
      echo "DOCUMENT ERROR: I am unable to extract text from $BASENAME. Please ensure the document is OCR-processed or provide the raw text."
      exit 4
    }

    PAGES="$(printf '%s' "$PDF_META" | awk '{print $1}')"
    NON_EMPTY_PAGES="$(printf '%s' "$PDF_META" | awk '{print $2}')"
    ALPHA_CHARS="$(tr -cd '[:alnum:]' < "$OUT_TXT" | wc -c | tr -d ' ')"

    if [[ "${NON_EMPTY_PAGES:-0}" -eq 0 || "${ALPHA_CHARS:-0}" -lt 30 ]]; then
      echo "DOCUMENT ERROR: I am unable to extract text from $BASENAME. Please ensure the document is OCR-processed or provide the raw text."
      exit 4
    fi
    ;;
  txt|md|csv|tsv)
    cp "$INPUT" "$OUT_TXT"
    ;;
  *)
    echo "DOCUMENT ERROR: I am unable to extract text from $BASENAME. Please ensure the document is OCR-processed or provide the raw text."
    exit 4
    ;;
esac

BYTES="$(wc -c < "$OUT_TXT" | tr -d ' ')"
LINES="$(wc -l < "$OUT_TXT" | tr -d ' ')"
WORDS="$(wc -w < "$OUT_TXT" | tr -d ' ')"
KB="$(( (BYTES + 1023) / 1024 ))"

CHUNKING="NONE"
if [[ "$BYTES" -gt 51200 ]]; then
  CHUNKING="REQUIRED (>50 KB extracted text: read in line ranges or delegate via subagents)"
fi
if [[ "$PAGES" != "N/A" && "$PAGES" -gt 50 ]]; then
  CHUNKING="REQUIRED (>50 pages: apply Mandatory Output Chunking Trigger)"
fi

echo "STATUS: OK"
echo "SOURCE: $INPUT"
echo "OUTPUT: $OUT_TXT"
echo "PAGES: $PAGES"
echo "SIZE: ${BYTES} bytes (${KB} KB)"
echo "LINES: $LINES"
echo "WORDS: $WORDS"
echo "CHUNKING: $CHUNKING"
