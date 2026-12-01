---
name: case-analysis-and-discovery
description: >-
  Run master case analyses, PDF-to-table extractions, court order comparisons,
  FRCP 26(b)(1)/33 written discovery, Rule 37 discovery disputes & <1p Magistrate
  summaries, Daubert & damages models, and audience-scoped counsel/chambers
  correspondence.
---

# Case Analysis, Discovery, Rule 37, Damages & Correspondence Workflow

Run `~/.gemini/config/plugins/legal-assistant/scripts/lookup_bank_resources.py --issue "<topic>"` and consult [`references/issue-catalog.md`](../../references/issue-catalog.md) + [`references/repository-roadmap.md`](../../references/repository-roadmap.md) first to pull relevant guides, discovery sets, and precedent files across `Gemini_LegalAssistant`. For local `.docx`/`.pdf` files, run `~/.gemini/config/plugins/legal-assistant/scripts/prep_legal_file.sh "<file>" "<scratch/out.txt>"`.

> **Multi-Batch Ingestion Hold**: When the user uploads case files across multiple turns, reply with a concise 3-line receipt acknowledgment listing readable/unreadable files — **never** generate repeated full `MEMORANDUM` drafts until the user signals all files are uploaded.

## 0. Complaint Intake → Bank-Backed Defense Playbook (Mandatory on New Matters)

Whenever the user provides a Complaint, Amended Complaint, or EEOC Charge to evaluate a case or plan strategy:
1. **Parse Claims & Capacities**: Extract every pleaded cause of action, statutory hook, relief requested (damages vs. *Ex parte Young* injunctive/reinstatement relief), and defendant capacity (state agency/arm-of-the-state vs. official capacity vs. individual capacity).
2. **Query the Reference Banks Per Issue**: Run `~/.gemini/config/plugins/legal-assistant/scripts/lookup_bank_resources.py --issue "<claim/defense>"` across every identified issue and consult [`references/issue-catalog.md`](../../references/issue-catalog.md) to pull:
   * **Winning Orders & Precedent Briefs (`Brief Bank > Orders` & `Federal Court`)**: What immunity, exhaustion, timeliness, pleading, or merits defenses succeeded (and what created fact issues) in similar AG cases.
   * **Model Answers & Threshold Motions (`Brief Bank > Pleadings Bank` & `Standard Forms Bank`)**: Matching federal Answers, affirmative defenses, Rule 12(b)(1)/(6) or 12(c) targets, and `L.U.Civ.R. 16(b)(3)(B)` / All Writs Act discovery-stay motions.
   * **Discovery & Deposition Lock-In Traps (`Discovery Bank`)**: Targeted INTs, RFPs, RFAs, Rule 30(b)(6) objections, and deposition outlines used in analogous cases.
   * **Treatise Page Ranges (`AI Knowledge Base`)**: Exact module/checklist pages via `lookup_bank_resources.py --kb-pages "<claim>"`.
3. **Initialize Case Folder & Dual-File**: Ensure `AG CIVIL_ONGOING CASES/<Last Name> v. <Agency>/` exists via `scripts/init_case_folder.sh "<Last Name> v. <Agency>"` and save/shortcut all case-specific evaluations, memos, discovery, and damages models into the matching case subfolder (`Research & Memos/`, `Discovery/`, or `Drafts & Work Product/`).

## 1. Comprehensive Case Analysis (Master Evaluation)

Synthesize pleadings, internal memos, discovery, and exhibits into 7 sections:
1. **Concise Statement of Facts & Chronological Timeline** (period-outside-parentheses citations; `(Smith dep., Pg:Ln).` for depositions).
2. **Admissions vs. Disputed Material Facts Matrix**.
3. **Claims, Capacities & Defenses Analysis**: Map every federal or state cause of action pleaded in the active Complaint, each defendant's capacity (agency/entity, official, individual), and every applicable immunity (Sovereign / Eleventh Amendment, Qualified Immunity, statutory immunities), timeliness/exhaustion bar, and merits defense — pulling governing standards dynamically via `lookup_bank_resources.py` (applying MS 180-day EEOC & 3-yr § 1983 SOL baselines where applicable).
4. **Precedent Application** (verified Fifth Circuit & Mississippi holdings; verify via `courtlistener` and follow `AGENTS.md` § 2).
5. **Evidentiary Support & Strategic Pitfalls** (proof gaps, credibility, FRE 801–807 hearsay, authentication).
6. **Total Exposure & Damages Assessment** (back pay, front pay, mitigation, statutory caps, liquidated damages, fees, interest).
7. **Procedural Posture & Filing Timeline** (cross-checked against Google Calendar via `gcalendar readonly events` when requested).

