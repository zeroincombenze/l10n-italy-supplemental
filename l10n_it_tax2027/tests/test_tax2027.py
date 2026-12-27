# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0.html).

from odoo.exceptions import ValidationError
from odoo.tests.common import TransactionCase, at_install, post_install


@at_install(False)
@post_install(True)
class TestTax2027(TransactionCase):
    def setUp(self):
        super(TestTax2027, self).setUp()
        self.company = self.env.user.company_id
        Account = self.env["account.account"]
        self.receivable = Account.create(
            {
                "code": "T27REC",
                "name": "Receivable",
                "user_type_id": self.env.ref("account.data_account_type_receivable").id,
                "reconcile": True,
            }
        )
        self.revenue = Account.create(
            {
                "code": "T27REV",
                "name": "Revenue",
                "user_type_id": self.env.ref("account.data_account_type_revenue").id,
            }
        )
        self.journal = self.env["account.journal"].create(
            {"name": "Test 2027", "code": "T27", "type": "sale"}
        )
        payable = Account.create(
            {
                "code": "T27PAY",
                "name": "Payable",
                "user_type_id": self.env.ref("account.data_account_type_payable").id,
                "reconcile": True,
            }
        )
        self.partner = self.env["res.partner"].create(
            {
                "name": "Partner 2027",
                "property_account_receivable_id": self.receivable.id,
                "property_account_payable_id": payable.id,
            }
        )
        self.old_tax = self._create_tax("T27 art. 8 c.1 lett. a DPR 633/72", "n3_1")

    def _create_tax(self, name, kind, **kwargs):
        vals = {
            "name": name,
            "description": name[:8],
            "amount": 0.0,
            "type_tax_use": "sale",
            "sequence": 5,
            "kind_id": self.env.ref("l10n_it_account_tax_kind.%s" % kind).id,
            "law_reference": name,
        }
        vals.update(kwargs)
        return self.env["account.tax"].create(vals)

    def _create_invoice(self, date, tax, **kwargs):
        vals = {
            "partner_id": self.partner.id,
            "journal_id": self.journal.id,
            "account_id": self.receivable.id,
            "type": "out_invoice",
            "date_invoice": date,
            "invoice_line_ids": [
                (
                    0,
                    0,
                    {
                        "name": "Line",
                        "quantity": 1.0,
                        "price_unit": 100.0,
                        "account_id": self.revenue.id,
                        "invoice_line_tax_ids": [(6, 0, tax.ids)],
                    },
                )
            ],
        }
        vals.update(kwargs)
        invoice = self.env["account.invoice"].create(vals)
        invoice.compute_taxes()
        return invoice

    def test_create_link(self):
        new_tax = self.old_tax._create_tax_2027()
        self.assertEqual(new_tax.name, "T27 art. 45 c.1 lett. a) D.Lgs. 10/2026")
        self.assertEqual(new_tax.law_reference, new_tax.name)
        self.assertEqual(new_tax.kind_id, self.old_tax.kind_id)
        self.assertTrue(new_tax.valid_2027)
        self.assertFalse(self.old_tax.valid_2027)
        self.assertEqual(self.old_tax.tax_2027_id, new_tax)
        self.assertEqual(new_tax.tax_2026_id, self.old_tax)
        self.assertEqual(self.old_tax.sequence, 105)
        self.assertEqual(new_tax.sequence, 5)
        # Second call: no other code, no other sequence change
        self.assertEqual(self.old_tax._create_tax_2027(), new_tax)
        self.assertEqual(self.old_tax.sequence, 105)

    def test_manual_link(self):
        new_tax = self._create_tax("New", "n3_1")
        new_tax.write({"valid_2027": True, "tax_2026_id": self.old_tax.id})
        self.assertEqual(self.old_tax.tax_2027_id, new_tax)
        self.assertEqual(self.old_tax.sequence, 105)
        self.old_tax.write({"tax_2027_id": False})
        self.assertFalse(new_tax.tax_2026_id)
        self.assertEqual(self.old_tax.sequence, 5)
        self.old_tax.write({"tax_2027_id": new_tax.id})
        self.assertEqual(new_tax.tax_2026_id, self.old_tax)
        new_tax.unlink()
        self.assertFalse(self.old_tax.tax_2027_id)
        self.assertEqual(self.old_tax.sequence, 5)

    def test_wrong_link(self):
        other = self._create_tax("Purchase", "n3_1", type_tax_use="purchase")
        with self.assertRaises(ValidationError):
            self.old_tax.write({"tax_2027_id": other.id})
        other = self._create_tax("22%", "n3_1", amount=22.0)
        with self.assertRaises(ValidationError):
            self.old_tax.write({"tax_2027_id": other.id})

    def test_group(self):
        group = self._create_tax(
            "Group art. 15 DPR 633/72",
            "n1",
            amount_type="group",
            children_tax_ids=[(6, 0, self.old_tax.ids)],
        )
        new_group = group._create_tax_2027()
        self.assertEqual(new_group.children_tax_ids, self.old_tax.tax_2027_id)
        self.assertEqual(group.children_tax_ids, self.old_tax)

    def test_invoice_switch(self):
        new_tax = self.old_tax._create_tax_2027()
        for date, tax, year, expected in (
            ("2027-01-01", self.old_tax, "auto", new_tax),
            ("2026-12-31", new_tax, "auto", self.old_tax),
            ("2026-12-31", self.old_tax, "auto", self.old_tax),
            ("2027-01-10", self.old_tax, "2026", self.old_tax),
        ):
            invoice = self._create_invoice(date, tax, tax_law_year=year)
            total = invoice.amount_total
            invoice.action_invoice_open()
            self.assertEqual(invoice.state, "open")
            self.assertEqual(invoice.invoice_line_ids.invoice_line_tax_ids, expected)
            self.assertEqual(invoice.tax_line_ids.tax_id, expected)
            self.assertEqual(invoice.tax_line_ids.name, expected.name)
            self.assertEqual(invoice.move_id.mapped("line_ids.tax_ids"), expected)
            self.assertEqual(invoice.amount_total, total)

    def test_refund(self):
        self.old_tax._create_tax_2027()
        invoice = self._create_invoice("2026-12-20", self.old_tax)
        invoice.action_invoice_open()
        refund = invoice.refund(date_invoice="2027-01-20")
        refund.action_invoice_open()
        self.assertEqual(refund.invoice_line_ids.invoice_line_tax_ids, self.old_tax)

    def test_masters(self):
        new_tax = self.old_tax._create_tax_2027()
        product = self.env["product.template"].create(
            {"name": "Product 2027", "taxes_id": [(6, 0, self.old_tax.ids)]}
        )
        wizard = self.env["wizard.tax2027"].create({})
        wizard.action_masters_to_2027()
        self.assertEqual(product.taxes_id, new_tax)
        wizard.action_masters_to_2026()
        self.assertEqual(product.taxes_id, self.old_tax)

    def test_wizard(self):
        wizard = self.env["wizard.tax2027"].new({"company_id": self.company.id})
        wizard._onchange_company_id()
        line = wizard.line_ids.filtered(lambda x: x.tax_id == self.old_tax)
        self.assertEqual(line.state, "done")
        self.assertTrue(line.selected)
        wizard = self.env["wizard.tax2027"].create(
            {
                "line_ids": [
                    (
                        0,
                        0,
                        {
                            "tax_id": self.old_tax.id,
                            "selected": True,
                            "new_name": "Custom name",
                            "new_law_reference": "Custom law",
                        },
                    )
                ]
            }
        )
        wizard.action_create()
        self.assertEqual(self.old_tax.tax_2027_id.name, "Custom name")
        self.assertEqual(self.old_tax.tax_2027_id.law_reference, "Custom law")

    def test_fatturapa_tables(self):
        from odoo.addons.l10n_it_ade.bindings.fatturapa_v_1_2 import (
            RegimeFiscaleType,
        )

        self.assertEqual(RegimeFiscaleType("RF21"), "RF21")
        regimes = self.env["fatturapa.fiscal_position"].search(
            [("code", "in", ("RF20", "RF21"))]
        )
        self.assertEqual(len(regimes), 2)
        # OCA text is still found
        kinds = self.env["account.tax.kind"].name_search("Escluse ex art. 15")
        self.assertEqual(kinds[0][0], self.env.ref("l10n_it_account_tax_kind.n1").id)
