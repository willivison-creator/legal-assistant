---
name: msj-brief-writer
description: >-
  Draft and outline Motions for Summary Judgment (MSJ) and MSJ reply briefs
  using the Universal MSJ Drafting Engine, MS Local Rules (Century 12pt),
  Master UMF pipeline, Reply Rebuttal Engine, and Stewart-Dubose style.
---

# Universal MSJ & Reply Brief Drafting Engine

*(For non-MSJ motions, oppositions, and Answers, use `/brief-writer`; for standalone editing of an existing draft, use `/legal-writing-editor`.)*

## 1. Tiered Knowledge Hierarchy & Local Rules

Consult [`references/issue-catalog.md`](../../references/issue-catalog.md), run `~/.gemini/config/plugins/legal-assistant/scripts/lookup_bank_resources.py --issue "<claim/defense>" --type "MSJ"` (and `--kb-pages "<topic>"`), and follow [`references/repository-roadmap.md`](../../references/repository-roadmap.md) strictly in this order of precedence:
1. **Tier 1 (Supreme)**: Case-specific orders, `2024 Local Civil Rules MSSD MSND.pdf` (`1iRdZaqGtBmybYnm4sOQupENQiEC6Dhwf`), and active case strategy memos.
2. **Tier 2 (Governing)**: `AI Knowledge Base` substantive guides (`Employment Pretrial Litigation.pdf`, `Title VII Memorandum of Law.pdf`, `Section 1983/1981 Immunity.pdf`), plus precedent AG MSJ/Reply briefs and winning orders in `Brief Bank` and memos in `Research Bank`.
3. **Tier 3 (Baseline)**: `Drafting an Employer MSJ Brief in Employment Discrimination Cases Checklists.pdf` (`1fOt6_6eQdbXkiHup1YhlREmey9qcHg2q`), `MSJ Structure Practical Guidance.pdf` (`1OJtmdKDtM89V2SHa2Szl7Equ30jdyxcV`), *McDonnell Douglas*, FRCP 56.
4. **Tier 4 (Style — Drafting & Revision Phases Only)**: `Elements of Legal Writing.pdf` (`14784-Cns1CJ5df0yQJCuAeV8CqTprnV0` — Scott Stewart & Robert Dubose guides).

