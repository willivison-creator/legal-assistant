#!/usr/bin/env python3
"""
extract_depo_quotes.py — Deterministic verbatim Page:Line extractor for plain-text
deposition transcripts (.txt). Eliminates LLM truncation, paraphrasing, and skipped
ranges, consolidate-merging overlapping or adjacent citations automatically.

Usage:
  python3 extract_depo_quotes.py <transcript.txt> "39:5-40:13, 40:8-17, 77:11-18"
  python3 extract_depo_quotes.py <transcript.txt> --from-brief <brief.txt> --witness "Smith"
"""

import argparse
import re
import sys
from pathlib import Path

LINE_NUM_RE = re.compile(r"^\s*(\d{1,2})\s{1,6}(.*)$")
RANGE_TOKEN_RE = re.compile(r"(\d+)\s*:\s*(\d+)(?:\s*[-–—]\s*(?:(\d+)\s*:\s*)?(\d+))?")


def parse_transcript(text: str) -> dict[tuple[int, int], str]:
    """Parse a standard 25-line-per-page ASCII deposition transcript into {(page, line): raw_line}."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    store: dict[tuple[int, int], str] = {}
    current_page = 1
    last_line_num = 0

    for idx, raw in enumerate(lines):
        stripped = raw.strip("\f ")
        m_explicit = re.match(r"^\s*(?:Page\s+|PAGE\s+)(\d+)\b", stripped)
        if m_explicit:
            current_page = int(m_explicit.group(1))
            last_line_num = 0
            continue

        if re.match(r"^\d{1,4}$", stripped):
            val = int(stripped)
            lookahead = "\n".join(lines[idx + 1 : idx + 5])
            if re.search(r"(?m)^\s*1\s+", lookahead) and val >= current_page:
                current_page = val
                last_line_num = 0
                continue

        m_ln = LINE_NUM_RE.match(raw.lstrip("\f"))
        if m_ln:
            ln = int(m_ln.group(1))
            if 1 <= ln <= 25:
                if ln == 1 and last_line_num >= 20:
                    if (current_page, 1) in store:
                        current_page += 1
                last_line_num = ln
                store[(current_page, ln)] = f"{ln:2d}  {m_ln.group(2).rstrip()}"
    return store


def parse_ranges(spec: str) -> list[tuple[int, int, int, int]]:
    """Parse Pg:Ln-Pg:Ln or Pg:Ln-Ln specifications and merge overlapping/adjacent intervals."""
    raw_ranges = []
    for m in RANGE_TOKEN_RE.finditer(spec):
        p1 = int(m.group(1))
        l1 = int(m.group(2))
        if m.group(4) is None:
            p2, l2 = p1, l1
        elif m.group(3) is None:
            p2, l2 = p1, int(m.group(4))
        else:
            p2, l2 = int(m.group(3)), int(m.group(4))
        raw_ranges.append((p1, l1, p2, l2))

    if not raw_ranges:
        return []

    def to_abs(p: int, l: int) -> int:
        return p * 25 + l

    raw_ranges.sort(key=lambda r: (to_abs(r[0], r[1]), to_abs(r[2], r[3])))
    merged = [raw_ranges[0]]
    for cur in raw_ranges[1:]:
        prev = merged[-1]
        if to_abs(cur[0], cur[1]) <= to_abs(prev[2], prev[3]) + 1:
            if to_abs(cur[2], cur[3]) > to_abs(prev[2], prev[3]):
                merged[-1] = (prev[0], prev[1], cur[2], cur[3])
        else:
            merged.append(cur)
    return merged


def format_range_label(r: tuple[int, int, int, int]) -> str:
    p1, l1, p2, l2 = r
    if p1 == p2 and l1 == l2:
        return f"{p1}:{l1}"
    if p1 == p2:
        return f"{p1}:{l1}-{l2}"
    return f"{p1}:{l1}-{p2}:{l2}"


def main():
    ap = argparse.ArgumentParser(description="Deterministic verbatim Q&A deposition range extractor.")
    ap.add_argument("transcript", help="Path to plain-text (.txt) deposition transcript")
    ap.add_argument("ranges", nargs="?", default="", help="Comma/space-separated Pg:Ln ranges")
    ap.add_argument("--from-brief", help="Extract all Pg:Ln ranges cited for --witness from a brief/text file")
    ap.add_argument("--witness", default="", help="Witness surname or exhibit label to filter in --from-brief")
    ap.add_argument("-o", "--output", help="Optional output file path")
    args = ap.parse_args()

    t_path = Path(args.transcript)
    if not t_path.exists():
        sys.exit(f"ERROR: Transcript file not found: {t_path}")

    store = parse_transcript(t_path.read_text(encoding="utf-8", errors="replace"))
    if not store:
        sys.exit("DOCUMENT ERROR: Could not detect numbered 1-25 transcript lines in file.")

    spec = args.ranges
    if args.from_brief:
        b_text = Path(args.from_brief).read_text(encoding="utf-8", errors="replace")
        found = []
        pattern = (
            re.compile(rf"(?i){re.escape(args.witness)}[^()\n]{{0,35}}?(\d+:\d+(?:\s*[-–—]\s*(?:\d+:)?\d+)?)")
            if args.witness
            else RANGE_TOKEN_RE
        )
        for m in pattern.finditer(b_text):
            token = m.group(1) if args.witness else m.group(0)
            ctx = b_text[max(0, m.start() - 25) : m.start()].lower()
            if "see generally" in ctx:
                continue
            found.append(token)
        spec = ", ".join(found)

    merged = parse_ranges(spec)
    if not merged:
        sys.exit("ERROR: No valid Pg:Ln ranges parsed.")

    out_blocks = [f"# Verbatim Transcript Excerpts ({len(merged)} Consolidated Ranges)\n"]
    for idx, r in enumerate(merged, 1):
        p1, l1, p2, l2 = r
        label = format_range_label(r)
        out_blocks.append(f"## [{idx}] {label}")
        cur_p = p1
        while cur_p <= p2:
            start_l = l1 if cur_p == p1 else 1
            end_l = l2 if cur_p == p2 else 25
            out_blocks.append(f"--- Page {cur_p} ---")
            for ln in range(start_l, end_l + 1):
                txt = store.get((cur_p, ln), f"{ln:2d}  [LINE NOT FOUND IN TRANSCRIPT]")
                out_blocks.append(txt)
            cur_p += 1
        out_blocks.append("")

    result = "\n".join(out_blocks)
    if args.output:
        Path(args.output).write_text(result, encoding="utf-8")
        print(f"Wrote {len(merged)} consolidated verbatim ranges to {args.output}")
    else:
        print(result)


if __name__ == "__main__":
    main()
