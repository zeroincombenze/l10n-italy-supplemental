# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, models


class AccountMove(models.Model):
    _inherit = "account.move"

    @api.depends(
        "line_ids.slip_line_ids.riba_line_id.state",
        "line_ids.slip_line_ids.riba_line_id.acceptance_move_id"
        ".line_ids.amount_residual",
    )
    def _compute_payment_state(self):
        """Keep invoices in payment while their RiBa is not collected.

        The acceptance of a RiBa slip closes the invoice with a journal entry,
        not with a payment, so Odoo considers the invoice paid at once.
        """
        res = super()._compute_payment_state()
        for invoice in self:
            if (
                invoice.payment_state == "paid"
                and invoice.move_type == "out_invoice"
                and any(
                    riba_line._is_waiting_for_collection()
                    for riba_line in invoice.line_ids.slip_line_ids.riba_line_id
                )
            ):
                invoice.payment_state = invoice._get_invoice_in_payment_state()
        return res
