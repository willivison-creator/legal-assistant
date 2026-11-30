#!/usr/bin/env python3
"""
Free CourtListener REST API v4 MCP Server (Stdio, Zero External Dependencies).
Provides federal, Fifth Circuit, and Mississippi case law search, citation
verification (anti-hallucination), opinion text retrieval, and live RECAP
federal docket lookup for the Antigravity legal-assistant plugin.

Authentication:
  Reads COURTLISTENER_API_TOKEN from environment OR from
  ~/.gemini/config/courtlistener_token (plain text file, mode 600).
  Never store tokens inside Google Drive or plugin directories.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional

BASE_URL = "https://www.courtlistener.com/api/rest/v4"
TOKEN_FILE = os.path.expanduser("~/.gemini/config/courtlistener_token")
USER_AGENT = "Antigravity-LegalAssistant-CourtListener-MCP/1.0"

COURT_ALIASES = {
    "scotus": "scotus",
    "5th": "ca5",
    "ca5": "ca5",
    "fifth": "ca5",
    "sdmiss": "mssd",
    "mssd": "mssd",
    "ndmiss": "msnd",
    "msnd": "msnd",
    "miss": "miss",
    "ms_supreme": "miss",
    "missctapp": "missctapp",
    "ms_appeals": "missctapp",
    "ms_federal": "ca5 mssd msnd",
    "ms_all": "scotus ca5 mssd msnd miss missctapp",
}

TOOLS: List[Dict[str, Any]] = [
    {
        "name": "courtlistener_search_opinions",
        "description": (
            "Search U.S. federal and state judicial opinions on CourtListener "
            "(Free Law Project). Supports court shortcuts: scotus, ca5 (5th Cir.), "
            "mssd (S.D. Miss.), msnd (N.D. Miss.), miss (MS Supreme Court), "
            "missctapp (MS Court of Appeals), ms_federal (ca5+mssd+msnd), or "
            "ms_all (scotus+ca5+mssd+msnd+miss+missctapp). Remember to append "
            "[EXTERNAL RESEARCH - VERIFY CONTEXT AND GOOD LAW] when citing."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query (case name, legal phrase, statute, or boolean query)."},
                "court": {"type": "string", "description": "Optional court code or alias (e.g. 'ca5', 'mssd', 'msnd', 'miss', 'ms_federal', 'ms_all')."},
                "filed_after": {"type": "string", "description": "Optional YYYY-MM-DD lower date bound."},
                "filed_before": {"type": "string", "description": "Optional YYYY-MM-DD upper date bound."},
                "limit": {"type": "integer", "description": "Max results to return (1-20, default 10)."},
            },
            "required": ["query"],
        },
    },
    {
        "name": "courtlistener_verify_citations",
        "description": (
            "Verify legal citations in a block of text or brief excerpt against "
            "CourtListener's Citation Lookup API v4. Extracts every citation and "
            "confirms whether it resolves to a real published opinion (anti-hallucination check)."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "Citation(s) or brief text containing citations to verify (e.g. '411 U.S. 792' or a full paragraph)."}
            },
            "required": ["text"],
        },
    },
    {
        "name": "courtlistener_get_opinion",
        "description": (
            "Fetch opinion metadata and plain text from CourtListener by opinion ID "
            "or cluster ID so you can verify exact verbatim quotations and pinpoint holdings."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "opinion_id": {"type": "integer", "description": "CourtListener opinion ID (from search_opinions or verify_citations)."},
                "cluster_id": {"type": "integer", "description": "Optional CourtListener cluster ID if opinion_id is unknown."},
                "max_chars": {"type": "integer", "description": "Maximum text characters to return (default 12000, max 40000)."},
            },
        },
    },
    {
        "name": "courtlistener_search_dockets",
        "description": (
            "Search live federal court dockets in the RECAP Archive (PACER mirror) "
            "by case name, party, docket number, or court (e.g. 'mssd', 'msnd', 'ca5')."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Party name, case name, or keyword query."},
                "docket_number": {"type": "string", "description": "Optional case/docket number (e.g. '3:24-cv-00816')."},
                "court": {"type": "string", "description": "Optional federal court code (e.g. 'mssd', 'msnd', 'ca5')."},
                "limit": {"type": "integer", "description": "Max dockets to return (1-20, default 10)."},
            },
        },
    },
    {
        "name": "courtlistener_get_docket_entries",
        "description": (
            "Fetch docket metadata and recent docket entries (with free RECAP PDF links "
            "where available) for a specific CourtListener docket ID."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "docket_id": {"type": "string", "description": "CourtListener docket ID (from courtlistener_search_dockets, e.g. '69482316')."},
                "limit": {"type": "integer", "description": "Max docket entries to return (1-50, default 25)."},
            },
            "required": ["docket_id"],
        },
    },
]


def get_token() -> Optional[str]:
    env_tok = (os.environ.get("COURTLISTENER_API_TOKEN") or "").strip()
    if env_tok:
        return env_tok
    if os.path.isfile(TOKEN_FILE):
        try:
            with open(TOKEN_FILE, "r", encoding="utf-8") as fh:
                tok = fh.read().strip()
                if tok:
                    return tok
        except OSError:
            pass
    return None


def token_setup_message() -> str:
    return (
        "COURTLISTENER API TOKEN REQUIRED (Free Account):\n"
        "1. Create or sign in to a free account at https://www.courtlistener.com/sign-in/\n"
        "2. Open your Profile -> API Token page (https://www.courtlistener.com/profile/api/) and copy your token.\n"
        f"3. Save the token to {TOKEN_FILE} (chmod 600) — e.g. run:\n"
        f"   printf '%s' 'YOUR_TOKEN_HERE' > {TOKEN_FILE} && chmod 600 {TOKEN_FILE}\n"
        "   (Stored locally outside Google Drive so it is never synced.)"
    )


def api_request(
    path: str,
    params: Optional[Dict[str, Any]] = None,
    method: str = "GET",
    form_data: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    token = get_token()
    if not token:
        raise ValueError(token_setup_message())

    url = f"{BASE_URL}/{path.lstrip('/')}"
    if params:
        clean = {k: v for k, v in params.items() if v is not None and v != ""}
        if clean:
            url += "?" + urllib.parse.urlencode(clean)

    headers = {
        "Authorization": f"Token {token}",
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    }

    data_bytes = None
    if form_data is not None:
        data_bytes = urllib.parse.urlencode(form_data).encode("utf-8")
        headers["Content-Type"] = "application/x-www-form-urlencoded"

    req = urllib.request.Request(url, data=data_bytes, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:500]
        if e.code == 401:
            raise ValueError(f"CourtListener 401 Unauthorized — check your API token in {TOKEN_FILE}.\nDetails: {body}")
        if e.code == 429:
            raise ValueError(f"CourtListener 429 Rate Limit Exceeded — wait briefly and retry.\nDetails: {body}")
        raise ValueError(f"CourtListener HTTP {e.code}: {body}")
    except urllib.error.URLError as e:
        raise ValueError(f"Network error contacting CourtListener: {e}")


def strip_html(html_text: str) -> str:
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html_text, flags=re.S | re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</p\s*>", "\n\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def resolve_court(court: Optional[str]) -> Optional[str]:
    if not court:
        return None
    key = court.strip().lower()
    return COURT_ALIASES.get(key, key)


def handle_tool_call(name: str, args: Dict[str, Any]) -> str:
    if name == "courtlistener_search_opinions":
        limit = max(1, min(int(args.get("limit") or 10), 20))
        params = {
            "q": args["query"],
            "type": "o",
            "court": resolve_court(args.get("court")),
            "filed_after": args.get("filed_after"),
            "filed_before": args.get("filed_before"),
        }
        data = api_request("search/", params=params)
        results = data.get("results", [])[:limit]
        lines = [f"Found {data.get('count', len(results))} opinions (showing {len(results)}):"]
        for r in results:
            cites = ", ".join(r.get("citation") or []) or "No reporter cite"
            url = "https://www.courtlistener.com" + (r.get("absolute_url") or "")
            snippet = ""
            opinions = r.get("opinions") or []
            op_id = opinions[0].get("id") if opinions else None
            if opinions and opinions[0].get("snippet"):
                snippet = strip_html(opinions[0]["snippet"])[:280]
            lines.append(
                f"- **{r.get('caseName', 'Unknown')}**, {cites} ({r.get('court', '')} {r.get('dateFiled', '')})\n"
                f"  Cluster ID: `{r.get('cluster_id')}` | Opinion ID: `{op_id}` | URL: {url}\n"
                + (f"  Snippet: {snippet}" if snippet else "")
            )
        return "\n".join(lines)

    if name == "courtlistener_verify_citations":
        data = api_request("citation-lookup/", method="POST", form_data={"text": args["text"]})
        items = data if isinstance(data, list) else data.get("results", [data])
        lines = [f"Citation Lookup Results ({len(items)} citation(s) parsed):"]
        for item in items:
            cite = item.get("citation", "?")
            status = item.get("status", "?")
            clusters = item.get("clusters") or []
            if clusters:
                c0 = clusters[0]
                url = "https://www.courtlistener.com" + (c0.get("absolute_url") or "")
                lines.append(
                    f"- `{cite}` -> **VERIFIED** (HTTP {status}): **{c0.get('case_name', 'Unknown')}** "
                    f"({c0.get('date_filed', '')}) | Cluster ID: `{c0.get('id')}` | {url}"
                )
            else:
                err = item.get("error_message") or "Not found in CourtListener"
                lines.append(f"- `{cite}` -> **UNVERIFIED** (HTTP {status}): {err}")
        return "\n".join(lines)

    if name == "courtlistener_get_opinion":
        max_chars = max(500, min(int(args.get("max_chars") or 12000), 40000))
        op_id = args.get("opinion_id")
        cl_id = args.get("cluster_id")
        if not op_id and cl_id:
            cluster = api_request(f"clusters/{int(cl_id)}/")
            sub_ops = cluster.get("sub_opinions") or []
            if not sub_ops:
                return f"Cluster {cl_id} ({cluster.get('case_name')}) has no sub-opinions listed."
            m = re.search(r"/opinions/(\d+)/", str(sub_ops[0]))
            if not m:
                return f"Could not resolve opinion ID from cluster {cl_id}: {sub_ops[0]}"
            op_id = int(m.group(1))
        if not op_id:
            raise ValueError("Provide either opinion_id or cluster_id.")
        op = api_request(f"opinions/{int(op_id)}/")
        raw_text = (
            op.get("plain_text")
            or op.get("html_with_citations")
            or op.get("html_lawbox")
            or op.get("html")
            or op.get("xml_harvard")
            or ""
        )
        clean_text = strip_html(raw_text) if "<" in raw_text else raw_text.strip()
        truncated = len(clean_text) > max_chars
        url = "https://www.courtlistener.com" + (op.get("absolute_url") or "")
        header = (
            f"Opinion ID: `{op.get('id')}` | Type: `{op.get('type')}` | Author: `{op.get('author_str') or 'Per Curiam/Unlisted'}`\n"
            f"URL: {url}\n"
            f"Length: {len(clean_text)} chars" + (f" (truncated to {max_chars})" if truncated else "") + "\n\n"
        )
        return header + clean_text[:max_chars]

    if name == "courtlistener_search_dockets":
        limit = max(1, min(int(args.get("limit") or 10), 20))
        q_parts = []
        if args.get("query"):
            q_parts.append(args["query"])
        if args.get("docket_number"):
            q_parts.append(f'docketNumber:"{args["docket_number"]}"')
        if not q_parts:
            raise ValueError("Provide at least query or docket_number.")
        params = {
            "q": " ".join(q_parts),
            "type": "r",
            "court": resolve_court(args.get("court")),
        }
        data = api_request("search/", params=params)
        results = data.get("results", [])[:limit]
        lines = [f"Found {data.get('count', len(results))} RECAP dockets (showing {len(results)}):"]
        for r in results:
            url = "https://www.courtlistener.com" + (r.get("docket_absolute_url") or r.get("absolute_url") or "")
            lines.append(
                f"- **{r.get('caseName', 'Unknown')}** | No. `{r.get('docketNumber', '')}` ({r.get('court', '')})\n"
                f"  Docket ID: `{r.get('docket_id')}` | Filed: {r.get('dateFiled', '')} | Judge: {r.get('assignedTo', '')}\n"
                f"  URL: {url}"
            )
        return "\n".join(lines)

    if name == "courtlistener_get_docket_entries":
        docket_id = int(str(args["docket_id"]).strip())
        limit = max(1, min(int(args.get("limit") or 25), 50))
        docket = api_request(f"dockets/{docket_id}/")
        entries_resp = api_request("docket-entries/", params={"docket": docket_id, "order_by": "-date_filed,-entry_number"})
        entries = entries_resp.get("results", [])[:limit]
        url = "https://www.courtlistener.com" + (docket.get("absolute_url") or "")
        lines = [
            f"**{docket.get('case_name', 'Unknown')}** | No. `{docket.get('docket_number', '')}` | Court: `{docket.get('court_id', '')}`",
            f"Filed: {docket.get('date_filed', '')} | Terminated: {docket.get('date_terminated') or 'Active'} | URL: {url}",
            f"\nRecent Docket Entries (showing {len(entries)} of {entries_resp.get('count', len(entries))}):",
        ]
        for e in entries:
            recap_docs = e.get("recap_documents") or []
            pdf_links = [
                f"https://storage.courtlistener.com/{d['filepath_local']}"
                for d in recap_docs
                if d.get("is_available") and d.get("filepath_local")
            ]
            raw_desc = (e.get("description") or "").strip()
            if not raw_desc and recap_docs:
                raw_desc = (recap_docs[0].get("description") or recap_docs[0].get("short_description") or "").strip()
            desc = raw_desc.replace("\n", " ")[:240]
            num = e.get("entry_number")
            num_label = f"#{num}" if num is not None else "Minute"
            line = f"- [{num_label}] ({e.get('date_filed') or ''}) {desc}"
            if pdf_links:
                line += f" | Free RECAP PDF: {pdf_links[0]}"
            lines.append(line)
        return "\n".join(lines)

    raise ValueError(f"Unknown tool: {name}")


def send_message(msg: Dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue

        req_id = req.get("id")
        method = req.get("method")
        params = req.get("params") or {}

        if method == "notifications/initialized":
            continue

        if method == "initialize":
            send_message({
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": params.get("protocolVersion", "2024-11-05"),
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "legal-assistant-courtlistener", "version": "1.0.0"},
                },
            })
        elif method == "tools/list":
            send_message({"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            tname = params.get("name", "")
            targs = params.get("arguments") or {}
            try:
                text = handle_tool_call(tname, targs)
                send_message({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"content": [{"type": "text", "text": text}], "isError": False},
                })
            except Exception as exc:
                send_message({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"content": [{"type": "text", "text": str(exc)}], "isError": True},
                })
        elif req_id is not None:
            send_message({
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })


if __name__ == "__main__":
    main()
