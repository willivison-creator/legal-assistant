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

## 2. Intake, Citations & Granularity Guardrails

1. **Case Context (Not Evidence)**: Review `ECF filings/`, `Discovery/`, and exhibits for context before summarizing — **never** cite attorney-authored Case Summaries, Complaints, or comparator tables as deposition evidence.
2. **Local Prep & Batching**: For local `.pdf`/`.docx` transcripts, run `~/.gemini/config/plugins/legal-assistant/scripts/prep_legal_file.sh "<file>" "<scratch/out.txt>"`. For batches of **5+ depositions**, run a **2-stage parallel subagent pipeline** (Stage 1: parallel per-witness summaries; Stage 2: master compendium & cross-witness comparative synthesis). Deliver complete summaries end-to-end into Google Docs/files without mid-summary `"Type YES or CONTINUE"` pauses.
3. **Persistent Canonical Citation Lock**:
   * Cite depositions in prose as `(Smith dep., 54:2-55:12).` (period **outside** parentheses, zero footnotes); retain exact `Pg:Ln` citations across **all follow-up queries** in the session.
   * In chronological tables where `Pg:Ln` occupies Column 1, **do not** repeat redundant `(Smith dep., Pg:Ln).` tags inside the Summary column.
4. **Variable Row Granularity (Zero Mega-Rows)**:
   * **Short Depositions (≤50 pages)**: Use line-by-line topic delineation (`Page | Line(s) | Topic | Summary`) repeating page numbers as topics shift within a page.
   * **Long Depositions (>50 pages)**: Target **0.5 to 1.5 pages per row** (strictly ban 5–18 page mega-rows; compress only non-material counsel colloquy/redundancy). Retain every **named individual** mentioned in testimony.

## 3. Workflow Modes

### Mode A: Advanced Deposition Summary (Default for MSJ / Trial Prep)
Run a 4-pass review (full read → chronology → admissions/contradictions → extraction) covering:
1. **Header**: Case Name, Witness Name, Date & Duration, Counsel Present.
2. **Deponent & Case Background**: Role, employer, relevance, primary legal issues.
3. **Chronological Summary Table**: Variable granularity per § 2.4 (`Pg:Ln | Testimony` or `Page | Line(s) | Topic | Summary`), zero skipped testimony pages.
4. **Key Topics Summary Table (3-Column)**: `Topic` (alphabetical) | `Pg:Ln` (chronological) | `Testimony`.
5. **Key Admissions & Witness Credibility**: Favorable Admissions & Adverse Statements (verbatim quotes with `(Witness dep., Pg:Ln).`) + Credibility Assessment.
6. **Strategic Fact Analysis & Cause-of-Action Mapping**: Facts Supporting Defense; Facts Favoring Opposition (`Problematic Fact → Damage → Challenge Strategy`); Neutral Facts; Legal Elements Mapping.
7. **Timeline Table, Gaps & Turning Points**: `Date/Time | Event | Pg:Ln` separating definite vs. relative dates, timeline gaps, and turning points.
8. **Rule 56(c)(4) Competency, Personal Knowledge & Hearsay Triage**: Undisputed vs. Disputed vs. Opinion; Personal Knowledge vs. Hearsay vs. FRE 602 Limitations.
9. **Deposition Exhibits & Physical/Electronic Evidence Tables**: Exhibit No., Description, Type, Testimony, `Pg:Ln`, Relevance, plus unproduced ESI/records mentioned by witness.
10. **Fifth Circuit 10-Factor Comparator Analysis** *(whenever comparators are discussed)*: Job Title/Classification, Duties/Qualifications, Supervisory Scope, Supervisors/Chain of Command, Ultimate Decision Maker, Work Division/Unit, Disciplinary History, Nearly Identical Misconduct, Time Frame/Remoteness, and Employer's Knowledge.
11. **Key Takeaways & Final Quote/Citation Verification** against the raw transcript.

### Mode B: Standard Deposition Summary (Compact 1:10 Ratio)
~1 summary page per 10 transcript pages: Header, 3-column Chronological Table (`Pg:Ln | Category | Testimony`), Alphabetical Key Topics Table, and Key Testimony bullets with `(Witness dep., Pg:Ln).`.

### Mode C: Multi-Deposition Comparative Analysis
Compare 2+ witnesses across: Consistent Undisputed Facts, Contradictions/Impeachment, Timeline Discrepancies, Evidence/Knowledge Gaps, and Cross-Exam/MSJ Opportunities.

### Mode D: Deposition Outline & Witness Prep
1. **Closed-Ended Lock-In Discipline**: Draft tight, leading/closed-ended questions that pin down admissions and facts — **ban** open-ended `"Why did you..."` questions and telegraphing `"gotcha"` framing.
2. **Job-Function Comparators & FRE 602 Locks**: Frame comparator questions around **objective job functions, duties, supervisory scope, and decision-makers** (not just person names) so witnesses cannot evade; lock down lack of personal knowledge under FRE 602 / Rule 56(c)(4) and close with an exhaustive comparator catch-all (`"Are there any other employees..."`).
3. **Claim-Limiting & Exhaustion Sequence**: Lock in every discrete adverse action, date, protected activity, and charge/exhaustion boundary early.
4. **Exhibit Culling Budget (`<30` Core Exhibits)**: Keep active exhibit lists lean (`<30` exhibits, including the Complaint and discovery responses); stage multi-batch document reviews without bloating the exhibit list.
5. **11th-Hour Production Triage**: If opposing counsel dumps late documents on deposition eve, triage only material exhibits and include a verbatim **FRCP 30 record reservation** preserving the right to reconvene.
6. **Expert Economist / Damages Sub-Mode**: Reconcile 100% of pages of underlying payroll/tax PDFs (zero silent truncation or extrapolated averages); isolate **guaranteed base pay vs. variable/differential pay and one-time leave payouts**, reconcile **non-cash accounting deductions** against cash interim earnings, test expert work-life/tenure assumptions against actual agency retention/market data, and include an anticipated-pushback impeachment sheet.
7. **Rule 30(b)(6) & Non-Deposed Trial Witness Prep**: Explicitly exclude attorney-client privileged materials and work product from 30(b)(6) prep packets; build Rule 7 clean prep outlines for non-deposed trial witnesses from existing Drive depositions and exhibits (zero Drive URLs in courtroom handouts).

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
