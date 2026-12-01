---
name: brief-writer
description: >-
  Draft and outline general trial court briefs, standalone motions, Responses
  in Opposition, Replies, and Answers & Affirmative Defenses — including Rule
  12(b)(1)/(6), Rule 12(c), Motions in Limine, Daubert, Rule 37, Motions to
  Strike, and State Court filings — in Century 12pt Stewart-Dubose style.
---

# General Brief, Motion, Opposition & Answer Workflow

Use `/msj-brief-writer` specifically for Motions for Summary Judgment and MSJ Replies; use **`/brief-writer`** for **all other court briefs, standalone motions, Responses in Opposition, non-MSJ Replies, and Answers & Affirmative Defenses**.

## 1. Repository & Precedent Lookup First

Run `~/.gemini/config/plugins/legal-assistant/scripts/lookup_bank_resources.py --issue "<claim/defense>" --type "<motion>"` and consult [`references/issue-catalog.md`](../../references/issue-catalog.md) and [`references/repository-roadmap.md`](../../references/repository-roadmap.md) before outlining or drafting:
* **`Brief Bank` (`Federal Court`, `State Court`, `Orders`)**: Pull matching AG briefs and winning court orders on the same motion/defense.
* **`Standard Forms Bank > Pleadings and Filings`**: Pull federal motion, response, Answer, and affirmative-defense templates.
* **`Research Bank` & `AI Knowledge Base`**: Pull on-point memos, `2024 Local Civil Rules MSSD MSND.pdf` (`1iRdZaqGtBmybYnm4sOQupENQiEC6Dhwf`), and `Elements of Legal Writing.pdf` (`14784-Cns1CJ5df0yQJCuAeV8CqTprnV0`).

## 2. Six Mandatory Procedural & Doctrinal Guardrails

Check every draft against these six recurring federal/Mississippi traps:
1. **Rule 12(f) vs. Rule 56 / Evidentiary Objections**: Never cite `Fed. R. Civ. P. 12(f)` to strike a summary judgment brief, response, or exhibit — Rule 12(f) governs *pleadings* (`Rule 7(a)`) only; use `Rule 56(c)(2)` / local motion practice for summary judgment submissions.
2. **Claim- & Capacity-Matched Immunity Verification**: Never assume sovereign immunity abrogation, statutory forum limits, or Qualified Immunity contours from memory. Match every immunity defense strictly to each defendant's capacity (state agency/official-capacity Sovereign / Eleventh Amendment immunity vs. individual-capacity Qualified Immunity) and verify statutory abrogation/forum text via `lookup_bank_resources.py` and `courtlistener`.
3. **Rule 12(b)(1) Dismissal Scope**: Jurisdictional and Eleventh Amendment dismissals under Rule 12(b)(1) are **without prejudice** — never ask the Court to dismiss Rule 12(b)(1) claims *"with prejudice"* (reserve *"with prejudice"* for Rule 12(b)(6)/12(c) merits grounds).
4. **Interlocutory Reconsideration (`Rule 54(b)` vs. `59(e)`)**: Reconsideration of an interlocutory order (e.g., partial MTD/MSJ denial) is governed by **`Rule 54(b)`**, not `Rule 59(e)` or `54(d)`.
5. **Immunity Discovery Stays (`L.U.Civ.R. 16(b)(3)(B)`)**: Verify the exact immunity defense actually pleaded in the pending motion (Eleventh Amendment / sovereign immunity vs. individual-capacity qualified immunity) and distinguish compelled formal discovery (`FRCP 26(d)(1)`) from informal public/voluntary investigation before citing stay rules.
6. **Mississippi State Court vs. Federal Rules**: In Chancery or Circuit Court filings, cite **`M.R.C.P.` / `M.R.E.`** — never leak `Fed. R. Civ. P.` or federal local rules into state-court pleadings.

## 3. Core Motion & Memorandum Brief Workflow

1. **Intake & Authority Verification**: Process pleadings/record (`scripts/prep_legal_file.sh`; hold intermediate `MEMORANDUM` spam during multi-batch uploads). Ground all citations in provided authorities, `Gemini_LegalAssistant`, and `courtlistener` verification (`AGENTS.md` § 2).
2. **Outline Gate *(Full Briefs Only)***: Present a structured Brief Outline and wait for approval before drafting full multi-section briefs.
3. **Sub-Section Drafting (Stewart–Dubose Protocol)**:
   * Draft one sub-section at a time; Trial Court Introduction states relief requested + essential background + decisive winning reasons; Positive Case before Negative Case; complete-sentence Point Headings; active voice (`≤20` wps); verbatim case quotes/block quotes; period-outside-parentheses citations (`([12] at p. 2).`), zero footnotes unless user explicitly retains them.
   * **Motion in Limine (MIL) Introduction Rule**: Omit duplicative case background and omit citations in an MIL introduction; introduce **every** numbered MIL category in grouped prose sentences in exact body order, running an **`N/N` category count check** so zero MIL items are silently dropped.
   * **Co-Counsel Draft Review Mode**: When reviewing a co-counsel draft, output a structured `Location | Deletion | Replacement | Addition` redline guide before rewriting the full document unless instructed otherwise.

