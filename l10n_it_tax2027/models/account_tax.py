# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from ..law2027 import START_2027, convert_law

# Linked 2026 codes are moved down of this value, so 2027 codes come first
SEQUENCE_OFFSET = 100


class AccountTax(models.Model):
    _inherit = "account.tax"

    valid_2027 = fields.Boolean(
        string="Valid from 2027",
        copy=False,
        help="Tax code with the law references in force from 2027-01-01 "
        "(D.Lgs. 10/2026)",
    )
    tax_2027_id = fields.Many2one(
        "account.tax",
        string="2027 tax code",
        copy=False,
        ondelete="set null",
        help="Tax code which replaces this one from 2027-01-01",
    )
    tax_2026_id = fields.Many2one(
        "account.tax",
        string="2026 tax code",
        copy=False,
        ondelete="set null",
        help="Tax code replaced by this one, valid until 2026-12-31",
    )

    @api.constrains("valid_2027", "tax_2027_id", "tax_2026_id")
    def _check_tax_2027(self):
        for tax in self:
            if tax.tax_2027_id and (tax.valid_2027 or tax.tax_2026_id):
                raise ValidationError(
                    _("Tax %s: a 2027 code cannot be linked to another 2027 code")
                    % tax.name
                )
            if tax.tax_2026_id and not tax.valid_2027:
                raise ValidationError(
                    _("Tax %s: a code linked to a 2026 code must be valid from 2027")
                    % tax.name
                )
            for other in tax.tax_2027_id | tax.tax_2026_id:
                if (
                    other == tax
                    or other.company_id != tax.company_id
                    or other.type_tax_use != tax.type_tax_use
                    or other.amount_type != tax.amount_type
                    or other.amount != tax.amount
                ):
                    raise ValidationError(
                        _(
                            "Taxes %s and %s cannot be linked: company, scope, "
                            "computation and amount must be the same"
                        )
                        % (tax.name, other.name)
                    )

    @api.model
    def create(self, vals):
        old_id, new_id = vals.get("tax_2026_id"), vals.get("tax_2027_id")
        if old_id or new_id:
            vals = dict(vals, tax_2026_id=False, tax_2027_id=False)
        tax = super(AccountTax, self).create(vals)
        if old_id:
            self.browse(old_id)._link_tax_2027(tax)
        elif new_id:
            tax._link_tax_2027(self.browse(new_id))
        return tax

    @api.multi
    def write(self, vals):
        """Links are always written on both the codes"""
        if self.env.context.get("tax2027_link") or not (
            {"tax_2026_id", "tax_2027_id"} & set(vals)
        ):
            return super(AccountTax, self).write(vals)
        vals = dict(vals)
        links = {
            name: vals.pop(name)
            for name in ("tax_2026_id", "tax_2027_id")
            if name in vals
        }
        res = super(AccountTax, self).write(vals) if vals else True
        for tax in self:
            if "tax_2027_id" in links and links["tax_2027_id"] != tax.tax_2027_id.id:
                tax._unlink_tax_2027()
                if links["tax_2027_id"]:
                    tax._link_tax_2027(self.browse(links["tax_2027_id"]))
            if "tax_2026_id" in links and links["tax_2026_id"] != tax.tax_2026_id.id:
                tax.tax_2026_id._unlink_tax_2027()
                if links["tax_2026_id"]:
                    self.browse(links["tax_2026_id"])._link_tax_2027(tax)
        return res

    @api.multi
    def unlink(self):
        self.mapped("tax_2026_id")._unlink_tax_2027()
        return super(AccountTax, self).unlink()

    @api.multi
    def _link_tax_2027(self, new_tax):
        """Link the 2026 code (self) and its 2027 code (new_tax)"""
        self.ensure_one()
        new_tax.ensure_one()
        if self.tax_2027_id == new_tax:
            return
        self._unlink_tax_2027()
        new_tax.tax_2026_id._unlink_tax_2027()
        new_tax.with_context(tax2027_link=True).write(
            {"valid_2027": True, "tax_2026_id": self.id}
        )
        self.with_context(tax2027_link=True).write(
            {
                "valid_2027": False,
                "tax_2027_id": new_tax.id,
                "sequence": self.sequence + SEQUENCE_OFFSET,
            }
        )

    @api.multi
    def _unlink_tax_2027(self):
        """Remove the link from 2026 codes (self) and restore their sequence"""
        for tax in self.filtered("tax_2027_id"):
            tax.tax_2027_id.with_context(tax2027_link=True).write(
                {"tax_2026_id": False}
            )
            tax.with_context(tax2027_link=True).write(
                {
                    "tax_2027_id": False,
                    "sequence": max(tax.sequence - SEQUENCE_OFFSET, 0),
                }
            )

    @api.multi
    def _switch_tax_2027(self, date):
        """Return the same taxes, replaced by the codes valid at the date"""
        is_2027 = str(date)[:10] >= START_2027
        taxes = self.browse()
        for tax in self:
            taxes |= (tax.tax_2027_id if is_2027 else tax.tax_2026_id) or tax
        return taxes

    @api.model
    def _tax_2027_law_field(self):
        return "law_reference"

    @api.multi
    def _get_tax_2027_proposal(self):
        """Return the values proposed for the 2027 code of this tax and the state
        of the translation: see convert_law()"""
        self.ensure_one()
        law, law_state = convert_law(self[self._tax_2027_law_field()])
        name, name_state = convert_law(self.name)
        if name == self.name:
            name = "%s (2027)" % name
        states = {law_state, name_state} - {"none"}
        state = "none" if not states else "check" if "check" in states else "done"
        if self[self._tax_2027_law_field()] and law_state == "none":
            state = "none"
        return {"name": name, "law_reference": law or "", "state": state}

    @api.multi
    def _create_tax_2027(self, name=None, law_reference=None):
        """Create the 2027 code of this tax, or return the existing one"""
        self.ensure_one()
        if self.valid_2027:
            return self
        if self.tax_2027_id:
            return self.tax_2027_id
        proposal = self._get_tax_2027_proposal()
        law_field = self._tax_2027_law_field()
        default = {
            "name": name or proposal["name"],
            law_field: law_reference or proposal["law_reference"],
            "sequence": self.sequence,
        }
        if "parent_tax_ids" in self._fields:
            # Do not add the 2027 code to the groups of the 2026 code
            default["parent_tax_ids"] = [(6, 0, [])]
        if self.children_tax_ids:
            children = self.browse()
            for child in self.children_tax_ids:
                children |= child._create_tax_2027()
            default["children_tax_ids"] = [(6, 0, children.ids)]
        if "rc_sale_tax_id" in self._fields:
            # Reverse charge: 2027 purchase code must use the 2027 sale code.
            # The back link is set by l10n_it_reverse_charge
            default["rc_purchase_tax_id"] = False
            if self.rc_sale_tax_id:
                default["rc_sale_tax_id"] = self.rc_sale_tax_id._create_tax_2027().id
        new_tax = self.copy(default)
        if self._fields["name"].translate:
            for lang, dummy in self.env["res.lang"].get_installed():
                translated = self.with_context(lang=lang)._get_tax_2027_proposal()
                new_tax.with_context(lang=lang).write(
                    {"name": name or translated["name"]}
                )
        self._link_tax_2027(new_tax)
        return new_tax

    @api.model
    def _get_tax_2027_master_fields(self):
        """Fields where taxes are used as default: (model, field)"""
        return [
            ("product.template", "taxes_id"),
            ("product.template", "supplier_taxes_id"),
            ("account.account", "tax_ids"),
            ("account.fiscal.position.tax", "tax_src_id"),
            ("account.fiscal.position.tax", "tax_dest_id"),
            ("res.company", "account_sale_tax_id"),
            ("res.company", "account_purchase_tax_id"),
        ]

    @api.multi
    def _replace_tax_in_masters(self, date):
        """Replace these taxes in products, accounts, fiscal positions and companies
        with the codes valid at the date. Return the number of records changed."""
        count = 0
        for tax in self:
            new_tax = tax._switch_tax_2027(date)
            if new_tax == tax:
                continue
            for model, name in self._get_tax_2027_master_fields():
                Model = self.env.get(model)
                if Model is None or name not in Model._fields:
                    continue
                if "active" in Model._fields:
                    Model = Model.with_context(active_test=False)
                records = Model.search([(name, "in", tax.ids)])
                if Model._fields[name].type == "many2one":
                    records.write({name: new_tax.id})
                else:
                    records.write({name: [(3, tax.id), (4, new_tax.id)]})
                count += len(records)
        return count
