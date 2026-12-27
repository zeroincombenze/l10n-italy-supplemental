# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0.html).

from odoo import _, api, fields, models
from odoo.exceptions import UserError

from ..law2027 import START_2027


class WizardTax2027(models.TransientModel):
    _name = "wizard.tax2027"
    _description = "Create 2027 tax codes"

    company_id = fields.Many2one(
        "res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.user.company_id,
    )
    line_ids = fields.One2many("wizard.tax2027.line", "wizard_id", string="Tax codes")

    @api.model
    def _get_candidates(self, company):
        """2026 codes with a law reference"""
        Tax = self.env["account.tax"]
        return Tax.search(
            [
                ("company_id", "=", company.id),
                ("type_tax_use", "in", ("sale", "purchase")),
                ("valid_2027", "=", False),
                ("tax_2027_id", "=", False),
            ]
        ).filtered(
            lambda tax: tax[Tax._tax_2027_law_field()]
            or tax._get_tax_2027_proposal()["state"] != "none"
        )

    @api.onchange("company_id")
    def _onchange_company_id(self):
        lines = self.env["wizard.tax2027.line"]
        for tax in self._get_candidates(self.company_id):
            proposal = tax._get_tax_2027_proposal()
            lines |= lines.new(
                {
                    "tax_id": tax.id,
                    "selected": proposal["state"] == "done",
                    "state": proposal["state"],
                    "new_name": proposal["name"],
                    "new_law_reference": proposal["law_reference"],
                }
            )
        self.line_ids = lines

    @api.multi
    def action_create(self):
        self.ensure_one()
        lines = self.line_ids.filtered("selected")
        if not lines:
            raise UserError(_("No tax code selected"))
        taxes = self.env["account.tax"]
        for line in lines:
            taxes |= line.tax_id._create_tax_2027(
                name=line.new_name, law_reference=line.new_law_reference
            )
        return {
            "type": "ir.actions.act_window",
            "name": _("2027 tax codes"),
            "res_model": "account.tax",
            "view_mode": "tree,form",
            "domain": [("id", "in", taxes.ids)],
        }

    @api.multi
    def _replace_in_masters(self, date):
        self.ensure_one()
        taxes = self.env["account.tax"].search(
            [("company_id", "=", self.company_id.id)]
        )
        taxes._replace_tax_in_masters(date)
        return {"type": "ir.actions.act_window_close"}

    @api.multi
    def action_masters_to_2027(self):
        return self._replace_in_masters(START_2027)

    @api.multi
    def action_masters_to_2026(self):
        return self._replace_in_masters("2026-12-31")


class WizardTax2027Line(models.TransientModel):
    _name = "wizard.tax2027.line"
    _description = "2027 tax code to create"

    wizard_id = fields.Many2one("wizard.tax2027", ondelete="cascade")
    selected = fields.Boolean(string="Create")
    tax_id = fields.Many2one("account.tax", string="2026 tax code", required=True)
    new_name = fields.Char(string="2027 name", required=True)
    new_law_reference = fields.Char(string="2027 law reference", size=100)
    state = fields.Selection(
        [
            ("done", "Translated"),
            ("check", "To check"),
            ("none", "Not translated"),
        ],
        string="Translation",
    )