## 2. Case Document Review, Chronologies & PDF-to-Table Validation

* **Chronologies & Text/Email Logs**: Extract facts, admissions, comparators, and dates with **bolded** dates and critical admissions. Verify **100% page coverage** and strict chronological sorting (re-sorting out-of-order PDF pages rather than mirroring PDF page order).
* **Structured Agency / Portal PDF-to-Table Extraction**: Enforce deterministic row-schema invariants (e.g., strict date-pattern anchor on Column 1, zero cell-doubling, explicit party/portal upload attribution, and **100% row/page reconciliation** against source page counts).
* **OSINT & Public-Record Background Research (Zero-Placeholder Rule)**: Never invent hypothetical/placeholder business entities, assets, or events inside reports or HTML dashboards. Every entity, LLC, lawsuit, or social-media finding must carry a verified live URL, filing/docket number, or public record citation; sequence impeachment-first discovery before tipping off Plaintiff.

## 2A. Court Order Review & Paragraph-by-Paragraph Brief Comparison

1. Read the full court order alongside all competing party briefs, proposed orders, and hearing transcripts.
2. Summarize core rulings, procedural posture, and strategic defense impact in a **Wins / Draws / Risks Scorecard Table** (`AGENTS.md` § 4 Rule 7 table format).
3. Build a sequential **Paragraph-by-Paragraph Comparison Table** (`Order Text (para. X)` | `Party Filing Mirrored ([PARTY] [Dkt. #], at p. Z)` | `Significance`).
4. Close with concrete **Compliance Deadlines & Next Steps**.

## 3. Written Discovery, Rule 37 Disputes, Privilege Logs & *Daubert* Review

### A. Written Discovery Drafting (INTs, RFPs, RFAs & ESI Inventories)
* **Post-MTD Scope & Caption Lock**: Lock requests strictly to surviving claims, parties, and time periods from the active Complaint and any Rule 12 order; consult `Discovery Bank` (`1zYm3xd0EpOrLcLqC3I1urMCl5g5uPlBq`) and `Standard Forms Bank > Discovery Forms` (`1iXnchUokGPoOy5mvdRSTBLl6w0R6_zLU`).
* **FRCP 33 Limit & Attorney-Target Preservation**: Track the **25-interrogatory limit** (counting discrete subparts); when consolidating drafts, **preserve every user-drafted factual target** rather than substituting generic boilerplate.
* **Objection-Proofing Checklist**: Strip overbroad `"all documents relating to"` phrasing, dismantle compound interrogatories, specify **native/structured electronic export formats** for financial/digital records, and set **narrow proportionality thresholds** under FRCP 26(b)(1) to defeat overbreadth objections.
* **Standalone Supplemental Sets & ESI Reconciliation**: When drafting a 2nd Set or editing a single request, output **only** the standalone supplement/item (never re-dump Set 1). When compiling ESI production inventories, reconcile `100%` of file counts (`N/N`) with zero silent drops or broken markdown rows.

### B. Rule 37 Discovery Disputes & Magistrate Conferral Prep
* **Good Faith Deficiency Audits**: Audit opposing responses against requests and draft firm, targeted Good Faith letters (verifying every cited case via `courtlistener`).
* **`<1 Page` Magistrate Judge Discovery-Conference Summary**: When preparing a summary for a Magistrate Judge teleconference, enforce a **hard `<1 page` (~350–450 word) ceiling** combining related disputes into concise bullet clusters.
* **Item-by-Item Conferral Checklist Format**: Place the non-verbatim disclaimer and upfront Yes/No resolution prompt in the opening paragraph; when zero response was provided, combine into a single **`No Response Provided & Objection`** bullet; close each item with a concrete **`Requested Supplementation`** cure bullet (avoiding repetitive `"Question for Counsel"` lines).
* **Deposition-Sequencing Disputes**: Apply `FRCP 26(d)(3)` and `26(c)(1)(B)` good-cause/prejudice standards and provide tailored Westlaw Terms & Connectors search strings when requested.

