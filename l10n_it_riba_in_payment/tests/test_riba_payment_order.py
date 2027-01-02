# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestRibaPaymentOrder(TransactionCase):
    def test_no_payment_file(self):
        method = self.env["account.payment.method"].search(
            [("code", "=", "RB-o"), ("payment_type", "=", "outbound")], limit=1
        ) or self.env["account.payment.method"].create(
            {"name": "Supplier RiBa", "code": "RB-o", "payment_type": "outbound"}
        )
        mode = self.env["account.payment.mode"].create(
            {
                "name": "Supplier RiBa",
                "payment_method_id": method.id,
                "bank_account_link": "variable",
            }
        )
        order = self.env["account.payment.order"].create({"payment_mode_id": mode.id})
        self.assertEqual(order.generate_payment_file(), (False, False))
        journal = self.env["account.journal"].create(
            {"name": "Bank RiBa", "type": "bank", "code": "BRIBA"}
        )
        self.assertIn(method, journal.available_payment_method_ids)
