# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, models


class AccountPaymentMethod(models.Model):
    _inherit = "account.payment.method"

    @api.model
    def _get_payment_method_information(self):
        """Make supplier RiBa (RB-o) selectable on the bank journals."""
        res = super()._get_payment_method_information()
        res["RB-o"] = {"mode": "multi", "type": ("bank",)}
        return res
