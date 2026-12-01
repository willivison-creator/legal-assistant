---
name: trial-prep
description: >-
  Build federal jury trial materials: lean Rutter Group binder plans, Form 3
  Pretrial Orders, Final Status Conference oral argument packets, Evidence
  Grids, Pocket Bench Memos, JMOL scripts, Rule 51 jury instructions, cross-exam
  modules, and dual opening/closing drafts.
---

# Federal Jury Trial Preparation Workflow

Built on federal trial protocols (*Rutter Group Trial Preparation Treatise*, ¶¶ 1:297–1:331, S.D./N.D. Miss. courtroom practice), [`references/issue-catalog.md`](../../references/issue-catalog.md) (`lookup_bank_resources.py --issue "Jury Instructions"`), and [`references/repository-roadmap.md`](../../references/repository-roadmap.md) (`Fifth Circuit Model Jury Instructions Excerpts.pdf`, `2024 Local Civil Rules MSSD MSND.pdf`, `Research Bank > Trial Prep` (`1s7LNZy3BI94Y8lynkADsJ4WaSGHMLkxw`), `Brief Bank` MILs, and `Research Bank` Hearsay Defense Guide).

## 1. Trial Record & Raw-Source Verification Gate (Pre-Drafting)

Before drafting any trial deliverable, audit `AG CIVIL_ONGOING CASES/<Case Name>/Trial Prep/` and the **Amended Draft Pretrial Order**:
* Verify trial date, Judge/Magistrate, case caption/number (from live ECF/NEF notices), and Final Status Conference date.
* **Raw-Transcript Verification Gate (Mandatory)**: Never quote witness testimony in an Opening Statement, Closing Argument, Cross-Examination script, or Bench Memo solely from a deposition *summary* — verify every quote and `Pg:Ln` directly against the **raw deposition transcript** and raw exhibits first.
* Separate **unobjected** vs. **objected-to** exhibits (`P-#` / `D-#`) and vet witnesses into **3 tiers**: (1) **Will Call**, (2) **Unsure / May Call**, and (3) **Will Not Call** (never promise testimony in Opening from Unsure or Will Not Call witnesses, or cite objected-to exhibits as undisputed).

## 2. Core Trial Prep Modules

### A. Lean Rutter Group Physical & Digital Organization Blueprint
Target the **"30-second retrieval test"** (¶¶ 1:297–1:331) without physical folder bloat:
* **Supply-Inventory Gate First**: Ask upfront what physical binders, red ropes, pocket folders, and label templates Will already has on hand before sizing a binder blueprint or generating printable label sheets — default to **lean consolidated folders** rather than creating dozens of redundant single-document manila folders.
* **Core Structure**: Trial Notebook (Pretrial Order, Voir Dire, Opening, Witness Outlines, Exhibit Log, Evidentiary Mini-Briefs, JMOL, Jury Instructions, Closing), consolidated Witness Folders (with **Segregated Privileged Material** sub-folder), and separated Stipulated/Contested/Impeachment Exhibits.

### B. Evidence Grids (Proof Checklists)
Parallel **Defense Proof Checklist** and **Plaintiff Proof Checklist** tables mapping every surviving claim element and affirmative defense to: Witness(es) + `(Witness dep., Pg:Ln).`, Exhibit (`D-#` / `P-#`) + Bates range, and Anticipated Objections / Responses.

