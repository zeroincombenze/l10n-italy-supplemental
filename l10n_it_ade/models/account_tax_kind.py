# -*- coding: utf-8 -*-
#
# Copyright 2018-26 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# Contributions to development, thanks to:
# * Antonio Maria Vigliotti <antoniomaria.vigliotti@gmail.com>
#
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).
#
from odoo import fields, models


class AccountTaxKind(models.Model):
    _inherit = "account.tax.kind"

    _sql_constraints = [("code_uniq", "unique(code)", "Code already exists!")]

    help = fields.Text(string="Help")
    active = fields.Boolean(string="Active", default=True)

    def init(self):
        """Keep the old external references l10n_it_ade.n1 ... l10n_it_ade.n7, used by
        customized modules and import files. They are noupdate, so the update of the
        module does not delete them."""
        self.env.cr.execute(
            """INSERT INTO ir_model_data
                (create_uid, create_date, write_uid, write_date, date_init, date_update,
                 module, name, model, res_id, noupdate)
            SELECT 1, now(), 1, now(), now(), now(),
                'l10n_it_ade', d.name, d.model, d.res_id, true
            FROM ir_model_data d
            WHERE d.module = 'l10n_it_account_tax_kind'
                AND d.model = 'account.tax.kind'
                AND NOT EXISTS (
                    SELECT 1 FROM ir_model_data o
                    WHERE o.module = 'l10n_it_ade' AND o.name = d.name)"""
        )