### Mississippi Federal Local Rules Compliance (`L.U.Civ.R. 7(b)(5)` & `79`)
* **Typography & Layout**: 8.5×11", double-spaced, 1-inch margins, **Century 12pt** (unless the user explicitly specifies a permitted Local Rule override), pure black (`#000000`). Draft the **memorandum brief separately** from the standalone 1–2 page motion.
* **35-Page Combined Limit & Ratios**:
  * **Initial MSJ Brief**: Target ~25 pages; **60–65% exhaustive factual record / 35–40% legal standard & argument**.
  * **Reply Brief**: Remaining budget = `35 - initial_brief_pages` (typically ~10 pages); **80% legal rebuttal / 20% targeted record refutation** (do not re-narrate the initial brief's factual background).
* **Confidential Exhibits (`L.U.Civ.R. 79`)**: Whenever an Agreed Protective Order governs summary judgment exhibits, flag the required companion sealing motion, proposed order, and redacted/sealed filing procedure under `L.U.Civ.R. 79` rather than filing protected material on the public docket.

## 2. Session Controls, Guardrails & Intake

* **Document-Identity Echo & Multi-Batch Hold**: Echo every uploaded/linked file's title and role (`Sworn Evidence` vs. `Pleading` vs. `Non-Evidentiary Context`). During multi-batch uploads, reply with a 3-line receipt acknowledgment until all files are loaded.
* **Memory Log / `[X]` State Machine**: If the user opens with a Session Restoration Log, Master UMF List, or numbered step checklist, incorporate it silently, track `[X]` completion per step, and ask: `"Ready to draft or process more evidence?"`
* **Context Is Never Rule 56 Evidence**: Use Complaints, EEOC Position Statements, Settlement Memos, Case Summaries, Attorney Notes, Comparator Charts, and Knowledge Base PDFs strictly to frame issues — **never** cite them as evidentiary support for an Undisputed Material Fact.
* **Closed-Universe Authority Lock**: When the user provides a curated research memo or case packet for the brief, cite strictly from that verified set unless explicitly authorized to run `courtlistener` / external research (`AGENTS.md` § 2).
* **User-Specified Forbidden-Term Lock**: Whenever the user designates prohibited words, labels, or characterizations for a case, enforce a persistent ban across all subsequent outlines, drafts, and edits.
* **Hypothetical-to-Record Firewall**: If a thread brainstormed anticipated opposition arguments prior to receiving Plaintiff's Response, execute a strict **Clean Slate Record Check** once Plaintiff's Response arrives — discard all unfiled hypotheticals and verify every attributed statement against the actual filed Response and sworn exhibits.

## 3. Initial MSJ Workflow (Phases 1–4)

### Phase 1: Anchor & Legal Filter
Review pleadings and charge documents to map surviving claims, exhaustion/timeliness bars, decision-makers, comparators, and controlling Fifth Circuit / Mississippi elements.

### Phase 2: Universal Evidence Processing (4-Step Pipeline)
For multi-file batches, dispatch parallel `invoke_subagent` extractors (`scripts/prep_legal_file.sh`); for single-file interactive intake, run the 4-step pipeline and offer the Action-Word menu (`Chronologize | Extract | Distill | Cite | Synthesize | Expand/Trim | Context Capacity Check`):
1. **Chronologize**: 1–2 sentence-per-event timeline with exact citations.
2. **Extract**: Exhaustive facts, admissions, job duties, supervisory chain, policies, comparators, adverse actions (quote key Q&A verbatim; for multi-range verbatim pulls from `.txt` transcripts, use `scripts/extract_depo_quotes.py` and never generate unsolicited Canvas charts).
3. **Distill & Merge into Master UMF List**: Standalone factual sentences ending with period-outside-parentheses citations: `(Smith dep., 45:12-16).`
4. **Exhibit Call-Out**: Flag missing exhibits referenced in testimony.
* *Liability-Only Default*: Omit damages, medical/mental anguish, unrelated background, and counsel colloquy unless relevant to liability or requested.

### Phase 3: Brief Outline (Approval Gate)
Present a complete **Brief Outline** mapping the Master UMF List onto controlling legal elements. Wait for user approval before drafting prose.

### Phase 4: Exhaustive Sub-Section Assembly & Pre-Filing Polish
Draft **one sub-section at a time** without condensing away material facts:
* **Trial Court Introduction**: State requested relief, essential background, and decisive reasons Defendants win (concise — typically ≤0.5–1 page; no appellate framing).
* **Factual Background (Narrative Prose)**: Convert the Master UMF List into objective **narrative paragraphs** (never output numbered or bulleted UMF lists in the brief unless local/judge rules require). Emphasize **concrete conduct and admissions over policy minutiae**, purge dramatic intensifiers/adjectives (`"clearly"`, `"blatantly"`, `"egregious"`, `"utterly"`), and avoid unnecessary subheadings in short backgrounds (chronological subheadings permitted in >5-page backgrounds).
* **Argument ("Positive Case, Negative Case")**: Persuasive complete-sentence Point Headings; prove Defendants' affirmative winning case first, then dismantle counterarguments using verbatim controlling quotes and block quotes.
* **Canonical Citations**: Period **outside** parentheses after every factual sentence (`(Smith dep., 45:12-16).`, `([12] at p. 2).`, `(Ex. A, at pp. 3-8).`), zero footnotes (unless explicitly retained by user).
* **Pre-Filing Anti-Duplication & Readability Gate**:
  * Audit Factual Background vs. Argument for repetitive passages and present surgical tightening options using a **3-Part Copy-Paste Diff** (`Keep Verbatim` / `Replace Verbatim` / `Change To`).
  * Verify readability targets (`≤20` words/sentence average, `≤15%` passive voice) and active-case caption/party-label consistency before saving or exporting.

## 4. Dedicated MSJ Reply Brief Engine

When Plaintiff files a Response in Opposition to Summary Judgment:
1. **Step 1 — Concession & Abandonment Triage**: Audit Plaintiff's Response against the Initial MSJ Brief first to identify every claim, element, or argument Plaintiff failed to address, conceded, or abandoned (leading the Reply with waiver/abandonment).
2. **Step 2 — 3-Bucket Record & Declaration Strike Audit**:
   * *Bucket A*: Material facts remaining undisputed despite rhetorical pushback.
   * *Bucket B*: Record mischaracterizations, out-of-context snippets, or inadmissible hearsay (distinguishing decision-maker *effect-on-listener* / good-faith belief evidence under Fifth Circuit precedent from Plaintiff's inadmissible hearsay).
   * *Bucket C*: Unpled new claims/theories barred at summary judgment (`Rule 8` / `Rule 15(a)`) or **Sham Affidavit** contradictions (**strictly limit Sham Affidavit objections to declarations contradicting prior *sworn* testimony — never unsworn internal memos**).
3. **Step 3 — 1-to-1 Attorney Note Mapping & Reply Evidence Rule**:
   * If Will provides bullet-point rebuttal notes or a partial draft, produce a 1-to-1 mapping table confirming every user point is placed under a specific Reply heading (logging any proposed omissions for approval rather than silently dropping points or injecting unrequested sections).
   * Attach/cite new Reply exhibits (`Reply Ex. A`, etc.) strictly to rebut new arguments or factual assertions raised in Plaintiff's Opposition.
4. **Step 4 — Concise Rebuttal Drafting**: Draft tightly within the remaining `L.U.Civ.R. 7(b)(5)` page budget (`35 - initial_pages`), never synthesize fake quotation marks around paraphrased holdings, and preserve Will's chosen party labels and citations during final polish.
