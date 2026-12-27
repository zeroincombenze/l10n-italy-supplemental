# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0.html).
from __future__ import unicode_literals

from odoo.tests.common import TransactionCase

from ..law2027 import convert_law


class TestLaw2027(TransactionCase):
    def test_done(self):
        for old, new in (
            ("Art. 15 DPR 633/1972", "Art. 29 D.Lgs. 10/2026"),
            (
                "N.I. art. 8 c.1 lett. a DPR 633/72",
                "N.I. art. 45 c.1 lett. a) D.Lgs. 10/2026",
            ),
            (
                "Art. 8, c.1, lett.c - D.P.R. 633/1972",
                "Art. 45 c.1 lett. d) D.Lgs. 10/2026",
            ),
            (
                "art. 17 c. 6 lett. a-ter) DPR 633/72",
                "art. 64 c.6 lett. c) D.Lgs. 10/2026",
            ),
            ("Art. 74 c. 7 e 8 DPR 633/72", "Art. 139 c.7-8 D.Lgs. 10/2026"),
            ("Art. 41 D.L. n. 331/1993", "Art. 39 D.Lgs. 10/2026"),
            ("Art. 7ter, DPR 633/1972", "Art. 17 D.Lgs. 10/2026"),
            (
                "Forf. art.1, c.54-89, L. 190/2014",
                "Forf. artt. 232-243 D.Lgs. 117/2026",
            ),
        ):
            self.assertEqual(convert_law(old), (new, "done"))

    def test_check(self):
        # No law, or comma without a certain match
        for old, new in (
            ("Esente art. 10", "Esente art. 37 D.Lgs. 10/2026"),
            ("Art. 17 c.6 lett. b DPR 633/72", "Art. 64 D.Lgs. 10/2026"),
        ):
            self.assertEqual(convert_law(old), (new, "check"))

    def test_none(self):
        # Ranges, other laws, 2027 references and plain names are never changed
        for text in (
            "Artt. 41-42 DL 331/93",
            "artt. da 7 a 7-septies del DPR 633/72",
            "Art. 5 L. 413/1991",
            "Escluso art. 17 D.Lgs. 10/2026",
            "IVA 22%",
            "",
            False,
        ):
            self.assertEqual(convert_law(text), (text, "none"))
