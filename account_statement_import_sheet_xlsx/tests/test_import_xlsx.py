# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import base64
from datetime import date, datetime
from io import BytesIO

import openpyxl

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestImportXlsx(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.journal = cls.env["account.journal"].create(
            {"name": "Bank XLSX", "type": "bank", "code": "BXLSX"}
        )
        cls.mapping = cls.env["account.statement.import.sheet.mapping"].create(
            {
                "name": "XLSX",
                "timestamp_format": "%d/%m/%Y",
                "header_lines_skip_count": 1,
                "timestamp_column": "Data",
                "description_column": "Descrizione",
                "partner_name_column": "Partner",
                "amount_column": "Importo",
            }
        )

    def _import(self, rows):
        workbook = openpyxl.Workbook()
        for row in [["Data", "Descrizione", "Partner", "Importo"]] + rows:
            workbook.active.append(row)
        content = BytesIO()
        workbook.save(content)
        wizard = (
            self.env["account.statement.import"]
            .with_context(
                journal_id=self.journal.id,
                account_statement_import_sheet_file_test=True,
            )
            .create(
                {
                    "statement_file": base64.b64encode(content.getvalue()),
                    "statement_filename": "bank.xlsx",
                    "sheet_mapping_id": self.mapping.id,
                }
            )
        )
        wizard.import_file_button()
        return self.env["account.bank.statement.line"].search(
            [("journal_id", "=", self.journal.id)], order="amount"
        )

    def test_import(self):
        lines = self._import(
            [
                [datetime(2027, 1, 2), "Cell date", "Partner A", -2881.46],
                ["03/01/2027", "Text date", None, "-1.292,15"],
                [None, None, None, None],
                [date(2027, 1, 4), "Integer", "Partner B", 100],
            ]
        )
        self.assertEqual(lines.mapped("amount"), [-2881.46, -1292.15, 100.0])
        self.assertEqual(
            lines.mapped("date"), [date(2027, 1, 2), date(2027, 1, 3), date(2027, 1, 4)]
        )
        self.assertEqual(lines[0].payment_ref, "Cell date")
        self.assertEqual(lines[0].partner_name, "Partner A")