## 4. Fast-Track Standalone Motions (1–2 Pages)

Bypass the multi-section brief outline gate when drafting short standalone motions (`L.U.Civ.R. 7(b)(4)` Motions accompanying a brief, Unopposed/Opposed Extension Motions, Fifth Circuit `Fed. R. App. P. 27` / `5th Cir. R. 31.4` extension motions, or `L.U.Civ.R. 79` motions to seal):
* Keep to **1–2 pages** in numbered paragraphs (`COMES NOW...` if preferred by user); dedicate 1–2 crisp sentences per count/ground stating the governing rule, specific relief (`without` vs. `with` prejudice), conferral/opposition status, and absence of schedule/trial prejudice.

## 5. Dedicated Response / Opposition Brief Playbook

When opposing a plaintiff's or opposing party's motion (e.g., Motion to Strike, Cross-MSJ, Rule 37, Default, or CA5 Appellant's Brief):
* **Numbered-Paragraph Format Lock**: If the user provides or requests a **numbered-paragraph Response** (e.g., opposing a short motion or avoiding `L.U.Civ.R. 7(b)(4)` waiver), **strictly preserve the numbered-paragraph structure** — never convert it into a 4-section prose essay or unnumbered bullets.
* **Opposition Strategy**:
  1. Lead with threshold procedural bars, **waiver/forfeiture**, untimeliness, or failure to confer.
  2. **Never adopt the movant's framing** or repeat loaded labels; state objective, chronological facts ("lead the judge to water") and anonymize non-parties where appropriate.
  3. **Avoid Unsolicited Alternative Scenarios**: Do not volunteer hypothetical fallback concessions (`"even if Defendants acted outside..."`) that muddy a clean legal bar unless requested.
  4. Preempt anticipated reply traps without briefing unraised exceptions for the opponent.

## 6. Dedicated Answer & Affirmative Defenses Workflow

1. **Step 1 — Threshold Pleading & Immunity Triage**: Parse the active Complaint's exact causes of action, relief sought, and defendant capacities (entity, official, individual). Query `lookup_bank_resources.py --issue "<claim/immunity>"` to flag any claims subject to immediate `Rule 12(b)(1)` / `12(b)(6)` / `12(c)` dismissal (e.g., Sovereign / Eleventh Amendment immunity, Qualified Immunity, statutory forum/person bars, untimeliness, or failure to exhaust). Respect partial-MTD-plus-Answer strategies without condescending pushback.
2. **Step 2 — FRCP 8(b) Paragraph-by-Paragraph Responses**: Map every numbered Complaint paragraph against the client's case file / administrative position (`Admitted`, `Denied`, or `Lacks knowledge or information sufficient to form a belief`), speaking strictly to the **plain text of each allegation**. Include bracketed `[Source/Rationale: ...]` notes in working drafts when helpful, stripped in the clean filing copy.
3. **Step 3 — Dynamic Claim-Matched Affirmative Defense Tailoring**: Start from `Standard Forms Bank > Pleadings and Filings`, strip boilerplate defenses inapplicable to the pleaded claims, and tailor affirmative defenses dynamically to the active Complaint's causes of action, defendant capacities (Sovereign / Eleventh Amendment immunity, Qualified Immunity, statutory immunities), procedural/timeliness bars, and remedy caps.
4. **Step 4 — 4-Pass Affirmative Defense Hygiene Audit & Dual-Location Filing**: Verify (a) sequential numbering (`FIRST DEFENSE`, `SECOND DEFENSE`...), (b) conceptual deduplication across defenses, (c) **internal verbatim sentence/clause deduplication within each defense**, and (d) party-number/pronoun/typo accuracy. Name all briefs/motions/Answers using Option A short-brackets (`[MTD]`, `[12c]`, `[MIL]`, `[DAUB]`, `[R37]`, `[ANS]`, `[OPP]`, `[RPLY]` + `<Last Name> v. <Agency> - Short Title`), initialize the case folder via `scripts/init_case_folder.sh`, and enforce the Dual-Location Rule (`Drafts & Work Product/` or `ECF Filings & Orders/` + shortcut/copy when added to `Brief Bank`).
