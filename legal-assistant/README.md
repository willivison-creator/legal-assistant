# Legal Assistant Plugin (`v3.5.0`)

Consolidated Antigravity plugin dedicated to Will Ivison's Mississippi Attorney General Civil Litigation Defense practice. *(Chancery probate work for `#IVISON ESTATE#` is strictly separated into the standalone `ivison-estate` plugin.)*

## Plugin Layout

```text
~/.gemini/config/plugins/legal-assistant/
├── plugin.json                        # Manifest (v3.5.0, logo, suggested prompts)
├── mcp_config.json                    # Bundled free CourtListener / RECAP MCP registration
├── README.md                          # User-facing reference & standards
├── assets/logo.png                    # 512x512 alpha-transparent scales-and-nib emblem
├── mcp/
│   └── courtlistener_mcp.py           # Zero-dependency stdio MCP (CourtListener API v4 + RECAP)
├── rules/AGENTS.md                    # Global legal defense rules, ethics firewall & Rule 7 tables
├── references/
│   ├── drive-registry.md              # Verified Drive IDs, Short-Bracket Key & Dual-Location layout
│   ├── repository-roadmap.md          # Full bank-by-bank agent roadmap + 12 zero-overlap AI KB PDFs
│   ├── issue-catalog.md               # 25-category Issue-to-Resource Catalog + 12 AI KB page maps
│   └── bank-catalog.json              # Full 328-file content-verified structured database
├── scripts/
│   ├── lookup_bank_resources.py       # <50ms CLI issue/motion/KB-page router over all 328 bank files
│   ├── init_case_folder.sh            # Standardized 6-subfolder AG CIVIL_ONGOING CASES initializer
│   ├── prep_legal_file.sh             # macOS textutil .docx converter + PDFKit OCR/chunking check
│   ├── extract_depo_quotes.py         # Deterministic .txt transcript Pg:Ln verbatim Q&A extractor
│   └── sync_plugin_to_drive.sh        # Idempotent Drive mirror (1TZbfzLpGuYlFgcjg2s3On06Y-hUMFGvF)
└── skills/
    ├── msj-brief-writer/SKILL.md      # Universal MSJ & MSJ Reply Engine (Century 12pt, 35p cap)
    ├── brief-writer/SKILL.md          # Motions (12(b), 12(c), MIL, Daubert, Rule 37), Oppositions & Answers
    ├── legal-writing-editor/SKILL.md  # Tiered legal editor (Full Audit, Filing-Eve, Surgical Polish)
    ├── deposition-workflow/SKILL.md   # Summaries, 10-factor comparators, Outlines, Q&A & Confidentiality
    ├── westlaw-research-memo/SKILL.md # Westlaw scratchpad → N/N verified Research Bank Google Doc
    ├── case-analysis-and-discovery/SKILL.md # Case evals, Discovery, Rule 37, Damages, Counsel & Chambers Comms
    ├── settlement-agreement/SKILL.md  # 20-section form + 9 optional clauses + MS Notary block
    ├── trial-prep/SKILL.md            # Lean Rutter binders, Pretrial Orders, JMOL, Jury Inst, Dual Openings
    └── legal-folder-organizer/SKILL.md
```

## Bundled Free CourtListener / RECAP MCP (`courtlistener`)

Exposes 5 read-only tools backed by the Free Law Project's CourtListener REST API v4:
- `courtlistener_search_opinions` (presets: `scotus`, `ca5`, `mssd`, `msnd`, `miss`, `missctapp`, `ms_federal`, `ms_all`)
- `courtlistener_verify_citations` (mandatory anti-hallucination citation lookup)
- `courtlistener_get_opinion` (full opinion text for verbatim quote & statute verification)
- `courtlistener_search_dockets` (live RECAP/PACER federal docket search)
- `courtlistener_get_docket_entries` (docket entries + free RECAP PDF links)

**One-time free token setup (local only — never synced to Drive):**
```bash
printf '%s\n' 'YOUR_TOKEN_HERE' > ~/.gemini/config/courtlistener_token && chmod 600 ~/.gemini/config/courtlistener_token
```

## Governing Standards (`v3.5.0`)

* **AG-vs-Personal Ethics Firewall**: Never use AG titles, addresses, phone numbers, or the `Gemini_LegalAssistant Master Index` on `#IVISON ESTATE#` or personal matters.
* **Anti-Hallucination, CourtListener & Raw-Source Verification**: Ground all claims in provided files, Westlaw scratchpads, and `Gemini_LegalAssistant`. Verify non-scratchpad case citations and quotes via `courtlistener` (and pause for authorization before external research, tagging `[EXTERNAL RESEARCH - VERIFY CONTEXT AND GOOD LAW]`). Never quote statutes from memory or quote depositions from a summary without checking the raw transcript. Zero footnotes unless explicitly retained by user.
* **Canonical Citations (Period Outside Parentheses)**: `(Smith dep., 17:18-18:2).` | `([12] at p. 2).` | `(Termination Notice, at pp. 1-2).` | `(Ex. A, at pp. 3-8).`
* **Typography**: **Century 12pt** for federal court briefs; **Times New Roman 12pt** for settlement agreements, deposition summaries, memos, and courtroom handouts (with Rule 7 fixed `6.5"` precision tables).
* **Drive Mirror**: Mirrored to `Gemini_LegalAssistant/Antigravity Plugin - legal-assistant/` (`1TZbfzLpGuYlFgcjg2s3On06Y-hUMFGvF`).
