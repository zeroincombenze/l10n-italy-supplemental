# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).
"""The table italy_ade_tax_nature is renamed by the hook of l10n_it_account_tax_kind,
which runs only when that module is installed. If the module was installed before, the
table is still here and the natures of the taxes would be lost: stop the update."""

from odoo.exceptions import UserError
from openupgradelib import openupgrade


def migrate(cr, version):
    if version and openupgrade.table_exists(cr, "italy_ade_tax_nature"):
        raise UserError(
            "Tables italy_ade_tax_nature and account_tax_kind both exist: tax natures "
            "cannot be migrated. Merge the two tables, then update again."
        )
