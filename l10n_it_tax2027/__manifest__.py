# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0.html).
{
    "name": "ITA - Codici IVA 2027",
    "version": "10.0.0.1.0",
    "category": "Localization/Italy",
    "summary": "Tax codes for the new Italian VAT law (D.Lgs. 10/2026)",
    "author": "Zeroincombenze srls",
    "website": "https://www.zeroincombenze.it",
    "development_status": "Beta",
    "license": "AGPL-3",
    "depends": [
        "l10n_it_account_tax_kind",
        "l10n_it_ade",
        "l10n_it_einvoice_base",
    ],
    "version_depends": ["l10n_it_ade>=10.0.0.3.11"],
    "data": [
        "data/account_tax_kind.xml",
        "data/fiscal_document_type.xml",
        "data/fatturapa_fiscal_position.xml",
        "views/account_tax_view.xml",
        "views/account_invoice_view.xml",
        "wizard/wizard_tax2027_view.xml",
    ],
    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
    "installable": True,
    "pre_init_hook": "check_4_depending",
}
