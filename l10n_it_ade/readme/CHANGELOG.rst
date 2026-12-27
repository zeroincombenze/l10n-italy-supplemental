10.0.0.3.11 (2026-12-27)
~~~~~~~~~~~~~~~~~~~~~~~~

* [REF] Model italy.ade.tax.nature replaced by OCA model account.tax.kind (module l10n_it_account_tax_kind) / Modello italy.ade.tax.nature sostituito dal modello OCA account.tax.kind
* [IMP] Update stops if both old and new tables of tax natures exist / L'aggiornamento si ferma se esistono sia la vecchia che la nuova tabella delle nature
* [QUA] Test coverage 64% (177: 64+113) [38 TestPoints] - quality rating 53 (target 100)
* [IMP] Old external references l10n_it_ade.n* still work / I vecchi riferimenti esterni l10n_it_ade.n* restano validi

10.0.0.3.10 (2026-10-10)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Fiscal document TD29 / Documento fiscale TD29
* [IMP] New account tax mapping / Associazione conto IVA vendite acquisti su codice
* [IMP] Fiscal document type moved from l10n_it_einvoice_base / Documento fiscale 
* [QUA] Test coverage 65% (190: 66+124) [38 TestPoints] - quality rating 53 (target 100)

10.0.0.3.9 (2024-01-29)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Fiscal document TD28 / Documento fiscale TD28
* [IMP] Fiscal document: searching improvements / Migliorie ricerca documento fiscale
* [FIX] TD20 is self invoice

10.0.0.3.8 (2023-11-15)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] pyxb 1.2.6
* [IMP] Remove support for pyxb 1.2.4 / Rimosso supporto per pyxb 1.2.4
* [QUA] Test coverage 66% (168: 57+111) [3 TestPoints] - quality rating 74 (target 100)

10.0.0.3.7 (2023-02-13)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Self invoice flag / Identificatore documento autofattura

10.0.0.3.6 (2022-09-26)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] l10n_it_ade/binding numeric data with 2 decimals

10.0.0.3.5 (2022-09-22)
~~~~~~~~~~~~~~~~~~~~~~~

* [REF] l10n_it_ade/binding refactoring

10.0.0.3.4 (2022-06-20)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Best record display/ Migliorie visualizzazione codice
* [IMP] Tax nature renamed

10.0.0.3.3 (2022-04-26)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Regression test

10.0.0.3.2 (2021-03-04)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] Discount amount +2 decs / Sconto con più di 2 decimali

10.0.0.3.1 (2020-12-21)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] MP23 / Pagamento MP23

10.0.0.3.0 (2020-12-20)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] New 1.2.1 standard / Implementazione standard e-fattura 1.2.1

10.0.0.1.14 (2020-11-07)
~~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] New xml schema binding / Nuovi file xml


10.0.0.1.13 (2019-06-13)
~~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Symbols quotes and double quotes / Conversione simboli '«»' e apostrofo


10.0.0.1.13 (2019-06-13)
~~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Dim_text function, field to search for similarity


< 10.0.0.1.13 (2018)
~~~~~~~~~~~~~~~~~~~~

* [IMP] Use both pyxb 1.2.4 both 1.2.5 (automatic detection)
* [IMP] File xml without characters not accepted by Tax Authority
* [FIX] Link fiscal type refund by refund / Riconoscimento NC fiscale da documento Odoo
* [QUA] Test coverage 64% (176: 63+113) [3 TestPoints] - quality rating 42 (target 100)
