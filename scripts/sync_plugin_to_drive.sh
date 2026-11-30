#!/usr/bin/env bash
# sync_plugin_to_drive.sh — Idempotently mirrors the local Antigravity
# legal-assistant plugin (~/.gemini/config/plugins/legal-assistant/) to
# Google Drive (Gemini_LegalAssistant/Antigravity Plugin - legal-assistant/).
# Updates existing Drive files in-place (preserving IDs), retries transient
# Drive API rate limits with backoff, and uploads new files without duplicates.

set -euo pipefail

LOCAL_ROOT="/Users/willivison/.gemini/config/plugins/legal-assistant"
DRIVE_ROOT_ID="1TZbfzLpGuYlFgcjg2s3On06Y-hUMFGvF"

python3 -u - "$LOCAL_ROOT" "$DRIVE_ROOT_ID" <<'PY'
import os, sys, json, time, subprocess

local_root = sys.argv[1]
drive_root_id = sys.argv[2]

def run_gdrive(args):
    delay = 3
    for attempt in range(6):
        p = subprocess.run(["gdrive"] + args, capture_output=True, text=True)
        if p.returncode == 0:
            return p.stdout
        err = p.stderr.strip()
        if ("RATE_LIMIT_EXCEEDED" in err or "rateLimitExceeded" in err or "429" in err) and attempt < 5:
            print(f"[RETRY {attempt+1}] Rate limit hit; waiting {delay}s...", file=sys.stderr)
            time.sleep(delay)
            delay = min(delay * 2, 30)
            continue
        raise RuntimeError(f"gdrive {' '.join(args)} failed: {err}")

ls_cache = {}

def list_folder(folder_id, force=False):
    if not force and folder_id in ls_cache:
        return ls_cache[folder_id]
    out = run_gdrive(["readonly", "ls", folder_id, "--max", "0", "--json"])
    items = json.loads(out)
    items = items if isinstance(items, list) else items.get("files", [])
    ls_cache[folder_id] = items
    return items

def ensure_folder(parent_id, name):
    for it in list_folder(parent_id):
        if it.get("name") == name and it.get("mimeType") == "application/vnd.google-apps.folder":
            return it["id"]
    run_gdrive(["mutate", "mkdir", name, "--parent", parent_id])
    for it in list_folder(parent_id, force=True):
        if it.get("name") == name and it.get("mimeType") == "application/vnd.google-apps.folder":
            print(f"[MKDIR] {name} ({it['id']})")
            return it["id"]
    raise RuntimeError(f"Could not find created folder {name}")

uploaded = 0
updated = 0

for dirpath, dirnames, filenames in os.walk(local_root):
    dirnames[:] = sorted([d for d in dirnames if not d.startswith(".")])
    rel_dir = os.path.relpath(dirpath, local_root)

    cur_drive_id = drive_root_id
    if rel_dir != ".":
        for part in rel_dir.split(os.sep):
            cur_drive_id = ensure_folder(cur_drive_id, part)

    existing = {
        it["name"]: it["id"]
        for it in list_folder(cur_drive_id)
        if it.get("mimeType") != "application/vnd.google-apps.folder"
    }

    for fname in sorted(filenames):
        if fname in (".DS_Store", ".localized") or fname.endswith(".bak"):
            continue
        fpath = os.path.join(dirpath, fname)
        rel_f = os.path.relpath(fpath, local_root)
        if fname in existing:
            run_gdrive(["mutate", "update", existing[fname], fpath])
            updated += 1
            print(f"[UPDATED] {rel_f} ({existing[fname]})")
        else:
            run_gdrive(["mutate", "upload", fpath, "--parent", cur_drive_id])
            uploaded += 1
            print(f"[UPLOADED] {rel_f}")

print(f"\nSYNC COMPLETE: {uploaded} uploaded, {updated} updated in Drive folder {drive_root_id}")
PY
