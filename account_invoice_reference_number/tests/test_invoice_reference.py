# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0.html).
from odoo.tests.common import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestInvoiceReference(TransactionCase):
    def setUp(self):
        super(TestInvoiceReference, self).setUp()
        self.company = self.env.user.company_id
        self.company.invoice_reference_type = "invoice_number"
        Account = self.env["account.account"]
        self.receivable = Account.create(
            {
                "code": "REFREC",
                "name": "Receivable",
                "user_type_id": self.env.ref("account.data_account_type_receivable").id,
                "reconcile": True,
            }
        )
        self.revenue = Account.create(
            {
                "code": "REFREV",
                "name": "Revenue",
                "user_type_id": self.env.ref("account.data_account_type_revenue").id,
            }
        )
        self.journal = self.env["account.journal"].create(
            {
                "name": "Test reference",
                "code": "TREF",
                "type": "sale",
                "update_posted": True,
            }
        )
        self.partner = self.env["res.partner"].create(
            {
                "name": "Partner reference",
                "property_account_receivable_id": self.receivable.id,
            }
        )

    def _create_invoice(self, **kwargs):
        vals = {
            "type": "out_invoice",
            "partner_id": self.partner.id,
            "account_id": self.receivable.id,
            "journal_id": self.journal.id,
            "invoice_line_ids": [
                (
                    0,
                    0,
                    {
                        "name": "Service",
                        "quantity": 1,
                        "price_unit": 100.0,
                        "account_id": self.revenue.id,
                    },
                )
            ],
        }
        vals.update(kwargs)
        return self.env["account.invoice"].create(vals)

    def _back_to_draft(self, invoice):
        invoice.action_invoice_cancel()
        invoice.action_invoice_draft()

    def test_reference_is_number(self):
        invoice = self._create_invoice()
        invoice.action_invoice_open()
        self.assertTrue(invoice.number)
        self.assertEqual(invoice.reference, invoice.number)
        self.assertEqual(invoice.move_id.ref, invoice.number)
        self.assertEqual(set(invoice.move_id.line_ids.mapped("ref")), {invoice.number})

    def test_reference_follows_new_number(self):
        invoice = self._create_invoice()
        invoice.action_invoice_open()
        self._back_to_draft(invoice)
        self.assertFalse(invoice.reference)
        invoice.move_name = "TREF/9999/0042"
        invoice.action_invoice_open()
        self.assertEqual(invoice.number, "TREF/9999/0042")
        self.assertEqual(invoice.reference, "TREF/9999/0042")
        self.assertEqual(invoice.move_id.ref, "TREF/9999/0042")

    def test_old_reference_with_check_digits(self):
        invoice = self._create_invoice()
        invoice.action_invoice_open()
        invoice.reference = "%s/01" % invoice.number
        self._back_to_draft(invoice)
        self.assertFalse(invoice.reference)

    def test_user_reference_is_kept(self):
        invoice = self._create_invoice(reference="ORDER 123")
        invoice.action_invoice_open()
        self.assertEqual(invoice.reference, "ORDER 123")
        self._back_to_draft(invoice)
        self.assertEqual(invoice.reference, "ORDER 123")

    def test_reference_by_partner(self):
        self.company.invoice_reference_type = "partner"
        invoice = self._create_invoice()
        invoice.action_invoice_open()
        self.assertTrue(invoice.reference.startswith("CUST/"))
