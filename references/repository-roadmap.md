# Gemini_LegalAssistant — Full Repository Roadmap for Agents

Agents have full access to the entire **`Gemini_LegalAssistant`** repository (`1cJU3OdwJH1AzMyjzi_kuyR8OQ5q45wNM`) — synced locally at `/Users/willivison/Google Drive/My Drive/Gemini_LegalAssistant/` and searchable via `gdrive` and the **Master Index Sheet** (`1zlm6cHw6QAx_XqIrjV3GsRjDJFN_ru48Fv1zAJHtdCo`, tab `Sheet1`).

> **Step 0 — Instant Issue-to-Resource Lookup (Mandatory First Check)**:
> All **287 active reference files** across the 6 banks (plus exact chapter/page ranges inside the 12 `AI Knowledge Base` PDFs) are content-indexed in [`issue-catalog.md`](./issue-catalog.md) and [`bank-catalog.json`](./bank-catalog.json). Before drafting any brief, motion, Answer, memo, discovery set, or damages model — and **before** concluding an authority is missing from the repository — run:
> ```bash
> ~/.gemini/config/plugins/legal-assistant/scripts/lookup_bank_resources.py --issue "<claim/defense>" --type "<motion>"
> ~/.gemini/config/plugins/legal-assistant/scripts/lookup_bank_resources.py --kb-pages "<topic>"
> ```
> You can also browse [`issue-catalog.md`](./issue-catalog.md) directly or check the **`Issue Routing`** tab of the Master Index Sheet (`1zlm6cHw6QAx_XqIrjV3GsRjDJFN_ru48Fv1zAJHtdCo`).

---

## 1. Repository Bank-by-Bank Roadmap (Where to Look First)

| Legal Task | Primary Banks & Subfolders to Consult First | What You Will Find There |
| :--- | :--- | :--- |
| **Motions for Summary Judgment & Replies** | `AI Knowledge Base` + `Brief Bank > Federal Court` + `Brief Bank > Orders` + `Research Bank > Westlaw Research` | Local Rules, Employer MSJ Checklists, MSJ Structure Guide, `Elements of Legal Writing`, past MSJ & Reply briefs (`McKinney`, `Schroeder`, `Bosarge`, `Stasher`, `Estorffe`), winning MSJ orders, Rule 15(a)/15(b) & Gupta exhaustion memos |
| **Non-MSJ Briefs, Motions, Oppositions & Answers** (12(b), 12(c), MIL, *Daubert*, Rule 37, Strike, State Court, Answers) | `Brief Bank > Federal Court` + `Brief Bank > State Court` + `Brief Bank > Orders` + `Brief Bank > Pleadings Bank` + `Standard Forms Bank > Pleadings and Filings` | Model federal MTD, MIL, Motion to Compel, Protective Order, Rule 59(e), Answer & Affirmative Defense checklists, plus filed AG briefs |
| **Legal Editing & Citation Review** | `AI Knowledge Base` (`Elements of Legal Writing.pdf` + `2024 Local Civil Rules MSSD MSND.pdf`) + `Brief Bank > Federal Court` | Scott Stewart brief guide, Robert Dubose *Eight Common Mistakes*, Clear Active Legal Writing, What Judges Wish Associates Knew, Art of Legal Email, Local Rules compliance |
| **Legal Research & Memos** | `Research Bank` (`Westlaw Research`, `Federal Law`, `Mississippi Law`, `Guidance`, `CLE Materials`, `Trial Prep`) + `AI Knowledge Base` | Existing Fifth Circuit/MS memos (Title VII exhaustion, *Gupta*, Ledbetter/EPA, Equitable Tolling, FMLA, FCA, IDEA, Rule 55, Hearsay Defense Guide, MRE Outline, MS Damages Treatise, EEOC Guidance, CLE decks) |
| **Depositions, Q&A & Witness Prep** | `AG CIVIL_ONGOING CASES/<Case>/Depositions/` + `Discovery Bank > Deposition` + `Standard Forms Bank > Discovery Forms` + `AI Knowledge Base` + `scripts/extract_depo_quotes.py` | Per-case transcripts, Text Transcripts, and Deposition Summaries; model deposition outlines (Plaintiff, Supervisor/Decision-Maker, Harassment, ADA, Rule 30(b)(6), Expert); deterministic `.txt` verbatim Q&A extractor |
| **Written Discovery, Rule 37 Disputes & Correspondence** | `Discovery Bank` (`Written Discovery`, `Deposition`, `Guidance`) + `Standard Forms Bank > Discovery Forms` + `AI Knowledge Base` (`Elements of Legal Writing.pdf`) | Real AG INTs/RFPs/RFAs, HIPAA releases, Rule 30(b)(6) objections, Good Faith/Deficiency & Preservation letters, E-Discovery RFPs, *Art of Legal Email* |
| **Damages & Back Pay** | `Damages` + `AI Knowledge Base` (`Practical Guide - Damages`) + `Research Bank > Mississippi Law` | Title VII/EPA Damages Primers, Calculator Engine (`.py`), Stasher EPA exposure breakdowns, `Practical Guide - Damages in Employment Litigation.pdf`, MS Damages Treatise |
| **Settlement Agreements** | `Standard Forms Bank > Settlement K` | Master 20-section Settlement Agreement Doc (`1eKcTWg04Y23REAAKuwkdt8cXOWcJ_a5oftBi_oLM4g4`), `Hudson v. MDOC` exemplar, Mediation Term Sheet, 8 executed/draft state-agency agreements |
| **Trial Preparation** | `AG CIVIL_ONGOING CASES/<Case>/Trial Prep/` + `Research Bank > Trial Prep` + `AI Knowledge Base` (`Fifth Circuit Model Jury Instructions`) + `Research Bank > Federal Law` | Per-case Pretrial Orders, Exhibits, Witnesses, Bench Memos, JMOL & Jury Instructions; `Research Bank > Trial Prep` outlines/checklists; Fifth Circuit Civil Pattern Jury Instructions; Hearsay Defense Guide; MIL briefs in `Brief Bank` |

