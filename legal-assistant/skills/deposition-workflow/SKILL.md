---
name: deposition-workflow
description: >-
  Summarize deposition transcripts (Standard or Advanced), run multi-deposition
  comparative analyses, evaluate 10-factor Fifth Circuit comparators, extract
  deterministic verbatim Q&A ranges, draft deposition outlines/prep memos, and
  generate confidentiality designation charts in AG CIVIL_ONGOING CASES folders.
---

# Deposition Processing, Summary, Outline, Q&A & Confidentiality Workflow

See [`references/repository-roadmap.md`](../../references/repository-roadmap.md) (`Practical Guide - Depositions, Discovery, Evidence, Experts`, `Standard Docs - Discovery and Depositions`, and `Standard Forms Bank > Discovery Forms`).

## 1. Per-Case Filing Structure (`AG CIVIL_ONGOING CASES`) & Deduplication

All transcripts and completed summaries live directly inside each case's folder under **`AG CIVIL_ONGOING CASES`** (`12VxKNpz6dxKcnqTSASEjR5AmCqFudHaL`):
* **Input Transcripts**: `AG CIVIL_ONGOING CASES/<Case Name>/Depositions/` (preferring `.txt` / Google Doc transcripts over scanned PDFs).
* **Output Summaries & Outlines**: **`AG CIVIL_ONGOING CASES/<Case Name>/Depositions/Deposition Summaries/`** (create via `gdrive mutate mkdir` if absent).
* **Mandatory Naming & Deduplication Check**: Name individual summaries `[Short Case Name]_[Deponent Name]_Depo Summary` (no bracketed `[Deposition Summary]` prefix) and master compendiums `[Short Case Name]_ALL DEPO SUMMARIES`. Check `Depositions/Deposition Summaries/` via `gdrive readonly ls` first and update in place rather than duplicating.

## 2. Intake, Ecosystem Pre-Read, Citations & Granularity Guardrails

1. **Full Case-Folder Ecosystem Pre-Read & Posture Lock (Context Is Not Evidence)**: Before summarizing any transcript, read the active case's `ECF Filings & Orders/`, `Discovery/`, pending motions, and (at trial stage) `Trial Prep/` (pretrial orders, motions in limine, proposed jury instructions) to lock every summary to the **active procedural posture (MSJ vs. Trial)**, filter out dismissed parties/claims, distinguish **primary pleaded claims** from **contingent/unpled issues** (flagging issues admissible only if a pending motion or MIL is denied), and include clickable Drive links to the raw transcript and exhibit bundle in the Header. **Never** cite attorney-authored Case Summaries, Complaints, or comparator tables as deposition evidence.
2. **Local Prep & Batching**: For local `.pdf`/`.docx` transcripts, run `~/.gemini/config/plugins/legal-assistant/scripts/prep_legal_file.sh "<file>" "<scratch/out.txt>"`. For batches of **5+ depositions**, run a **2-stage parallel subagent pipeline** (Stage 1: parallel per-witness summaries; Stage 2: master compendium & cross-witness comparative synthesis). Deliver complete summaries end-to-end into Google Docs/files without mid-summary `"Type YES or CONTINUE"` pauses.
3. **Persistent Canonical Citation Lock**:
   * Cite depositions in prose as `(Smith dep., 54:2-55:12).` (period **outside** parentheses, zero footnotes); retain exact `Pg:Ln` citations across **all follow-up queries** in the session.
   * In chronological tables where `Pg:Ln` occupies Column 1, omit redundant `(Smith dep., Pg:Ln).` repeats inside the Summary column (keeping concise cross-witness references crisp where helpful).
4. **True Page-by-Page 3-Column Granularity (Zero Skipped Pages / Zero Mega-Rows)**:
   * Default to a **3-column sequential page-by-page table** (`Page : Line | Specific Page Topic (5–8 words) | Detailed Testimony, Key Admissions & Verbatim Quotes`) covering **every transcript page sequentially** (`1:1–1:25`, `2:1–2:25`, etc., or sub-page topic splits on dense/short transcripts ≤50 pages; strictly ban skipped pages and multi-page mega-rows).
   * Flag pivotal testimony inline with bold callouts (`**Crucial Impeachment Admission:**`, `**Key Admission:**`, `**Key Narrative:**`) and retain every **named individual** mentioned in testimony.

## 3. Workflow Modes

### Mode A: Advanced Deposition Summary (Default for MSJ / Trial Prep — 5-Section Architecture)
Run a 4-pass review (ecosystem posture read → sequential page-by-page read → cross-witness admissions/contradictions → examination extraction) structured into **five high-signal sections** forked by **Witness Alignment (`Adverse / Opposing Witness` vs. `Friendly / Defense Witness`)**:

