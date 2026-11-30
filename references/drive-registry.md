# Legal Assistant — Canonical Google Drive Registry

Single source of truth for verified Google Drive folder/file IDs and Master Index schemas for **`Gemini_LegalAssistant`**. For bank-by-bank agent guidance and the 12 canonical Knowledge Base PDFs, see [`repository-roadmap.md`](./repository-roadmap.md).

## 1. Gemini_LegalAssistant Root (`1cJU3OdwJH1AzMyjzi_kuyR8OQ5q45wNM`)

| Folder / File | Drive ID | Notes |
| :--- | :--- | :--- |
| **Antigravity Plugin - legal-assistant** | `1TZbfzLpGuYlFgcjg2s3On06Y-hUMFGvF` | Drive mirror of `~/.gemini/config/plugins/legal-assistant/` (synced via `scripts/sync_plugin_to_drive.sh`) |
| **AI Knowledge Base** | `1_waYRw7e1yYGnprYuxDTrFpcC5yXl5c2` | **12 zero-overlap canonical PDFs** (Tiers 1–4) |
| ↳ *Archive - Legacy Gems* | `1Sq7vt73tVxe8RnomoQd37B6DaFytRIT1` | Archived legacy Gem Instructions & persona docs |
| **Brief Bank** | `167GN6CYjpa2HJ18z_ymIzAIhmxZ7tnNG` | Precedent briefs & winning court orders |
| ↳ *Federal Court* | `1-7l1zPaWaXPNSkyAZ0TVGclgstqvK0oq` | Federal MTD, 12(c), MSJ, Reply, MIL, *Daubert*, Rule 37(e) briefs |
| ↳ *Orders* | `1HP8noWI6EZO4xXkEbASXs6LGVPGo55VW` | Winning federal/appellate orders |
| ↳ *State Court* | `1fhkWQUTGZS8jXD6FIjh6LSIfHqfqQOzt` | State court MTD/MSJ/MTCA briefs |
| **Research Bank** | `1asa5urO4aqM6-X9tJNYQg5qCpAbBw_3H` | Parent research repository |
| ↳ *Westlaw Research* | `11NW6DSZaYP9K8WfMS444TRnsxpSFMejM` | Default target for synthesized Westlaw research memos |
| ↳ *Federal Law* | `1pLu2ehno5LzGaetELNbdxrPtwB_77Lr7` | Federal substantive law memos & treatises |
| ↳ *Mississippi Law* | `1sGMKMTNky4Cc1vBXVpzNDkn5-JnD6UYI` | Mississippi state law treatises, MRE outline & memos |
| ↳ *Guidance* | `1wILWX9MpYDeKhjasD7wYfy_cjf_Vz65h` | Practical Law guides & EEOC guidance |
| ↳ *CLE Materials* | `1WQMAwZwMrHsNujggUVLbX_5wqJ-gFiDf` | CLE coursebooks, slides, and strategy worksheets |
| ↳ `Westlaw Research Scratchpad` | `1iD9qyyk8XhgCDaT0s-MQzbAMoXzsH2BPbA0L9I_2rnA` | Active scratchpad Doc (never clear unless instructed) |
| ↳ `Westlaw Research Scratchpad 02` | `1dkLEO5MANE8dP7WVzEBF0odg9qk7SceMn7hmL130EX8` | Secondary scratchpad Doc (never clear unless instructed) |
| **Discovery Bank** | `1zYm3xd0EpOrLcLqC3I1urMCl5g5uPlBq` | Written discovery requests, responses & guidance |
| **Standard Forms Bank** | `1bY8rzy-pN_QUvg7OPZq11ChadVFXxAWL` | Standard litigation templates |
| ↳ *Discovery Forms* | `1iXnchUokGPoOy5mvdRSTBLl6w0R6_zLU` | Model discovery & deposition question banks |
| ↳ *Misc Forms* | `1bjrmzBl25C_v5-7GqVMFJgYRp_fm8xFr` | Corporate & miscellaneous forms |
| ↳ *Pleadings and Filings* | `12Jpbkiy7dVhJe8xnhtoBK1PB-KI7Seur` | Standard federal motion/answer templates & checklists |
| ↳ *Settlement K* | `1IUcTKQ8PJReFb8ovmdr2lZjxwKd6wDLg` | Settlement templates & signed exemplars |
| ↳ ↳ `Master Employment Settlement Form` | `1eKcTWg04Y23REAAKuwkdt8cXOWcJ_a5oftBi_oLM4g4` | Clean 20-section + 8-optional-clause template Doc |
| ↳ ↳ `Settlement Agreement - Hudson v. MDOC` | `1RBUI-DjzB6Ld1L4VbaRSv8k4IBqdY1e60dRi3GDWZQY` | Tailored AG settlement exemplar Doc |
| **Damages** | `12owrglan3l5NDh0T0pJUWoE5f7ogIVtw` | Back pay & damages primers, calculators, models |
| **AG CIVIL_ONGOING CASES** | `12VxKNpz6dxKcnqTSASEjR5AmCqFudHaL` | Live active cases folder inside `Gemini_LegalAssistant`; houses per-case `Depositions/Deposition Summaries`, `ECF filings`, `Discovery`, `Trial Prep` |
| ↳ *Bosarge v. MDPS* | `1_xhyBXdGtpHINlQzpGuSmYY6CBdvX8wv` | Active case (`Depositions`: `1OK3kvutEooXur6YzkgWk2jyjO5MD2p_T`, `Deposition Summaries`: `1CPbrrpZOB8PywkgcS7eUv_zXyYjS79rB`) |
| **Archive - Duplicate Files** | `1VRs1L2_FdrE_6BLP3eXI3UOHB68FqRUl` | Destination for verified duplicates, redundant KB PDFs, and retired `Deposition Summary Bank` |
| **Archive - File Lists** | `1ASrQcgPw_GPcn_AK-UwDS0dRrwBTyBXs` | Historical file inventories |

## 2. Central Master Index Files

* **Master Index Google Doc**: `1A4UrpZtCQWkEQsbSvNE41lV9M9l0wUz8bZv7WsnBcQM` (`Gemini_LegalAssistant Master Index & Catalog`)
* **Master Index Google Sheet**: `1zlm6cHw6QAx_XqIrjV3GsRjDJFN_ru48Fv1zAJHtdCo` (tab `Sheet1`, 8 columns: `Subfolder | Document Title | Document Type | Keywords / Legal Theories | Case Name | Summary | Drive Link | Last Updated`)
  ```bash
  gsheets mutate append 1zlm6cHw6QAx_XqIrjV3GsRjDJFN_ru48Fv1zAJHtdCo 'Sheet1!A1' \
    "Research Bank > Westlaw Research,[Research] [Legal Memo] ...,Research / Legal Memo,Topic,Case Name,Concise summary.,https://docs.google.com/document/d/<DOC_ID>/edit,YYYY-MM-DD"
  ```
