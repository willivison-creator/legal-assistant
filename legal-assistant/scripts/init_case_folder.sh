#!/usr/bin/env bash
# init_case_folder.sh — Idempotently initializes or standardizes an active case
# folder under `AG CIVIL_ONGOING CASES` (`12VxKNpz6dxKcnqTSASEjR5AmCqFudHaL`)
# using the canonical naming format `[Plaintiff Last Name] v. [Agency Initials]`
# and uniform 6-subfolder layout:
#   1. ECF Filings & Orders
#   2. Discovery
#   3. Depositions (+ Deposition Summaries & Text Transcripts)
#   4. Research & Memos
#   5. Drafts & Work Product
#   6. Trial Prep
#
# Usage:
#   init_case_folder.sh "<Last Name> v. <Agency>"

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 \"<Plaintiff Last Name> v. <Agency Initials>\"" >&2
  exit 2
fi

CASE_NAME="$1"
ONGOING_ROOT_ID="12VxKNpz6dxKcnqTSASEjR5AmCqFudHaL"

python3 - "$ONGOING_ROOT_ID" "$CASE_NAME" <<'PY'
import json, subprocess, sys, time

ongoing_root = sys.argv[1]
case_name = sys.argv[2].strip()

def gdrive(args):
    delay = 2.0
    for attempt in range(6):
        p = subprocess.run(["gdrive"] + args, capture_output=True, text=True)
        if p.returncode == 0:
            return p.stdout
        err = (p.stderr or "") + (p.stdout or "")
        if any(k in err for k in ("RATE_LIMIT", "rateLimit", "429", "403", "Quota")) and attempt < 5:
            time.sleep(delay)
            delay = min(delay * 1.8, 20)
            continue
        raise RuntimeError(f"gdrive {' '.join(args)} failed: {err[:300]}")
    raise RuntimeError("Exhausted retries")

def ls_folders(parent_id):
    raw = gdrive(["readonly", "ls", parent_id, "--max", "0", "--json"]).strip()
    items = json.loads(raw) if raw else []
    return {
        it["name"]: it["id"]
        for it in items
        if it.get("mimeType") == "application/vnd.google-apps.folder"
    }

def ensure_folder(parent_id, name, existing_map=None):
    if existing_map is None:
        existing_map = ls_folders(parent_id)
    if name in existing_map:
        return existing_map[name], False
    out = gdrive(["mutate", "mkdir", name, "--parent", parent_id, "--json"]).strip()
    try:
        fid = json.loads(out).get("id", "")
    except Exception:
        fid = ""
    if not fid:
        fid = ls_folders(parent_id)[name]
    return fid, True

case_id, created_case = ensure_folder(ongoing_root, case_name)
subs_existing = ls_folders(case_id)

CANONICAL_SUBFOLDERS = [
    "ECF Filings & Orders",
    "Discovery",
    "Depositions",
    "Research & Memos",
    "Drafts & Work Product",
    "Trial Prep",
]

result = {
    "case_name": case_name,
    "case_folder_id": case_id,
    "case_url": f"https://drive.google.com/drive/folders/{case_id}",
    "created_case_folder": created_case,
    "subfolders": {},
}

for sub in CANONICAL_SUBFOLDERS:
    sid, _ = ensure_folder(case_id, sub, subs_existing)
    result["subfolders"][sub] = sid

depo_subs = ls_folders(result["subfolders"]["Depositions"])
depo_sum_id, _ = ensure_folder(result["subfolders"]["Depositions"], "Deposition Summaries", depo_subs)
depo_txt_id, _ = ensure_folder(result["subfolders"]["Depositions"], "Text Transcripts", depo_subs)
result["subfolders"]["Depositions/Deposition Summaries"] = depo_sum_id
result["subfolders"]["Depositions/Text Transcripts"] = depo_txt_id

print(json.dumps(result, indent=2))
PY
