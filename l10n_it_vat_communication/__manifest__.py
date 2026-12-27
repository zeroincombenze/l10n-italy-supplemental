# -*- coding: utf-8 -*-
# Copyright (C) 2017-26 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
{
    "name": "Comunicazione periodica IVA",
    "version": "10.0.0.2.5",
    "category": "Generic Modules/Accounting",
    "author": "SHS-AV s.r.l.",
    "website": "https://github.com/OCA/l10n-italy",
    "license": "AGPL-3",
    "depends": [
        "account_cancel",
        "account_period",
        "l10n_it_ade",
        "l10n_it_fiscalcode",
        # "account_invoice_entry_date",
        "date_range",
    ],
    "version_depends": ["l10n_it_ade>=10.0.0.3.11"],
    "external_dependencies": {"python": ["pyxb", "unidecode"]},
    "data": [
        "security/ir.model.access.csv",
        "wizard/views/add_period.xml",
        "wizard/views/remove_period.xml",
        "views/account_view.xml",
        "wizard/views/wizard_export_view.xml",
        "wizard/views/set_invoice_commtype_view.xml",
    ],
    "installable": True,
    "pre_init_hook": "check_4_depending",
    "maintainer": "Antonio Maria Vigliotti <antoniomaria.vigliotti@gmail.com>",
}
