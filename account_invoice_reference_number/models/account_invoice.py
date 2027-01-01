# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0.html).
from odoo import api, models


class AccountInvoice(models.Model):
    _inherit = "account.invoice"

    @api.multi
    def _get_computed_reference(self):
        """Return the plain invoice number, without the 2 check digits of Odoo.

        The other communication types (i.e. "Based on Customer") are unchanged.
        """
        self.ensure_one()
        if self.company_id.invoice_reference_type == "invoice_number":
            return self.number
        return super(AccountInvoice, self)._get_computed_reference()

    @api.multi
    def _has_number_reference(self):
        """Check if the reference was built from the last number of the invoice.

        Both forms are recognized: the plain number and the number followed by
        "/" and the 2 check digits, set by Odoo before this module was installed.
        """
        self.ensure_one()
        if self.type != "out_invoice" or not self.reference or not self.move_name:
            return False
        if self.reference == self.move_name:
            return True
        prefix, sep, check = self.reference.rpartition("/")
        return prefix == self.move_name and len(check) == 2 and check.isdigit()

    @api.multi
    def action_invoice_draft(self):
        """Forget the computed reference: the invoice may get another number.

        Odoo computes the reference only when it is empty, so the old one would
        survive the renumbering. A reference typed by the user is kept.
        """
        invoices = self.filtered(lambda inv: inv._has_number_reference())
        res = super(AccountInvoice, self).action_invoice_draft()
        invoices.write({"reference": False})
        return res
