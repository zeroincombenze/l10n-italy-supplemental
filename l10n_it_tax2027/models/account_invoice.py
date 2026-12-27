# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0.html).

from odoo import api, fields, models


class AccountInvoice(models.Model):
    _inherit = "account.invoice"

    tax_law_year = fields.Selection(
        [
            ("auto", "By invoice date"),
            ("2026", "Until 2026 (DPR 633/72)"),
            ("2027", "From 2027 (D.Lgs. 10/2026)"),
        ],
        string="VAT law references",
        default="auto",
        required=True,
        copy=False,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Tax codes to use in this document. By invoice date: 2027 codes from "
        "2027-01-01; a credit note follows the date of its invoice.\n"
        "Choose 2026 for operations of 2026 invoiced in 2027.",
    )

    @api.multi
    def _get_tax_law_date(self):
        self.ensure_one()
        if self.tax_law_year in ("2026", "2027"):
            return "%s-01-01" % self.tax_law_year
        if self.refund_invoice_id:
            origin = self.refund_invoice_id
            if origin.tax_law_year in ("2026", "2027"):
                return "%s-01-01" % origin.tax_law_year
            if origin.date_invoice:
                return origin.date_invoice
        return self.date_invoice or fields.Date.context_today(self)

    @api.multi
    def _switch_tax_2027(self):
        """Replace the taxes of draft invoices with the codes valid at the date.
        Rates are the same, so amounts do not change: tax lines are not computed
        again, in order to keep the values changed by the user."""
        for invoice in self.filtered(lambda x: x.state == "draft"):
            date = invoice._get_tax_law_date()
            for line in invoice.invoice_line_ids:
                taxes = line.invoice_line_tax_ids._switch_tax_2027(date)
                if taxes != line.invoice_line_tax_ids:
                    line.invoice_line_tax_ids = taxes
            for tax_line in invoice.tax_line_ids:
                tax = tax_line.tax_id._switch_tax_2027(date)
                if tax != tax_line.tax_id:
                    if tax_line.name == tax_line.tax_id.name:
                        tax_line.name = tax.name
                    tax_line.tax_id = tax

    @api.onchange("date_invoice", "tax_law_year", "refund_invoice_id")
    def _onchange_tax_law_year(self):
        self._switch_tax_2027()

    @api.onchange("invoice_line_ids")
    def _onchange_invoice_line_ids(self):
        self._switch_tax_2027()
        return super(AccountInvoice, self)._onchange_invoice_line_ids()

    @api.multi
    def action_invoice_open(self):
        self._switch_tax_2027()
        return super(AccountInvoice, self).action_invoice_open()
