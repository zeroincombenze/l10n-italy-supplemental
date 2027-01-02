# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models


class RibaSlipLine(models.Model):
    _inherit = "riba.slip.line"

    def _is_waiting_for_collection(self):
        """True if the RiBa is accepted by the bank but not yet collected.

        - After collection: the acceptance account is still open; it is closed by
          the reconciliation with the bank statement. If the acceptance account is
          not reconcilable (i.e. the bank account) there is nothing to wait for.
        - Subject to collection: the slip line is not yet paid.
        """
        self.ensure_one()
        if self.state not in ("confirmed", "credited"):
            return False
        if self.type == "sbf":
            return True
        return any(
            line.debit
            and line.account_id.reconcile
            and not line.company_currency_id.is_zero(line.amount_residual)
            for line in self.acceptance_move_id.line_ids
        )
