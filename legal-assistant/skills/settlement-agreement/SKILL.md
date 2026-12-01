---
name: settlement-agreement
description: >-
  Draft, revise, or redline Mississippi AG Settlement Agreements and Releases
  using the 20-section Settlement K base form, Times New Roman styling,
  Mississippi notary block, and mandatory 9-clause optional prompting.
---

# Master Settlement Agreement Drafting & Redline Workflow

## 1. Reference Templates (`Standard Forms Bank > Settlement K`)

See [`references/drive-registry.md`](../../references/drive-registry.md) (`Settlement K` folder: `1IUcTKQ8PJReFb8ovmdr2lZjxwKd6wDLg`):
* `[Form] [Settlement] Master Employment Litigation Settlement Agreement and Release Form` (`1eKcTWg04Y23REAAKuwkdt8cXOWcJ_a5oftBi_oLM4g4`)
* `[Form] [Settlement] Settlement Agreement and Release - Hudson v. MDOC et al.` (`1RBUI-DjzB6Ld1L4VbaRSv8k4IBqdY1e60dRi3GDWZQY`)

Inspect the applicable master template via `gdocs readonly read` before drafting so clause numbering and Mississippi state-agency provisions stay exact.

## 2. Mandatory Pre-Drafting Intake, Trigger Gate & 9 Optional Clauses

Confirm case specifics (caption, court, civil action number, settlement amount, payment method, agency/individual defendants, counsel, and whether any **non-monetary separation, retirement, or benefit terms** accompany monetary consideration). **Affirmatively check trigger conditions and explicitly prompt Will before including any optional clause:**

1. **Consolidated Lawsuit Recital** *(when resolving consolidated civil actions)*
2. **W-2 / 1099-MISC Tax Allocation Split** *(flag **IRC § 104(a)(2)** whenever `"non-taxable"` allocation is proposed in non-physical-injury employment claims — never silently convert `"non-taxable"` to Form 1099-MISC without flagging the tax-reporting distinction)*
3. **Legislative Deficit Appropriation Clause** *(payment contingent upon Mississippi Legislature funding a budget deficit appropriation / Tort Claims Board approval)*
4. **IRC § 162(q) Tax Disclaimer** *(auto-flag when confidentiality/NDA applies and sexual harassment/abuse allegations exist)*
5. **ADEA / OWBPA Waiver** *(auto-flag whenever Plaintiff is age 40+: mandatory 21-day review period and 7-day revocation period)*
6. **No Re-Employment / No Re-Application Covenant** *(verify scope: specific agency vs. state entities)*
7. **Confidentiality of Terms & Mississippi Public Records Act Exception**
8. **Speak Out Act & NLRB Protected Activity Carve-Out**
9. **Third-Party Litigation Cooperation Clause** *(when Plaintiff is a material witness in related litigation: include mandatory **Miss. R. Prof. Conduct 3.4(b)** witness-integrity carve-out confirming consideration is solely for settlement and not contingent on the content of truthful testimony)*

## 3. 20-Section Base Architecture, Execution Locks & Typography

* **Title**: `SETTLEMENT AGREEMENT AND RELEASE` (zero meta-headings like `"PART I — OPERATIVE TERMS"`).
* **Recitals**: Bold `WHEREAS` recitals preceding bold `NOW, THEREFORE` (employment, lawsuit caption, denial of liability, compromise without concession, accord and satisfaction).
* **20 Base Sections (Bold Section Headings, Indented Paragraphs — Tailored Dynamically to Active Claims)**: (1) Release & Discharge; (2) Statutory & Common-Law Rights Released *(tailor the enumerated federal/state statutes and common-law claims dynamically to the actual causes of action, parties, and employment vs. non-employment posture of the active case)*; (3) Unknown Claims & Future Accrual Waiver; (4) Indemnification & Hold Harmless; (5) Covenant Not to Sue; (6) FRCP 41(a)(1)(A)(ii) Dismissal with Prejudice as Condition Precedent; (7) Settlement Consideration & Payment Method (**omit fixed payment delivery deadlines unless explicitly instructed**); (8) Covenants & Warranties; (9) Non-Admission of Liability; (10) Non-Disparagement; (11) Neutral Employment Reference Protocol *(omit in non-employment cases)*; (12) Tax Indemnification & No Representation; (13) Additional Documents; (14) Effectiveness; (15) Mississippi Governing Law & Forum; (16) Severability; (17) Contractual Nature Disclaimer; (18) Entire Agreement & Integration; (19) Written Modification & Waiver; (20) Counterparts & Electronic Signatures.
* **Execution Block**: Consistent `"RELEASOR"` and `"RELEASEES"` designations; **RELEASOR signature line + Mississippi Notary Public Acknowledgment Block** (confirm before adding agency or counsel signature blocks — standard AG form omits them).

## 4. Redline Comparison & Existing-Draft Proofreading Mode

When comparing two settlement drafts or revising an existing `.docx` agreement:
* Present a structured **Redline Comparison Table** (`Section | Prior Draft | Revised Draft | Material Legal Impact`) with zero empty bullets or blank headers.
* Run a 5-point final proofread checking: (1) exact party names/caption/cause number, (2) consistent `RELEASOR`/`RELEASEES` pronouns, (3) cross-referenced section numbers, (4) Mississippi jurat/county/notary fields, and (5) zero residual opposing-counsel bracketed placeholders.

## 5. Formatting & Delivery

```bash
gdocs mutate import-md "<agreement.md>" \
  --title "[SETTLE] <Last Name> v. <Agency> - Settlement Agreement" \
  --folder "<TARGET_FOLDER_ID>" \
  --pageless=false
gdocs mutate format-named-styles "<NEW_DOC_ID>" \
  --style-type NORMAL_TEXT \
  --font-family "Times New Roman" \
  --font-size 12 \
  --text-color "#000000"
```
When saved in `Standard Forms Bank > Settlement K` (`1IUcTKQ8PJReFb8ovmdr2lZjxwKd6wDLg`), also create a Google Drive Shortcut (`gdrive mutate create-shortcut`) inside `AG CIVIL_ONGOING CASES/<Last Name> v. <Agency>/Drafts & Work Product/` via `scripts/init_case_folder.sh`. Return the validated clickable link via `gdocs readonly get-url`.