### C. Pocket Evidentiary Mini-Briefs (Bench Memos)
Ground strictly in verified **FRE** and **Fifth Circuit** precedent (`Research Bank > Federal Law` Hearsay Defense Guide and `Brief Bank` MILs). Follow **`AGENTS.md` § 4 Rule 7 Precision Table & Courtroom Handout Standard** (8.5×11" portrait, `#000000`, **zero Drive URLs, zero citations to internal practice guides/treatises such as "The Rutter Group", and zero internal prep filenames**).

### D. Courtroom Preservation, JMOL, Cross-Exam & Rule 51 Jury Instructions
1. **Day-1 Record Protection & Rule 50(a) JMOL Scripts**: Exact oral objections preserving FRE 103, Rule 12(h)(2)(C), and Rule 15(b) (barring trial by implied consent), plus claim-by-claim Rule 50(a) motions at close of Plaintiff's case and close of all evidence.
2. **Rule 51 Jury Instructions & Special Verdict Form (Tactical Guardrails)**:
   * Check existing submitted numbering (`D-1`–`D-8`) before drafting supplemental sets; track `Fifth Circuit Model Jury Instructions Excerpts.pdf` (`1Aewan1A0HWkSU4TqN3wAJsRmMKZ4RfQ8`).
   * **Defense Tactical Guardrails**: Never volunteer plaintiff-favorable liability theories, unpled doctrines, defense peremptory instructions, or unsolicited alternate/limiting instructions unless explicitly requested; evaluate stipulating undisputed threshold elements where tactically advantageous to narrow jury focus; and structure multi-count or multi-remedy verdict interrogatories as **mutually exclusive** where needed to prevent double recovery.
   * Format sequentially `D-[#]` with page breaks between instructions and an **appendix table of contents** (`D-[#] [tab] [abbreviated description]`); keep party contentions **neutral and succinct (1–3 sentences/side)**; omit standalone case-law instructions and pleading/filing citations inside instructions; run a final cross-reference & typo audit before exporting PDF/DOCX.
3. **Cross-Examination Modules**: Leading-question scripts locked to verbatim verified complaint allegations, exhibits, and raw-transcript `Pg:Ln` impeachments.

### E. Dual Opening / Closing Drafts & Delivery Hygiene
Produce **two synchronized drafts** in `Trial Prep/`:
1. **With Citations Working Draft**: Spaced paragraphs, raw-transcript verified testimony and unobjected exhibits only, "Will Call" witnesses only, integrated witness-prep notes.
2. **Clean Reading Draft (No Citations)** + matching **Podium Outline**: Identical spoken wording stripped of citations.
* **Opening Statement Hygiene**: Default to **no props, blowups, or slides** unless requested; frame facts with `"the evidence will show"`; include **zero case law**, **zero Golden Rule** appeals, and scrub unexplained agency acronyms or juror-offending phrases.

### F. Pretrial Order (Local Rules Form 3)
Draft concise, big-picture factual summaries, established facts, contested factual issues, and contested legal issues conforming to S.D./N.D. Miss. Local Civil Rules Form 3 — **omit inline record/brief citations** inside Form 3 narratives, separate multi-defendant summaries when claims differ, and prune claims/issues already resolved by the MSJ Order.

### G. Final Status Conference & Pending-Motions Oral Argument Packet
Prepare concise oral-argument talking points for pending MILs, Rule 12(c) / Strike motions, and exhibit objections — including Verified Complaint judicial-admission citations, a **3-pathway contingency matrix** (`Granted / Denied / Taken Under Advisement`), NEF caption verification, and a trial-eve exposure/comparable check (checking presiding-judge comparables in `Research Bank` and applicable state civil-service salary caps). Archive superseded or quota-failed drafts cleanly rather than leaving duplicates in `Trial Prep/`.

## 3. Filing & Formatting

Save into `AG CIVIL_ONGOING CASES/<Last Name> v. <Agency>/Trial Prep/` subfolders (initialized via `scripts/init_case_folder.sh`) using Option A short-bracket tags (`[TRIAL]`, `[JURY]`, `[PTO]` + `<Last Name> v. <Agency> - Short Title`) via `gdocs mutate import-md --folder <SUBFOLDER_ID> --pageless=false --auto-fit-tables` + Times New Roman 12pt `#000000` (and create a shortcut if also added to `Research Bank > Trial Prep`), returning clickable links via `gdocs readonly get-url`.
