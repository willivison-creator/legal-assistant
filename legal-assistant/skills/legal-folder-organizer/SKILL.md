---
name: legal-folder-organizer
description: >-
  Audit, standardize, deduplicate, and index files across Gemini_LegalAssistant
  on Google Drive with exhaustive pagination/count reconciliation, Master Index
  Doc/Sheet freshness checks, and Drive plugin mirror sync.
---

# Legal Folder Organizer & Repository Management Workflow

Use `gdrive`, `gdocs`, and `gsheets` to maintain Will Ivison's **`Gemini_LegalAssistant`** repository (`1cJU3OdwJH1AzMyjzi_kuyR8OQ5q45wNM`). Canonical Drive IDs live in [`references/drive-registry.md`](../../references/drive-registry.md), and the full bank-by-bank agent roadmap lives in [`references/repository-roadmap.md`](../../references/repository-roadmap.md).

> **Strict Domain Segregation**: Never scan, rename, or catalog `#IVISON ESTATE# final accounting matters` (`1bOvYdviKLtBTz5ZNNKHv5dHajN3H5ABn`) or personal Drive folders inside `Gemini_LegalAssistant` or its Master Index. Route all Estate folder work exclusively to `/ivison-estate`.

## 1. Option A Short-Bracket Naming Taxonomy & Standardized Case Folders

Format all active Reference Bank files with **one short `[CODE]` tag** (storing detailed topic/issue tags in `bank-catalog.json` and the Master Index rather than stacking long brackets in filenames):
* **Case-Specific Bank Files**: `[CODE] Case Name - Short Title.ext` *(e.g., `[MSJ-RPLY] Bosarge v. MDPS - Reply ISO MSJ.pdf`, `[ORD] Fleming v. MDCPS - Order Granting MTD.pdf`)*
* **General / Non-Case Resources**: `[CODE] Short Title.ext` *(e.g., `[WRIT] Elements of Legal Writing.pdf`, `[GUIDE] Daubert Motion Checklist (Federal).pdf`)*
* **Master Abbreviation Codes** *(full table in [`references/drive-registry.md`](../../references/drive-registry.md) § 3)*: `[MTD]`, `[MTD-12c]`, `[12c]`, `[MSJ]`, `[PMSJ]`, `[OPP]` (`[MSJ-OPP]`, `[MIL-OPP]`, `[MTS-OPP]`, `[R37-OPP]`), `[RPLY]` (`[MSJ-RPLY]`, `[PMSJ-RPLY]`, `[MTD-RPLY]`, `[12c-RPLY]`, `[MIL-RPLY]`), `[MIL]`, `[DAUB]`, `[MTS]`, `[STAY]`, `[R37]`, `[APP]`, `[ANS]`, `[PLD]`, `[ORD]`, `[MEMO]`, `[GUIDE]`, `[CLE]`, `[RULES]`, `[WRIT]`, `[DISC]`, `[INT]`, `[RFP]`, `[RFA]`, `[30b6]`, `[GF]`, `[DEPO]`, `[FORM]`, `[CORP]`, `[SETTLE]`, `[DMG]`, `[JURY]`, `[PTO]`, `[TRIAL]`.
* **Standardized `AG CIVIL_ONGOING CASES` & Automatic Dual-Location Rule**:
  * Active case folders use `[Plaintiff Last Name] v. [Agency Initials]` with 6 uniform subfolders (`ECF Filings & Orders/`, `Discovery/`, `Depositions/`, `Research & Memos/`, `Drafts & Work Product/`, `Trial Prep/`), initialized via `~/.gemini/config/plugins/legal-assistant/scripts/init_case_folder.sh "<Last Name> v. <Agency>"`.
  * Whenever a case-specific file lives in a Reference Bank, ensure a Google Drive Shortcut (`gdrive mutate create-shortcut`) or copy exists in the matching subfolder of that case's `AG CIVIL_ONGOING CASES` folder.
