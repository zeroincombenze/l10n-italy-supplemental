#  License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class FatturaPAAttachmentIn(models.Model):
    _inherit = "fatturapa.attachment.in"

    evolve_uid = fields.Char(
        "Evolve UID",
        index=True,
        readonly=True,
        copy=False,
        help="Identifier of the e-bill in the Evolve portal",
    )