---

## 2. Canonical `AI Knowledge Base` Index (12 Zero-Overlap PDFs)

Located in `Gemini_LegalAssistant/AI Knowledge Base` (`1_waYRw7e1yYGnprYuxDTrFpcC5yXl5c2`):

| Tier | Document Title | Drive File ID | Contents / Best Use |
| :-: | :--- | :--- | :--- |
| **T1** | `[Local Rules] [MS Federal Courts] 2024 Local Civil Rules MSSD MSND.pdf` (97p) | `1iRdZaqGtBmybYnm4sOQupENQiEC6Dhwf` | Controlling S.D. Miss. & N.D. Miss. page caps, filing rules, deadlines |
| **T2** | `[Practice Guide] [Employment Litigation] Practical Guide - Employment Pretrial Litigation.pdf` (756p) | `1f__XI0JwgPH8iRqJe1BI_Mjjh01EQ4S2` | 14-module employment defense treatise (Title VII, Harassment, Retaliation, § 1981, EPA, ADEA, Religion, ADA/Rehab, FMLA, FRD, Remedies, SOLs, Defenses) |
| **T2** | `[Research] [Legal Memo] [Title VII] Memorandum of Law - Title VII Employment Litigation Claims.pdf` (25p) | `1VSLGcjeUsm6DJmAsACm-sMx5FdtT6CAq` | Focused Fifth Circuit Title VII prima facie & burden-shifting memo |
| **T2** | `[Practice Guide] [Section 1983 / Section 1981] Practical Guidance - Section 1983 and 1981 Lawsuits Immunity.pdf` (140p) | `1DLiKVU6jF-mgy0qvtqw0ZnaM76Wqa-ju` | §§ 1981/1983 claims, state action, Qualified Immunity, Eleventh Amendment |
| **T2** | `[Practice Guide] [Damages] Practical Guide - Damages in Employment Litigation.pdf` (149p) | `1b-SMmQMyt1GyLK06gmFxEscFxHWcqfdI` | Back pay, front pay, statutory caps, mitigation, liquidated damages, fee shifting |
| **T2** | `[Jury Instructions] [Fifth Circuit] Fifth Circuit Model Jury Instructions Excerpts.pdf` (143p) | `1Aewan1A0HWkSU4TqN3wAJsRmMKZ4RfQ8` | Official 2024 Fifth Circuit pattern civil jury instructions |
| **T3** | `[Practice Guide] [Summary Judgment] Drafting an Employer MSJ Brief in Employment Discrimination Cases Checklists.pdf` (67p) | `1fOt6_6eQdbXkiHup1YhlREmey9qcHg2q` | 6-part employer MSJ checklist pack (Single-Plaintiff, Title VII, Retaliation, ADA, Harassment, *McDonnell Douglas* standard language) |
| **T3** | `[Practice Guide] [Summary Judgment] MSJ Structure Practical Guidance.pdf` (26p) | `1OJtmdKDtM89V2SHa2Szl7Equ30jdyxcV` | Federal Summary Judgment Overview + Drafting & Filing a Motion and Reply |
| **T3** | `[Practice Guide] [Depositions & Discovery] Practical Guide - Depositions, Discovery, Evidence, Experts.pdf` (237p) | `1sMBNdZZQfmyHfzLCLGXdiXbm1W79G71x` | Deposing plaintiffs, credibility, discovery strategy, evidence, experts |
| **T3** | `[Practice Guide] [Discovery Templates] Standard Docs - Discovery and Depositions.pdf` (233p) | `1DwGfWChpi6aDxgOd6DhqVzPS-RQ0pAH6` | Model federal interrogatories, RFPs, and deposition outlines |
| **T3** | `[Practice Guide] [Form Templates] Standard Documents - Employment Pretrial Litigation.pdf` (178p) | `1W2iHeDmf85QRHXp_GP8ZhVhrZgWUW9uj` | Model federal Answer, affirmative defenses, pretrial motions |
| **T4** | `[Legal Writing] [Guidance] Elements of Legal Writing.pdf` (25p) | `14784-Cns1CJ5df0yQJCuAeV8CqTprnV0` | 5-guide compilation: **Scott Stewart** brief guide, Clear Active Legal Writing, What Judges Wish Associates Knew, **Robert Dubose** *Eight Common Mistakes*, Art of Legal Email |

## 3. Quick-Reference Digests (Zero-Latency)

* **MSSD/MSND Local Rules (`L.U.Civ.R. 7`)**: File memorandum brief separately from motion (`7(b)(4)`); **35-page combined cap** for initial brief + reply (`7(b)(5)`); no counter-motions inside a response (`7(b)(3)(C)`); 8.5×11", double-spaced, 1" margins, **Century 12pt**.
* **Stewart–Dubose Protocol**: Trial-court introduction (relief requested + essential background + decisive reasons); **Positive Case, Negative Case** argument structure; persuasive complete-sentence Point Headings; active voice, ≤20-word average sentences, zero filler, verbatim controlling quotes & block quotes, zero footnotes.
