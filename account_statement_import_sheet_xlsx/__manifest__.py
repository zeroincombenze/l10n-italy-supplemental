# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Bank Statement XLSX Import",
    "summary": "Read .xlsx bank statements when xlrd is 2.0 or later",
    "version": "18.0.1.0.0",
    "category": "Accounting",
    "license": "AGPL-3",
    "author": "Zeroincombenze srls",
    "website": "https://www.zeroincombenze.it",
    "depends": ["account_statement_import_sheet_file"],
    "external_dependencies": {"python": ["openpyxl"]},
    "installable": True,
}