1. **Section I — Header Metadata & Active Case-Posture Background**: Case Style, Cause No., Court, Witness Name/Role, Date/Time/Duration, Location, Court Reporter, Counsel Present, **clickable Drive links to the source transcript and exhibit bundle**, and a concise background anchored to active surviving claims, dismissed parties/claims, and primary vs. contingent procedural posture.
2. **Section II — Chronological Page-by-Page Deposition Summary Table**: Sequential 3-column table (`Page : Line | Specific Page Topic | Detailed Testimony, Key Admissions & Verbatim Quotes`) per § 2.4 — zero skipped pages, zero mega-rows, with inline bold admission/impeachment callouts.
3. **Section III — Deposition Testimony Analysis**:
   * **A. Key Topics Summary Table (Alphabetical)**: 3 columns (`Topic | Pg:Ln | Summary`).
   * **B. Factual Assertions Catalog**: Categorize material assertions with **Rule 56(c)(4) / FRE 602** competency, personal-knowledge, speculation, and hearsay flags. *(Include a multi-factor Fifth Circuit comparator table — Job Title, Duties/Qualifications, Supervisory Scope, Supervisors/Chain of Command, Ultimate Decision Maker, Division/Unit, Disciplinary History, Nearly Identical Misconduct, Time Frame, and Employer Knowledge — **only** when comparators are at issue in the case.)*
   * **C. Key Admissions & Impeachment Matrix (Forked by Witness Alignment)**:
     * *Adverse / Opposing Witness*: `(1) Favorable Defense Admissions (Verbatim Quotes & Concessions)` and `(2) Adverse Statements, Contradictions & Alternative Explanations` — **immediately pairing each adverse claim inline with `*Defense Rebuttal/Impeachment:*` citing contradicting witnesses' `Pg:Ln` and exhibits**.
     * *Friendly / Defense Witness*: `(1) Favorable Defense Testimony & Verbatim Quotes` and `(2) Potential Cross-Examination Areas by Opposing Counsel & Witness Preparation`.
   * **D. Facts Supporting the Defense Case**: Numbered defense facts mapped directly to active claim elements, immunities, or damages/mitigation defenses.
   * **E. Chronological Timeline Table & Key Event Analysis**: `Date/Time | Event | Pg:Ln` separating definite vs. relative dates, timeline gaps, and turning points.
4. **Section IV — Dual Deposition Exhibits Summary Tables**:
   * **Table 1 (Exhibits Introduced)**: `Exhibit No. | Description & Bates | Pages Discussed | Importance to Defense`.
   * **Table 2 (Witness Testimony & Concessions Regarding Exhibits)**: `Exhibit No. | Document Type | Witness Testimony | Source (Pg:Ln) | Litigation / Trial Relevance` (plus any unproduced ESI/records mentioned by the witness).
5. **Section V — Litigation / Trial Examination & Preparation Guide (Forked by Alignment & Stage)**:
   * *Adverse / Opposing Witness*: **A.** Key Takeaways & Major Concessions by Claim/Element; **B.** Modular Cross-Examination & Impeachment Traps (step-by-step closed-ended modules pairing pleading paragraphs + exhibit numbers + exact `Pg:Ln`); **C.** Anticipating Opposing Direct Examination & Evidentiary Objections (`FRE 401/403`, `602`, `801/802/805`, and pending dispositive/MIL/Pretrial Order objections).
   * *Friendly / Defense Witness*: **A.** Direct Examination Outline for Defense Counsel; **B.** Preparing the Witness for Opposing Cross-Examination.
   * *(At pre-MSJ stage, include dispositive Rule 56 element lock-ins alongside examination modules; verify all verbatim quotes and `Pg:Ln` against the raw transcript.)*

### Mode B: Standard Deposition Summary (Compact 1:10 Ratio)
~1 summary page per 10 transcript pages: Header (with source links), 3-column Chronological Table (`Pg:Ln | Topic | Testimony`), Alphabetical Key Topics Table, and Key Testimony bullets with `(Witness dep., Pg:Ln).`.

### Mode C: Master Compendium (`ALL DEPO SUMMARIES`) & Multi-Deposition Comparative Analysis
Synthesize 2+ witnesses into **`[Short Case Name]_ALL DEPO SUMMARIES`** as a case-wide examination playbook containing:
1. **Executive Case Posture & Surviving Issues**: Active claims/defenses, dismissed parties/counts, and primary pleaded vs. contingent/MIL-gated issues.
2. **Master Deponent Directory Table**: `# | Deponent Name | Role / Title | Depo Date & Page Count | Individual Summary Google Doc Link | Source Transcript & Exhibits Link`.
3. **Prior Court Order / Open Judicial Inquiry Matrix** *(whenever a prior Order—e.g., an Order denying MSJ or Rule 12(b)(6)—flags open factual questions)*: Extract each judicial inquiry verbatim and map the exact witness `Pg:Ln` and exhibit (`Ex. X / D-Y`) answering it.
4. **Consolidated Witness-by-Witness Examination Playbook & Cross-Witness Comparison**: Per-witness core Cross concessions (adverse witnesses) or Direct points (friendly witnesses), plus cross-witness Undisputed Facts, Contradictions/Impeachment, Timeline Discrepancies, and Evidence/Knowledge Gaps.
5. **Master Deposition Exhibit ↔ Pretrial Order Exhibit (`D-#` / `P-#`) Cross-Reference Table** *(when Pretrial Order exhibit numbers exist)*.
6. **Proactive Non-Deposed Witness Gap Check** *(at trial stage)*: Cross-check the Pretrial Order witness list against deposed witnesses and proactively offer clean examination/prep outlines for any **non-deposed trial witnesses** built from existing depositions and exhibits.

