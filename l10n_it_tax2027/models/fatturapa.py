# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0.html).
"""Tax regimes RF20 and RF21 are not in the pyxb binding of l10n_it_ade,
which is built from an old xsd: add them, in order to export and import the XML files
of the technical specifications 1.10 (xsd 1.2.4), in force from 2027-01-11."""

import logging

from odoo import fields, models

_logger = logging.getLogger(__name__)

try:
    from odoo.addons.l10n_it_ade.bindings.fatturapa_v_1_2 import RegimeFiscaleType

    for code in ("RF20", "RF21"):
        if not hasattr(RegimeFiscaleType, code):
            setattr(
                RegimeFiscaleType,
                code,
                RegimeFiscaleType._CF_enumeration.addEnumeration(
                    unicode_value=code, tag=code
                ),
            )
except ImportError as err:  # pragma: no cover
    _logger.debug(err)


class FatturapaFiscalPosition(models.Model):
    _inherit = "fatturapa.fiscal_position"

    # Both the 2026 and the 2027 references do not fit in 128 characters
    name = fields.Char("Description", size=256)
