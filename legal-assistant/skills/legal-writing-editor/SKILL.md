---
name: legal-writing-editor
description: >-
  Run a tiered line-by-line legal writing edit on briefs, motions, Answers,
  memos, or pleadings — supporting Full 9-Section Audit, Filing-Eve Important
  Edits Only, and Surgical Polish modes with strict user-override preservation.
---

# Tiered Legal Writing Editor & Citation Auditor

Built from `AI Knowledge Base/[Legal Writing] [Guidance] Elements of Legal Writing.pdf` (`14784-Cns1CJ5df0yQJCuAeV8CqTprnV0` — Scott Stewart, Robert Dubose, Clear Active Legal Writing, What Judges Wish Associates Knew, and The Art of Legal Email).

## 1. Intake, Tiered Editing Modes & User-Override Lock

Select the editing mode matching the user's request and deadline posture:
1. **Mode 1 — Full 9-Section Editorial Audit *(default for early/mid drafts)***: Comprehensive structural, substantive, citation, and line-by-line review using the 9-section output below.
2. **Mode 2 — Filing-Eve "Important Edits Only" Mode *(triggered when the user signals tight deadlines, "near-final draft", or "important edits only")***: Report **only** high-impact errors — typos, broken citations, grammar/verb-agreement errors, pronoun inversions, factual inconsistencies, passive/wordiness spikes, and omitted items. Skip structural overhauls and optional stylistic rewrites.
3. **Mode 3 — Surgical Polish *(triggered for single-paragraph, introduction, or targeted-section edits)***: Edit **only** the requested paragraph/section; never rewrite or re-dump untouched sections of the brief.

### Mandatory Intake & Preservation Guardrails
* **Raw-Notes-vs-Draft Gate**: If the user pastes raw bullet notes rather than draft prose, convert them into a proper motion/brief draft using `Standard Forms Bank` structure rather than "editing" raw bullets.
* **User-Override Lock**: Honor explicit user instructions verbatim — e.g., if the user says *"do not edit citations or footnotes"*, *"keep numbered paragraphs"*, or *"retain COMES NOW"*, preserve those exact conventions untouched.
* **Record & CourtListener Verification**: For local `.docx`/`.pdf` drafts, run `~/.gemini/config/plugins/legal-assistant/scripts/prep_legal_file.sh "<file>" "<scratch/out.txt>"`. Use `courtlistener_verify_citations` / `courtlistener_get_opinion` to check non-scratchpad case citations and flag any **secondary-source quotes** copied from prior briefs or notes without primary-opinion verification. Pause for authorization before external research (`AGENTS.md` § 2).

## 2. Deep Editorial Audit Standards

Evaluate the draft as a senior federal/state trial brief editor:
* **Citation, Caption & Record Integrity**: Verify active-case caption/party names (zero cross-case carryover), period-outside-parentheses citations (`(Smith dep., 17:18-18:2).`, `([12] at p. 2).`, `(Title, at p. 1).`, `(Ex. A, at p. 3).`), zero footnotes (unless retained by user), zero raw KB filename leakage, and factual support for every assertion.
* **Case Law Accuracy**: Check Bluebook form, parenthetical precision, and whether controlling propositions should use **direct verbatim quotations** or block quotes instead of weak paraphrases (never put quotation marks around synthesized rules).
* **Stewart–Dubose Persuasion & Readability Sweep**:
  * Introduction states requested relief, essential background, and decisive winning reasons (concise; MIL intros list all categories in order without duplicating background).
  * Arguments follow **Positive Case, Negative Case** with complete-sentence Point Headings.
  * Target **≤20 words/sentence average** and **≤15% passive voice**; strip throat-clearing (`"It is important to note"`, `"clearly"`, `"blatantly"`, `"egregious"`).
  * **Pronoun-Inversion Check**: On every polish pass, verify pronoun antecedents (`he`/`she`/`his`/`her`/`its`/`their`) so tightening never reverses who acted or who owns an object.
* **Local Rules Compliance**: Check MSSD/MSND `L.U.Civ.R. 7` (separate memo brief, 35-page combined cap, Century 12pt for federal briefs / Times New Roman 12pt for settlement agreements & handouts).

## 3. Categorized Output Structure (Mode 1 — Full Audit)

1. **Overview & Editorial Plan**: Core strengths and highest-impact fixes.
2. **Overall Feedback**: Strategic persuasiveness, tone, audience fit, and readability metrics.
3. **Spelling Edits**: Itemized typos/spelling fixes.
4. **Grammar, Tense & Syntax Edits**: Grammatical, tense, pronoun-antecedent, and punctuation fixes.
5. **Structural Suggestions**: Reordering, Positive/Negative Case alignment, Point Heading upgrades, and anti-duplication cuts (using `Keep Verbatim` / `Replace Verbatim` / `Change To` blocks where helpful).
6. **Line-by-Line Revisions (Original vs. Revised)**: Paired **Original → Revised** blocks with brief reasoning.
7. **Omitted or Revised Original Text (by Page Number)**: Audit log of every sentence/phrase deleted, moved, or materially altered.
8. **Citation, Record & Authority Audit**: Unverified quotes, secondary-source quote flags, missing record citations, and `courtlistener` verification results.
9. **Formatting & Local Rules Guidance**: Court-ready layout, font, margins, and page-cap compliance.

## 4. Clean Final Deliverable

After presenting edits, offer to generate a **clean, publication-ready final draft** incorporating approved revisions (preserving any user-locked citations/footnotes/numbering) and save to Google Docs (`gdocs mutate import-md --pageless=false`) with validated link via `gdocs readonly get-url`.
