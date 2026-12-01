#!/usr/bin/env python3
"""
lookup_bank_resources.py — Fast, zero-dependency CLI issue-routing lookup over
all cataloged resources in `Gemini_LegalAssistant` (`references/bank-catalog.json`).

Examples:
  lookup_bank_resources.py --issue "Eleventh Amendment" --top 10
  lookup_bank_resources.py --issue "Gupta" --type "MSJ"
  lookup_bank_resources.py --query "sham affidavit hearsay declaration"
  lookup_bank_resources.py --kb-pages "FMLA"
  lookup_bank_resources.py --list-issues
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

CATALOG_PATH = Path(__file__).resolve().parent.parent / "references" / "bank-catalog.json"


def load_catalog() -> List[Dict[str, Any]]:
    if not CATALOG_PATH.exists():
        sys.stderr.write(f"ERROR: Catalog not found at {CATALOG_PATH}\n")
        sys.exit(1)
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def tokenize(text: str) -> List[str]:
    return [t for t in re.split(r"[^a-z0-9§]+", text.lower()) if len(t) >= 2]


def score_item(item: Dict[str, Any], issue_q: str, type_q: str, bank_q: str, agency_q: str, query_q: str) -> float:
    score = 0.0
    if bank_q and bank_q.lower() not in item.get("bank", "").lower() and bank_q.lower() not in item.get("subfolder", "").lower():
        return -1.0
    if agency_q and agency_q.lower() not in item.get("case_agency_court", "").lower() and agency_q.lower() not in item.get("title", "").lower():
        return -1.0

    issues_joined = " | ".join(item.get("issue_tags", [])).lower()
    types_joined = " | ".join(item.get("motion_or_task_types", [])).lower() + " " + item.get("doc_category", "").lower()
    auth_joined = " | ".join(item.get("key_authorities", [])).lower()
    full_blob = " ".join([
        item.get("title", ""),
        issues_joined,
        types_joined,
        auth_joined,
        item.get("case_agency_court", ""),
        item.get("substantive_summary", ""),
        item.get("when_to_use", ""),
    ]).lower()

    if issue_q:
        iq = issue_q.lower()
        if iq in issues_joined:
            score += 12.0
        else:
            toks = tokenize(iq)
            matched = sum(1 for t in toks if t in full_blob)
            if matched == 0:
                return -1.0
            score += matched * 3.5

    if type_q:
        tq = type_q.lower()
        if tq in types_joined:
            score += 8.0
        elif tq in full_blob:
            score += 3.0
        else:
            return -1.0

    if query_q:
        qtoks = tokenize(query_q)
        if not qtoks:
            score += 1.0
        else:
            matched = 0
            for t in qtoks:
                if t in item.get("title", "").lower():
                    score += 4.0
                    matched += 1
                elif t in issues_joined or t in auth_joined:
                    score += 3.5
                    matched += 1
                elif t in full_blob:
                    score += 1.5
                    matched += 1
            if matched == 0:
                return -1.0

    if not (issue_q or type_q or query_q):
        score = 1.0

    # Slight boost for winning Orders, filed AG Briefs, and Westlaw Memos
    cat = item.get("doc_category", "")
    if cat == "Order":
        score += 1.2
    elif cat in {"Brief", "Research Memo"}:
        score += 0.8
    return score


def main() -> None:
    ap = argparse.ArgumentParser(description="Search Gemini_LegalAssistant Issue-Routing Catalog.")
    ap.add_argument("--issue", default="", help="Filter/rank by legal issue, claim, statute, or defense")
    ap.add_argument("--type", default="", help="Filter/rank by motion or document type (e.g. 'MSJ', '12(b)(6)', 'MIL', 'RFP')")
    ap.add_argument("--bank", default="", help="Restrict to a specific bank or subfolder")
    ap.add_argument("--agency", default="", help="Restrict to a case, agency (MDPS, MDHS, MDOC...), or court")
    ap.add_argument("--query", default="", help="Free-text keyword query across titles, authorities, summaries, and triggers")
    ap.add_argument("--kb-pages", default="", help="Search exact chapter/page ranges inside the 12 AI Knowledge Base PDFs")
    ap.add_argument("--list-issues", action="store_true", help="List all indexed issue tags and resource counts")
    ap.add_argument("--top", type=int, default=12, help="Maximum results to return (default: 12)")
    ap.add_argument("--json", action="store_true", help="Output matching entries as JSON")
    args = ap.parse_args()

    catalog = load_catalog()

    if args.list_issues:
        counts: Dict[str, int] = {}
        for it in catalog:
            for tag in it.get("issue_tags", []):
                counts[tag] = counts.get(tag, 0) + 1
        for tag, cnt in sorted(counts.items(), key=lambda x: (-x[1], x[0])):
            print(f"{cnt:3d}  {tag}")
        return

    if args.kb_pages:
        q = args.kb_pages.lower()
        qtoks = tokenize(q)
        hits = []
        for it in catalog:
            if it.get("bank") != "AI Knowledge Base":
                continue
            for ch in it.get("chapter_page_map", []):
                blob = f"{ch.get('section_or_topic', '')} {ch.get('use_for', '')} {it.get('title', '')}".lower()
                if q in blob or (qtoks and any(t in blob for t in qtoks)):
                    hits.append((it["title"], it["drive_id"], it["url"], ch))
        if not hits:
            print(f"No AI Knowledge Base chapter/page matches for '{args.kb_pages}'.")
            return
        print(f"AI Knowledge Base Page Matches for '{args.kb_pages}' ({len(hits)} sections):")
        for title, did, url, ch in hits[: args.top * 2]:
            print(f"- {title} ({ch['pages']}): {ch['section_or_topic']}")
            print(f"  Use for: {ch['use_for']} | ID: {did} | {url}")
        return

    scored = []
    for it in catalog:
        s = score_item(it, args.issue, args.type, args.bank, args.agency, args.query)
        if s >= 0:
            scored.append((s, it))

    scored.sort(key=lambda x: (-x[0], x[1].get("subfolder", ""), x[1].get("title", "")))
    top_items = [it for _, it in scored[: args.top]]

    if args.json:
        print(json.dumps(top_items, indent=2))
        return

    print(f"Matched {len(scored)} bank resource(s) (showing top {len(top_items)}):\n")
    for i, it in enumerate(top_items, 1):
        auths = ", ".join(it.get("key_authorities", [])[:4])
        types = ", ".join(it.get("motion_or_task_types", [])[:4])
        print(f"{i}. [{it.get('doc_category')}] {it.get('title')}")
        print(f"   Location: {it.get('subfolder')} | Case/Court: {it.get('case_agency_court')} | Pages: {it.get('page_count') or 'N/A'}")
        if types:
            print(f"   Task/Motion Types: {types}")
        if auths:
            print(f"   Key Authorities: {auths}")
        print(f"   Summary: {it.get('substantive_summary')}")
        print(f"   When to Pull: {it.get('when_to_use')}")
        print(f"   Drive ID: {it.get('drive_id')} | {it.get('url')}\n")


if __name__ == "__main__":
    main()
