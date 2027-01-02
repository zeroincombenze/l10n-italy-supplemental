# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models


class AccountPaymentOrder(models.Model):
    _inherit = "account.payment.order"

    def generate_payment_file(self):
        """Supplier RiBa (RB-o): no file, the bank gets the printed order."""
        self.ensure_one()
        if self.payment_method_id.code == "RB-o":
            return False, False
        return super().generate_payment_file()