* **Mandatory Naming & Alert Exclusions**:
  * *Deposition Summaries*: Name individual summaries `[Short Case Name]_[Deponent Name]_Depo Summary` and master compendiums `[Short Case Name]_ALL DEPO SUMMARIES` inside `AG CIVIL_ONGOING CASES/<Case Name>/Depositions/Deposition Summaries/`.
  * *Active Trial Exhibits & Bates Productions*: Preserve pre-marked courtroom exhibit and Bates prefixes untouched during active trial preparation.
  * *Plugin Mirror Folder*: Exclude `Antigravity Plugin - legal-assistant` (`1TZbfzLpGuYlFgcjg2s3On06Y-hUMFGvF`) from untagged-file alerts — its files must keep exact plugin paths (`SKILL.md`, `AGENTS.md`, `plugin.json`, `scripts/*`).

## 2. Audit, Deduplication & Index Sync Procedure

1. **Exhaustive Cloud-Only Scan & Count Reconciliation**:
   * Always run audits directly against Google Drive APIs (`gdrive readonly ls <FOLDER_ID> --max 0 --json` and `gdrive readonly count <FOLDER_ID>`) — **never** omit `--max 0` (which truncates folders >25–50 files) and **never** skip or abort a Drive audit because a local Mac filesystem is offline.
   * Verify **full pagination (`nextPageToken` exhausted)** and reconcile scanned item counts against `gdrive readonly count` per folder so zero files are silently truncated.
   * Skip the `AG CIVIL_ONGOING CASES` shortcut target (`12VxKNpz6dxKcnqTSASEjR5AmCqFudHaL`) unless explicitly auditing active cases, and never confuse intentional Google Drive shortcuts (`application/vnd.google-apps.shortcut`) with duplicate copies.
2. **Audit-First Guardrail**:
   * Present an executive summary of newly detected, untagged, misplaced, or true duplicate files (verified by size/content) with proposed bracketed titles and target folders.
   * **Wait for explicit user approval before running bulk renames, moves, or catalog overwrites.**
3. **Safe Deduplication**:
   * Upon approval, move verified duplicates into `Archive - Duplicate Files` (`1VRs1L2_FdrE_6BLP3eXI3UOHB68FqRUl`) via `gdrive mutate mv`. Never permanently delete files.
4. **Master Index Freshness, Hygiene & Dual Synchronization**:
   * Check the latest `Last Updated` date in Master Index Sheet (`1zlm6cHw6QAx_XqIrjV3GsRjDJFN_ru48Fv1zAJHtdCo`) and flag staleness if >14 days behind active Drive additions; verify target files exist before logging.
   * **Google Doc** (`1A4UrpZtCQWkEQsbSvNE41lV9M9l0wUz8bZv7WsnBcQM`): Maintain clean bank sections with valid Drive hyperlinks — **strip any top-banner AI meta-commentary or conversational status notes**.
   * **Google Sheet** (`1zlm6cHw6QAx_XqIrjV3GsRjDJFN_ru48Fv1zAJHtdCo`, tabs `Sheet1` and `Issue Routing`): Append new bank rows to `Sheet1` via `gsheets mutate append` matching all 8 columns (`Subfolder | Document Title | Document Type | Keywords / Legal Theories | Case Name | Summary | Drive Link | Last Updated`), escaping literal commas with `\,`, with rich content-derived summaries (never boilerplate `"filed in X"`), and keep `references/bank-catalog.json` + `references/issue-catalog.md` synchronized when reference bank items are added or archived.
5. **Plugin Mirror Sync**:
   * Whenever `~/.gemini/config/plugins/legal-assistant/` is modified, run `~/.gemini/config/plugins/legal-assistant/scripts/sync_plugin_to_drive.sh` to keep `Gemini_LegalAssistant/Antigravity Plugin - legal-assistant/` (`1TZbfzLpGuYlFgcjg2s3On06Y-hUMFGvF`) synchronized on Drive.
6. **Delivery**:
   * Return validated clickable links (`gdrive readonly url` / `gdocs readonly get-url`) for every modified file, folder, and catalog entry.
