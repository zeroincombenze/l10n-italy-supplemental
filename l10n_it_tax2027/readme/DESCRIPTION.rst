From 2027-01-01 the Italian VAT law DPR 633/72 is replaced by D.Lgs. 10/2026 (Testo
Unico IVA). VAT rates and electronic invoice codes do not change; the law references do.

This module:

* creates the 2027 tax codes from the 2026 ones, with name and law reference translated
* links every 2026 code to its 2027 code; the 2027 code has the flag *Valid from 2027*
* adds 100 to the sequence of the linked 2026 codes, so the 2027 codes come first
* replaces the tax codes of draft invoices when they are validated, by invoice date
* shows both references in the descriptions of VAT natures and tax regimes
* adds the tax regimes RF20 and RF21

2026 tax codes are never changed or deleted: old documents keep their references.
