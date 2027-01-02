# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from unittest.mock import patch

from odoo.tests import Form, tagged

from odoo.addons.l10n_it_riba_oca.tests import riba_common


@tagged("post_install", "-at_install")
class TestRibaInPayment(riba_common.TestRibaCommon):
    def setUp(self):
        super().setUp()
        self.acceptance_account.reconcile = True
        self.env.company.due_cost_service_id = self.service_due_cost
        # account_in_payment is switched off while tests are running
        patcher = patch.object(
            self.env.registry["account.move"],
            "_get_invoice_in_payment_state",
            lambda self: "in_payment",
        )
        patcher.start()
        self.addCleanup(patcher.stop)

    def _accept_slip(self, config):
        invoice = self._create_invoice()
        invoice.action_post()
        lines = invoice.line_ids.filtered(
            lambda x: x.account_id.account_type == "asset_receivable"
        )
        wizard_form = Form(
            self.env["riba.issue"].with_context(
                active_model=lines._name, active_ids=lines.ids
            )
        )
        wizard_form.configuration_id = config
        slip = self.env["riba.slip"].browse(wizard_form.save().create_list()["res_id"])
        self.assertEqual(invoice.payment_state, "not_paid")
        slip.confirm()
        self.assertEqual(slip.state, "accepted")
        return invoice, slip

    def _collect(self, riba_lines):
        """Post what the bank statement reconciliation does."""
        open_lines = riba_lines.acceptance_move_id.line_ids.filtered("debit")
        amount = sum(open_lines.mapped("debit"))
        move = self.env["account.move"].create(
            {
                "journal_id": self.bank_journal.id,
                "line_ids": [
                    (
                        0,
                        0,
                        {
                            "account_id": self.acceptance_account.id,
                            "partner_id": open_lines.partner_id.id,
                            "credit": amount,
                        },
                    ),
                    (0, 0, {"account_id": self.bank_account.id, "debit": amount}),
                ],
            }
        )
        move.action_post()
        lines = open_lines | move.line_ids.filtered("credit")
        lines.reconcile()
        return lines

    def test_after_collection(self):
        invoice, slip = self._accept_slip(self.riba_config_incasso)
        self.assertEqual(invoice.payment_state, "in_payment")
        self.assertEqual(len(slip.line_ids), 2)

        self._collect(slip.line_ids[0])
        self.assertEqual(invoice.payment_state, "in_payment")
        lines = self._collect(slip.line_ids[1])
        self.assertEqual(invoice.payment_state, "paid")

        lines.remove_move_reconcile()
        self.assertEqual(invoice.payment_state, "in_payment")

    def test_acceptance_on_bank_account(self):
        """No collection to wait for if the acceptance is posted on the bank"""
        self.riba_config_incasso.acceptance_account_id = self.bank_account
        invoice, _slip = self._accept_slip(self.riba_config_incasso)
        self.assertEqual(invoice.payment_state, "paid")

    def test_subject_to_collection(self):
        invoice, slip = self._accept_slip(self.riba_config_sbf)
        self.assertEqual(invoice.payment_state, "in_payment")
        slip.line_ids.write({"state": "paid"})
        self.assertEqual(invoice.payment_state, "paid")
