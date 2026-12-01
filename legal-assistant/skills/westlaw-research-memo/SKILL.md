---
name: westlaw-research-memo
description: >-
  Synthesize Westlaw scratchpads, case law dumps, PDFs, or Word docs into an
  N/N-verified, CourtListener-checked Bluebook legal research memo saved as a
  Google Doc in Research Bank and logged in the Master Index Doc and Sheet.
---

# Westlaw Research & Legal Memorandum Workflow

See [`references/drive-registry.md`](../../references/drive-registry.md) for verified Drive IDs, and run `~/.gemini/config/plugins/legal-assistant/scripts/lookup_bank_resources.py --issue "<topic>"` (plus [`references/issue-catalog.md`](../../references/issue-catalog.md)) to cross-check existing memos in `Research Bank`, precedent briefs/orders in `Brief Bank`, and exact treatise page ranges in `AI Knowledge Base`.

## 1. Multi-Source Intake & Scratchpad Preservation

1. **Locate Sources**:
   * Active scratchpads: `Westlaw Research Scratchpad` (`1iD9qyyk8XhgCDaT0s-MQzbAMoXzsH2BPbA0L9I_2rnA`), `Scratchpad 02` (`1dkLEO5MANE8dP7WVzEBF0odg9qk7SceMn7hmL130EX8`), or dated scratchpads via `gdrive readonly search --name-contains "Scratchpad"`.
   * Local/uploaded files (`.docx`, `.pdf`, `.rtf`): Run `~/.gemini/config/plugins/legal-assistant/scripts/prep_legal_file.sh "<file>" "<scratch/out.txt>"` first.
   * **Existing Repository Research**: Check `Research Bank` (`Westlaw Research`, `Federal Law`, `Mississippi Law`, `Guidance`, `CLE Materials`) so new memos build on prior AG research (and support **Update-in-Place** when expanding an existing memo).
2. **Non-Destructive Rule**: Never clear, wipe, or overwrite any research scratchpad unless explicitly instructed.

## 2. Context-Safe Extraction & Mandatory `N/N` Case Inventory

1. Export large scratchpads to disk (`gdocs readonly export <DOC_ID> --format txt -o <scratch_path>`). Never print >5–10 KB to stdout.
2. **Pre-Draft Case Inventory & 100% Coverage Audit (`N/N`)**: Before drafting prose, scan the entire scratchpad/packet (using chunked reads or parallel `invoke_subagent` workers for dumps >50 KB) and enumerate **every single case, statute, and regulation** present (`Total Sources Found = N`). Do **not** skip unread batches or drop authorities silently — assert `N/N` sources are briefed in the memo before saving.
3. **Bluebook Mini Case Briefs**: Extract for every verified authority:
   * Full Bluebook Citation (court, year, pinpoint pages)
   * Facts & Procedural Posture
   * Legal Issue(s), Holding & Rationale
   * Key Verbatim Quotes (prioritize exact judicial text & block quotes)
   * Defense Application (Fifth Circuit / Mississippi federal & state courts)

## 3. Drafting, Verification & Hierarchy Standards

* **CourtListener & Anti-Hallucination Gate**:
  * Cite strictly verified authorities from the scratchpad/packet and `Gemini_LegalAssistant`. **Never quote statutory or regulatory text from memory.**
  * Whenever referencing or checking *any* case authority not pasted in full inside the active scratchpad, run **`courtlistener_verify_citations`** and **`courtlistener_get_opinion`** to confirm citation validity, holding, and verbatim quote accuracy before drafting.
  * If an issue requires external research outside provided files/repository, **pause and obtain explicit user authorization first**; append `[EXTERNAL RESEARCH - VERIFY CONTEXT AND GOOD LAW]` immediately after every externally sourced in-text citation. Zero footnotes.
* **Precedential Hierarchy & Quotations**: Organize authorities strictly by weight (**U.S. Supreme Court → Fifth Circuit Published → Fifth Circuit Unpublished → S.D./N.D. Miss. / Miss. Supreme Court → Persuasive**); prioritize **direct verbatim quotations**, block quotes for governing standards/statutes, and string citations showing consensus.
* **Depth**: Relax the 20-word sentence limit for exhaustive analytical depth.
* **Required Memo Structure**:
  1. Header Block (Topic, Jurisdiction, Date, **Sources Reviewed: `N/N` Verified**)
  2. Executive Summary & Bottom-Line Conclusions
  3. Governing Legal Standards (verbatim statutory/judicial text)
  4. Synthesized Legal Analysis by Issue
  5. Complete Bluebook Mini Case Briefs (`N/N` coverage — zero omitted scratchpad cases)
  6. Strategic Practice Checklist, Defense Takeaways & **Recommended Westlaw Terms & Connectors Search Strings** (for follow-up research gaps)

## 4. Mandatory Google Doc Creation, Typography & Master Index Sync

**Never stop at a chat summary.** Always deliver a formatted Google Doc (or update an existing memo in place when expanding a prior topic):

1. **Title (Option A Short-Bracket Standard)**:
   * Case-specific memo: `[MEMO] <Last Name> v. <Agency> - Short Descriptive Title`
   * General topic memo: `[MEMO] Short Descriptive Title`
2. **Target Folder**: `11NW6DSZaYP9K8WfMS444TRnsxpSFMejM` (*Research Bank > Westlaw Research*)
3. **Atomic Import & Formatting**:
   ```bash
   gdocs mutate import-md "<memo.md>" \
     --title "[MEMO] Case Name - Short Title" \
     --folder "11NW6DSZaYP9K8WfMS444TRnsxpSFMejM" \
     --pageless=false \
     --auto-fit-tables
   gdocs mutate format-named-styles "<NEW_DOC_ID>" \
     --style-type NORMAL_TEXT \
     --font-family "Times New Roman" \
     --font-size 12 \
     --text-color "#000000"
   ```
4. **Automatic Dual-Location Shortcut & Master Index Sync**:
   * **Case Folder Shortcut (Mandatory for Case-Specific Memos)**: Run `~/.gemini/config/plugins/legal-assistant/scripts/init_case_folder.sh "<Last Name> v. <Agency>"` and create a Google Drive Shortcut inside that case's `Research & Memos/` subfolder (`gdrive mutate create-shortcut "<NEW_DOC_ID>" "<CASE_RESEARCH_FOLDER_ID>"`).
   * Log the memo in Master Index Doc (`1A4UrpZtCQWkEQsbSvNE41lV9M9l0wUz8bZv7WsnBcQM`) via `gdocs` (zero AI meta-commentary).
   * Append the matching 8-column row to Master Index Sheet (`1zlm6cHw6QAx_XqIrjV3GsRjDJFN_ru48Fv1zAJHtdCo`, `Sheet1!A1`) via `gsheets mutate append` (escaping literal commas with `\,`).
5. **Delivery**: Provide a concise chat summary confirming `N/N` source coverage with clickable hyperlinks (`gdocs readonly get-url` / `gdrive readonly url`).
