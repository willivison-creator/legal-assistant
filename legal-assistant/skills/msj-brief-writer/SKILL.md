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
2. **Tier 2 (Governing)**: Claim-matched `AI Knowledge Base` substantive guides (e.g., `Section 1983/1981 Immunity.pdf`, `Employment Pretrial Litigation.pdf`, or `Title VII Memorandum of Law.pdf` as applicable to the pleaded causes of action), plus precedent AG MSJ/Reply briefs and winning orders in `Brief Bank` and memos in `Research Bank`.
3. **Tier 3 (Baseline)**: `MSJ Structure Practical Guidance.pdf` (`1OJtmdKDtM89V2SHa2Szl7Equ30jdyxcV`), FRCP 56, and claim-appropriate analytical checklists (using `Drafting an Employer MSJ Brief... Checklists.pdf` when litigating employment claims, or Qualified Immunity / constitutional / statutory frameworks pulled via `lookup_bank_resources.py` for non-employment claims).
4. **Tier 4 (Style — Drafting & Revision Phases Only)**: `Elements of Legal Writing.pdf` (`14784-Cns1CJ5df0yQJCuAeV8CqTprnV0` — Scott Stewart & Robert Dubose guides).

### Mississippi Federal Local Rules Compliance (`L.U.Civ.R. 7(b)(5)` & `79`)
* **Typography & Layout**: 8.5×11", double-spaced, 1-inch margins, **Century 12pt** (unless the user explicitly specifies a permitted Local Rule override), pure black (`#000000`). Draft the **memorandum brief separately** from the standalone 1–2 page motion.
* **35-Page Combined Limit & Ratios**:
  * **Initial MSJ Brief**: Target ~25 pages; **60–65% exhaustive factual record / 35–40% legal standard & argument**.
  * **Reply Brief**: Remaining budget = `35 - initial_brief_pages` (typically ~10 pages); **80% legal rebuttal / 20% targeted record refutation** (do not re-narrate the initial brief's factual background).
* **Confidential Exhibits (`L.U.Civ.R. 79`)**: Whenever an Agreed Protective Order governs summary judgment exhibits, flag the required companion sealing motion, proposed order, and redacted/sealed filing procedure under `L.U.Civ.R. 79` rather than filing protected material on the public docket.

## 2. Session Controls, Guardrails & Intake

* **Document-Identity Echo & Multi-Batch Hold**: Echo every uploaded/linked file's title and role (`Sworn Evidence` vs. `Pleading` vs. `Non-Evidentiary Context`). During multi-batch uploads, reply with a 3-line receipt acknowledgment until all files are loaded.
* **Proactive `[X]` Step-Gate State Machine**: Automatically generate and display a numbered `[ ]` / `[X]` Step-Gate Checklist at Phase 1 tailored to the active case's pleaded counts and defenses (e.g., `1. Pleadings & Governing Authority Intake → 2. Transcript Pass → 3. Exhibit Cross-Walk Ledger → 4. Master Brief Outline & Standard-of-Review Gate → 5. Draft Factual Background → 6..N. Draft One Dispositive Ground per Turn → N+1. Intro & Conclusion → N+2. Verbatim Consolidation Pass → N+3. Stewart–Dubose Style Pass → N+4. Anti-Duplication & Micro-Proofread Pass`), advancing strictly one `[X]` gate per turn. If the user supplies a Session Restoration Log, Master UMF List, or custom checklist, incorporate it silently, track `[X]` completion per step, and ask: `"Ready to draft or process more evidence?"`
* **Context Is Never Rule 56 Evidence**: Use Complaints, EEOC Position Statements, Settlement Memos, Case Summaries, Attorney Notes, Comparator Charts, and Knowledge Base PDFs strictly to frame issues — **never** cite them as evidentiary support for an Undisputed Material Fact.
* **Closed-Universe Authority Lock**: When the user provides a curated research memo or case packet for the brief, cite strictly from that verified set unless explicitly authorized to run `courtlistener` / external research (`AGENTS.md` § 2).
* **User-Specified Forbidden-Term Lock**: Whenever the user designates prohibited words, labels, or characterizations for a case, enforce a persistent ban across all subsequent outlines, drafts, and edits.
* **Hypothetical-to-Record Firewall**: If a thread brainstormed anticipated opposition arguments prior to receiving Plaintiff's Response, execute a strict **Clean Slate Record Check** once Plaintiff's Response arrives — discard all unfiled hypotheticals and verify every attributed statement against the actual filed Response and sworn exhibits.

## 3. Initial MSJ Workflow (Phases 1–4)

### Phase 1: Anchor, Legal Filter & Proactive `[X]` Roadmap
Review pleadings, prior court orders, and any administrative record to map surviving causes of action, defendant capacities/immunities (Sovereign / Eleventh Amendment, Qualified Immunity), exhaustion/timeliness bars, and controlling Fifth Circuit / Mississippi elements for each pleaded claim. Present the tailored `[ ]` / `[X]` Step-Gate Checklist and confirm the user's governing authority packet before ingesting evidence.

### Phase 2: Universal Evidence Processing (Two-Pass Transcript → Exhibit Cross-Walk)
When processing depositions accompanied by exhibits, run a **two-pass sequence** rather than mixing transcripts and exhibits in a single pass:
* **Pass 1 (Transcript-First Pass)**: Analyze each clean `.txt` deposition transcript *alone* first to lock in verbatim admissions, chronology, and exact `Pg:Ln` citations without exhibit dilution.
* **Pass 2 (Exhibit Integration & Cross-Walk Ledger)**: Ingest numbered deposition exhibits anchored directly to the transcript `Pg:Ln` where each exhibit was discussed, producing a **Master Exhibit Cross-Walk Ledger** (`Exhibit No. | Document / Bates | Transcript Pg:Ln | Dispositive Fact Established`) before outlining.

For multi-file batches, dispatch parallel `invoke_subagent` extractors (`scripts/prep_legal_file.sh`); for single-file interactive intake, run the 4-step pipeline and offer the Action-Word menu (`Chronologize | Extract | Distill | Cite | Synthesize | Expand/Trim | Context Capacity Check`):
1. **Chronologize**: 1–2 sentence-per-event timeline with exact citations.
2. **Extract**: Exhaustive facts, admissions, job duties, supervisory chain, policies, comparators, adverse actions (quote key Q&A verbatim; for multi-range verbatim pulls from `.txt` transcripts, use `scripts/extract_depo_quotes.py` and never generate unsolicited Canvas charts).
3. **Distill & Merge into Master UMF List**: Standalone factual sentences ending with period-outside-parentheses citations: `(Smith dep., 45:12-16).`
4. **Exhibit Call-Out**: Flag missing exhibits referenced in testimony.
* *Liability-Only Default*: Omit damages, medical/mental anguish, unrelated background, and counsel colloquy unless relevant to liability or requested.

### Phase 3: Brief Outline & Verbatim Standard-of-Review Gate (Approval Gate)
Present a complete **Brief Outline** mapping the Master UMF List and Master Exhibit Cross-Walk Ledger onto controlling legal elements. At this gate, confirm inserting the verified AG Rule 56 / applicable immunity **Standard of Review** block verbatim from `Standard Forms Bank` / `Brief Bank` (or the user's authority packet) rather than improvising boilerplate Rule 56 standards, and lock every Argument section strictly to the verified authority packet. Wait for user approval before drafting prose.

### Phase 4: Exhaustive Sub-Section Assembly & Three-Pass Pre-Filing Polish
Draft **one `[X]` gate / sub-section at a time** without condensing away material facts:
* **Trial Court Introduction (~250–350 words, ≤1 page, 3–5 short paragraphs)**: Paragraph 1 states the exact relief requested and core posture in 2–3 crisp sentences; each subsequent paragraph addresses **one independent dispositive ground** (controlling rule + pivotal undisputed record fact + why opposing theory fails as a matter of law). No appellate framing.
* **Factual Background (Narrative Prose)**: Convert the Master UMF List into objective **narrative paragraphs** (never output numbered or bulleted UMF lists in the brief unless local/judge rules require). Emphasize **concrete conduct and admissions over policy minutiae**, purge dramatic intensifiers/adjectives (`"clearly"`, `"blatantly"`, `"egregious"`, `"utterly"`), and avoid unnecessary subheadings in short backgrounds (chronological subheadings permitted in >5-page backgrounds).
* **Argument ("Claim-Confinement → Positive Case → Negative Case")**:
  * **Claim-Confinement / Concession Gate**: Where supported by the record, open the merits Argument with a concise threshold subsection confining opposing claims to the four corners of the operative pleading, prior court orders, and sworn deposition disclaimers/waivers before reaching disputed elements.
  * **Zero Abstract Law Dump & Sentence-Case Point Headings**: Never insert standalone multi-page abstract recitations of black-letter law divorced from the record; weave controlling rules directly into record-driven subsections under persuasive complete-sentence point headings in **sentence case (never ALL-CAPS)**. Prove Defendants' affirmative winning case first, then dismantle counterarguments using verbatim controlling quotes and block quotes.
* **Canonical Citations**: Period **outside** parentheses after every factual sentence (`(Smith dep., 45:12-16).`, `([12] at p. 2).`, `(Ex. A, at pp. 3-8).`), zero footnotes (unless explicitly retained by user).
* **Three Separate Post-Drafting Passes** (never collapse all three into a single turn):
  1. **Pass A — Verbatim Consolidation Pass**: Stitch all approved sections verbatim with zero silent cuts; convert any residual subheader/list clutter in Factual Background into cohesive narrative paragraphs.
  2. **Pass B — Stewart–Dubose Prose Pass**: Tighten to active verbs, trim throat-clearing, and verify readability targets (`≤20` words/sentence average, `≤15%` passive voice) and active-case caption/party-label consistency.
  3. **Pass C — Facts↔Argument Anti-Duplication & Micro-Proofread Pass**: Audit Factual Background vs. Argument for repetitive passages using a **3-Part Copy-Paste Diff** (`Keep Verbatim` / `Replace Verbatim` / `Change To`), and run a final micro-proofread checking ambiguous modifiers, doubled symbols (`§ §`), inner quotation marks in block quotes (Bluebook Rule 5.1(a)(iii)), and period-outside-parentheses placement before saving or exporting.

## 4. Dedicated MSJ Reply Brief Engine

When Plaintiff files a Response in Opposition to Summary Judgment:
1. **Step 1 — Concession & Abandonment Triage**: Audit Plaintiff's Response against the Initial MSJ Brief first to identify every claim, element, or argument Plaintiff failed to address, conceded, or abandoned (leading the Reply with waiver/abandonment).
2. **Step 2 — 3-Bucket Record & Declaration Strike Audit**:
   * *Bucket A*: Material facts remaining undisputed despite rhetorical pushback.
   * *Bucket B*: Record mischaracterizations, out-of-context snippets, or inadmissible hearsay (distinguishing admissible non-hearsay purpose — such as decision-maker state of mind, notice, or effect on listener — from inadmissible hearsay).
   * *Bucket C*: Unpled new claims/theories barred at summary judgment (`Rule 8` / `Rule 15(a)`) or **Sham Affidavit** contradictions (**strictly limit Sham Affidavit objections to declarations contradicting prior *sworn* testimony — never unsworn internal memos**).
3. **Step 3 — 1-to-1 Attorney Note Mapping & Reply Evidence Rule**:
   * If Will provides bullet-point rebuttal notes or a partial draft, produce a 1-to-1 mapping table confirming every user point is placed under a specific Reply heading (logging any proposed omissions for approval rather than silently dropping points or injecting unrequested sections).
   * Attach/cite new Reply exhibits (`Reply Ex. A`, etc.) strictly to rebut new arguments or factual assertions raised in Plaintiff's Opposition.
4. **Step 4 — Concise Rebuttal Drafting & Dual-Location Filing**: Draft tightly within the remaining `L.U.Civ.R. 7(b)(5)` page budget (`35 - initial_pages`), never synthesize fake quotation marks around paraphrased holdings, and preserve Will's chosen party labels and citations during final polish. Name outputs using Option A short-brackets (`[MSJ] <Last Name> v. <Agency> - Memo ISO MSJ`, `[MSJ-RPLY] <Last Name> v. <Agency> - Reply ISO MSJ`) and file in `AG CIVIL_ONGOING CASES/<Last Name> v. <Agency>/Drafts & Work Product/` (or `ECF Filings & Orders/` once final, placing a shortcut/copy in `Brief Bank > Federal Court` when promoted to the bank).