### Mode D: Deposition Outline & Witness Prep
Adapt outline modules dynamically to the active case's causes of action, immunities, and witness role (`fact/party witness`, `Rule 30(b)(6) corporate representative`, or `expert witness`):
1. **Closed-Ended Lock-In Discipline**: Draft tight, leading/closed-ended questions that pin down admissions and facts — **ban** open-ended `"Why did you..."` questions and telegraphing `"gotcha"` framing.
2. **Claim- & Element-Locking Sequence**: Lock in every discrete challenged act, date, participant, notice/exhaustion boundary, and FRE 602 / Rule 56(c)(4) personal-knowledge limit early. *(Where comparators are at issue, frame comparator questions around objective job functions, duties, supervisory scope, and decision-makers — not just person names — and close with an exhaustive comparator catch-all.)*
3. **Exhibit Culling Budget (`<30` Core Exhibits)**: Keep active exhibit lists lean (`<30` exhibits, including the Complaint and discovery responses); stage multi-batch document reviews without bloating the exhibit list.
4. **11th-Hour Production Triage**: If opposing counsel dumps late documents on deposition eve, triage only material exhibits and include a verbatim **FRCP 30 record reservation** preserving the right to reconvene.
5. **Expert Witness Sub-Mode (Damages, Medical, Technical, or Liability)**: Audit methodology, data completeness, and assumptions under amended FRE 702 / *Daubert*. For economic/damages experts, reconcile 100% of pages of underlying financial/payroll/tax PDFs (zero silent truncation or extrapolated averages), isolate guaranteed base pay vs. variable/differential pay and one-time leave payouts, reconcile non-cash accounting deductions against cash interim earnings, test work-life/tenure assumptions against actual agency retention/market data, and include an anticipated-pushback impeachment sheet.
6. **Rule 30(b)(6) & Non-Deposed Trial Witness Prep**: Explicitly exclude attorney-client privileged materials and work product from 30(b)(6) prep packets; build Rule 7 clean prep outlines for non-deposed trial witnesses from existing Drive depositions and exhibits (zero Drive URLs in courtroom handouts).

### Mode E: Deterministic Verbatim Q&A Extraction
When asked to pull verbatim `Q.`/`A.` testimony for specific `Pg:Ln` ranges or all citations in a brief, **always run the deterministic script** rather than extracting ranges by LLM memory — and **never** generate unsolicited Canvas charts or diagrams:
```bash
python3 ~/.gemini/config/plugins/legal-assistant/scripts/extract_depo_quotes.py "<transcript.txt>" "<ranges>" -o "<out.md>"
# Or directly from a brief:
python3 ~/.gemini/config/plugins/legal-assistant/scripts/extract_depo_quotes.py "<transcript.txt>" --from-brief "<brief.txt>" --witness "<Surname>" -o "<out.md>"
```

### Mode F: Protective Order Confidentiality Designation Chart
When auditing a transcript for confidentiality designations under an Agreed Protective Order, produce a clean plain-text `Pg:Ln | Basis / Category | Recommended Designation` chart flagging on-record designations, non-party personnel/internal-affairs records, sensitive medical/personal data, and protected agency investigative methods.

## 4. Deliverable Creation & Typography

Apply **`AGENTS.md` § 4 Rule 7 Precision Table Formatting**:
* For **`.docx` exports**: use fixed `6.5"` (`9360` dxa) table XML (`autofit = False`, `w:tblLayout w:type="fixed"`, `w:tblHeader`, `w:cantSplit`, `0.5pt` `#000000` borders, distinct light header tints, Times New Roman `10pt/11pt` dense & `11pt/12pt` light).
* For **native Google Docs imports**: save directly into `AG CIVIL_ONGOING CASES/<Case Name>/Depositions/Deposition Summaries/` using `--auto-fit-tables` (do not mix fixed `.docx` XML instructions with native Docs import):
```bash
gdocs mutate import-md "<summary.md>" \
  --title "<ShortCase>_<Deponent>_Depo Summary" \
  --folder "<CASE_DEPO_SUMMARIES_FOLDER_ID>" \
  --pageless=false \
  --auto-fit-tables
gdocs mutate format-named-styles "<NEW_DOC_ID>" \
  --style-type NORMAL_TEXT \
  --font-family "Times New Roman" \
  --text-color "#000000"
```
Return the clickable link via `gdocs readonly get-url`.
