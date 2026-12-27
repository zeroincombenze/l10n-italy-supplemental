# -*- coding: utf-8 -*-
#
# Copyright 2020-26 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# Contributions to development, thanks to:
# * Antonio Maria Vigliotti <antoniomaria.vigliotti@gmail.com>
#
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
{
    "name": "Account Assistant",
    "version": "10.0.0.2.10",
    "category": "Localization/Italy",
    "summary": "Configure account records",
    "author": "SHS-AV s.r.l.",
    "website": "https://www.zeroincombenze.it/fatturazione-elettronica",
    "development_status": "Beta",
    "license": "AGPL-3",
    "depends": [
        "base",
        "account",
        "l10n_it_ade",
        "l10n_it_einvoice_base",
        "l10n_it_reverse_charge",
    ],
    "version_depends": ["l10n_it_ade>=10.0.0.3.11"],
    "data": [
        "wizard/wizard_configure_view.xml",
        "wizard/wizard_reconcile_view.xml",
    ],
    "maintainer": "Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>",
    "installable": True,
    "pre_init_hook": "check_4_depending",
}
