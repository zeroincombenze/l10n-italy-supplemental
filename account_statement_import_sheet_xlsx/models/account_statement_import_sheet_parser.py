# Copyright 2027 Zeroincombenze srls <https://www.zeroincombenze.it>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging
import zipfile
from io import BytesIO

import openpyxl
import xlrd
from openpyxl.utils.exceptions import InvalidFileException

from odoo import models

_logger = logging.getLogger(__name__)


class XlsxSheet:
    """Openpyxl sheet with the part of the xlrd interface used by the parser.

    Dates are already datetime objects, so no cell has the xlrd date type.
    """

    def __init__(self, sheet):
        self.rows = [
            [self._convert(value) for value in row]
            for row in sheet.iter_rows(values_only=True)
        ]
        self.nrows = len(self.rows)

    @staticmethod
    def _convert(value):
        if value is None:
            return ""
        if isinstance(value, int) and not isinstance(value, bool):
            return float(value)  # like xlrd
        return value

    def row_values(self, row):
        return self.rows[row]

    def row_len(self, row):
        return len(self.rows[row])

    def cell_value(self, row, col):
        return self.rows[row][col]

    def cell_type(self, row, col):
        return xlrd.XL_CELL_TEXT


class AccountStatementImportSheetParser(models.TransientModel):
    _inherit = "account.statement.import.sheet.parser"

    def _get_data_parsers(self):
        return [self._parse_data_openpyxl] + super()._get_data_parsers()

    def _parse_data_openpyxl(self, mapping, data_file):
        """Xlrd 2.0 dropped .xlsx, the only one available on Python 3.12."""
        if not zipfile.is_zipfile(BytesIO(data_file)):
            return None
        try:
            workbook = openpyxl.load_workbook(BytesIO(data_file), data_only=True)
        except (InvalidFileException, KeyError, zipfile.BadZipFile):
            _logger.debug("Failed decoding with openpyxl", exc_info=True)
            return None
        return workbook, XlsxSheet(workbook.worksheets[0])