### C. *Daubert* / Amended FRE 702 Expert Review & CLE Decks
* Audit opposing expert reports across **(1) Qualifications**, **(2) Reliability**, and **(3) Relevance / Fit** (`Brief Bank` *Daubert* briefs & `Research Bank > Guidance`).
* For agency/CLE slide decks (`gslides`), default to a clean light theme, preserve the user's explicit slide-mapping structure during revisions, and verify statutory cap matrices.

## 4. Damages, Remedies & Exposure Modeling (Google Sheets)

* Reference `Damages` (`12owrglan3l5NDh0T0pJUWoE5f7ogIVtw`) and `Practical Guide - Damages in Employment Litigation.pdf` (`1b-SMmQMyt1GyLK06gmFxEscFxHWcqfdI`) as applicable to the remedies sought (economic/wage loss, statutory/constitutional damages, contract/restitution, injunctive/declaratory exposure, or fee-shifting).
* Default to **neutral, objective client-exposure valuation** unless instructed to build an advocacy counter-model.
* Use `gsheets` with auditable formulas tailored to the active claims — separating guaranteed base salary vs. variable/differential pay and one-time leave payouts (in wage-loss claims), reconciling non-cash accounting deductions against cash interim earnings, incorporating retirement/benefit/mitigation offsets, checking applicable statutory caps, state civil-service salary caps, and presiding-judge compensatory-damages comparables from `Research Bank`. When modeling settlement negotiations, track midpoint signaling trajectories. For calculator code updates, make additive, non-destructive edits.

## 5A. Correspondence with Counsel & Agency Clients (Gmail)

Consult `Elements of Legal Writing.pdf` (*The Art of Legal Email*). Never fabricate recipient email addresses, cell phone numbers, or signature blocks.
* **5-Audience Tone & Length Matrix**:
  1. **Agency Executive / Commissioner**: Concise executive brief (`≤1 screen` / 3–5 short paragraphs); bottom-line recommendation up front.
  2. **Agency Chief Counsel / General Counsel**: Friendly yet direct colleague tone; **omit formal inline legal/complaint citations** unless requested.
  3. **Solicitor General / Co-Counsel Specialists**: Purely factual, objective layout; **do not** give unsolicited strategic suggestions unless asked.
  4. **Opposing Counsel**: Professional, firm, conferral- and record-preservation focused.
  5. **Claims Supervisor / Division Lead**: Brief status update (posture, ruling, next deadline).
* **Conditional Options Rule**: Present 2–3 tone options for initial sensitive drafts, but **converge immediately to 1 clean draft** when the user asks to revise/polish an existing email or requests a quick reply. Verify pronoun antecedents on polish passes. Offer to save as a Gmail Draft via `gmail mutate create-draft` (never send without explicit confirmation).

## 5B. Correspondence with Judge / Chambers & Settlement Statements

* **Chambers Email Safeguards**: Maintain strictly respectful, neutral judicial tone (never use adversarial/preservation tone); verify ***ex parte* vs. copied (`cc: Counsel of Record`)** protocol; verify exact ECF docket status before calling any motion `"fully briefed"`; include full Case Name and Cause No. in the subject line.
* **Confidential Settlement Conference Memoranda (e.g., 3-Page Magistrate Limit)**: Lock active-case caption/district (zero cross-case carryover), write rich objective factual narrative without ellipses or body truncation, include verified damages/settlement posture, and save in **`AG CIVIL_ONGOING CASES/<Case Name>/`** (never `Brief Bank`).
* **Spoken Settlement Conference Opening Scripts (~2 Minutes)**: Strip legal jargon, citations, and tongue-twisting clauses into natural spoken cadence ready for courtroom delivery, and offer a clean printable Drive Doc/PDF packet.
* **Court Deadlines**: Use `gcalendar readonly events` / `gcalendar readonly search` and confirm before `gcalendar mutate create`.
