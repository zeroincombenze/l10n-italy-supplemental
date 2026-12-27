# -*- coding: utf-8 -*-
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0.html).
"""Translate the law references valid until 2026-12-31 into the references of the
"Testo Unico IVA" (D.Lgs. 10/2026), in force from 2027-01-01.

This file has no dependency on Odoo and it is the same for every Odoo version.
"""

from __future__ import unicode_literals

import re

NEW_LAW = "D.Lgs. 10/2026"
TUIR = "D.Lgs. 117/2026"
START_2027 = "2027-01-01"

# (law, article, comma, letter or number) -> new article. The most detailed key
# wins; when only the article is known, comma and letter are dropped because their
# match is not certain, and the result must be checked by the user.
LAW_MAP = {
    ("633", "1", "", ""): "art. 1",
    ("633", "2", "", ""): "art. 5",
    ("633", "3", "", ""): "art. 10",
    ("633", "4", "", ""): "art. 3",
    ("633", "5", "", ""): "art. 4",
    ("633", "6", "", ""): "art. 24",
    ("633", "6", "5", ""): "art. 24 c.5",
    ("633", "7", "", ""): "art. 2",
    ("633", "7-bis", "", ""): "art. 15",
    ("633", "7-ter", "", ""): "art. 17",
    ("633", "7-quater", "", ""): "art. 18",
    ("633", "7-quinquies", "", ""): "art. 19",
    ("633", "7-sexies", "", ""): "art. 20",
    ("633", "7-septies", "", ""): "art. 22",
    ("633", "7-octies", "", ""): "art. 23",
    ("633", "8", "", ""): "art. 45",
    ("633", "8", "1", "a"): "art. 45 c.1 lett. a)",
    ("633", "8", "1", "b"): "art. 45 c.1 lett. b)",
    ("633", "8", "1", "c"): "art. 45 c.1 lett. d)",
    ("633", "8-bis", "", ""): "art. 48",
    ("633", "9", "", ""): "art. 49",
    ("633", "10", "", ""): "art. 37",
    ("633", "10", "", "8"): "art. 37 c.1 lett. h)",
    ("633", "10", "", "8-bis"): "art. 37 c.1 lett. i)",
    ("633", "10", "", "8-ter"): "art. 37 c.1 lett. l)",
    ("633", "10", "", "18"): "art. 37 c.1 lett. t)",
    ("633", "13", "", ""): "art. 27",
    ("633", "15", "", ""): "art. 29",
    ("633", "16", "", ""): "art. 34",
    ("633", "17", "", ""): "art. 64",
    ("633", "17", "2", ""): "art. 64 c.2",
    ("633", "17", "3", ""): "art. 64 c.3",
    ("633", "17", "4", ""): "art. 64 c.4",
    ("633", "17", "5", ""): "art. 64 c.5",
    ("633", "17", "6", "a"): "art. 64 c.6 lett. a)",
    ("633", "17", "6", "a-bis"): "art. 64 c.6 lett. b)",
    ("633", "17", "6", "a-ter"): "art. 64 c.6 lett. c)",
    ("633", "17-ter", "", ""): "art. 65",
    ("633", "19", "", ""): "art. 56",
    ("633", "19-bis", "", ""): "art. 57",
    ("633", "19-bis1", "", ""): "art. 58",
    ("633", "19-bis2", "", ""): "art. 59",
    ("633", "21", "", ""): "art. 72",
    ("633", "21", "4", "a"): "art. 72 c.4 lett. a)",
    ("633", "21", "4", "b"): "art. 72 c.4 lett. b)",
    ("633", "21", "5", ""): "art. 72 c.5",
    ("633", "21", "6", ""): "art. 72 c.6",
    ("633", "26", "", ""): "art. 92",
    ("633", "34", "", ""): "art. 133",
    ("633", "36", "", ""): "art. 63",
    ("633", "36-bis", "", ""): "art. 94",
    ("633", "38-quater", "", ""): "art. 51",
    ("633", "71", "", ""): "art. 50",
    ("633", "72", "", ""): "art. 52",
    ("633", "74", "", ""): "art. 139",
    ("633", "74", "1", ""): "art. 139 c.1",
    ("633", "74", "7", ""): "art. 139 c.7",
    ("633", "74", "8", ""): "art. 139 c.8",
    ("633", "74", "7-8", ""): "art. 139 c.7-8",
    ("633", "74-ter", "", ""): "art. 141",
    ("331", "38", "", ""): "art. 8",
    ("331", "40", "", ""): "art. 16",
    ("331", "41", "", ""): "art. 39",
    ("331", "42", "", ""): "art. 42",
    ("331", "46", "", ""): "art. 97",
    ("331", "47", "", ""): "art. 98",
    ("331", "50-bis", "", ""): "art. 53",
    ("331", "58", "", ""): "art. 43",
    ("41", "36", "", ""): "art. 143",
    ("41", "40-bis", "", ""): "art. 148",
    ("83", "32-bis", "", ""): "art. 132",
}
# Laws which are not replaced by the Testo Unico IVA but by another one
FLAT_MAP = {
    ("190", "1"): "artt. 232-243 " + TUIR,
}
LAW_YEARS = {
    "633": ("72", "1972"),
    "331": ("93", "1993"),
    "41": ("95", "1995"),
    "83": ("12", "2012"),
    "190": ("14", "2014"),
}

SUPPL = r"bis1|bis2|bis|ter|quater|quinquies|quinques|sexies|septies|octies"
RE_CITATION = re.compile(
    r"\bart(?:t|icolo|icoli)?[ .]*"
    r"(?P<art>\d+)(?:[ -]?(?P<sup>%(sup)s)\b)?(?!\d)"
    r"(?:[ ,.\-/]*(?:comma|commi|co|c)[ .]*"
    r"(?P<com>\d+(?:-(?:bis|ter)\b)?(?:\s*(?:-|/|\be\b)\s*\d+)?))?"
    r"(?:[ ,.\-/]*(?:nr|num|n)[ .]*(?P<num>\d+(?:[ -]?(?:%(sup)s)\b)?)\)?)?"
    r"(?:[ ,.\-/]*(?:lettera|lett|let|l)[ .]*"
    r"(?P<let>[a-z](?:[ -](?:bis|ter|quater)\b)?)(?![a-z])\)?)?"
    r"(?:[ ,\-/(]*(?:del |della |dello )?"
    r"(?P<kind>D\.?\s*P\.?\s*R|D\.?\s*Lgs|D\.?\s*L|Legge|L)[ .]*(?:n[ .]*)?"
    r"(?P<law>\d+)(?:\s*/\s*(?P<year>\d{2,4}))?)?" % {"sup": SUPPL},
    re.I | re.U,
)
# Citations of more articles, i.e. "artt. 41-42", "artt. da 7 a 7-septies"
RE_MULTI = re.compile(
    r"\bart(?:t|icoli)?[ .]*(?:da\s+\d|\d+(?:[ -]?(?:%s)\b)?\s*(?:-|,|/|\be\b)\s*\d)"
    % SUPPL,
    re.I | re.U,
)


def _norm(text):
    text = re.sub(r"\s+", "-", (text or "").strip().lower())
    return text.replace("quinques", "quinquies")


def _norm_comma(text):
    return re.sub(r"\s*(?:-|/|\be\b)\s*(?=\d)", "-", (text or "").strip().lower())


def _convert(match):
    """Return (new citation or None, certain)"""
    law = match.group("law")
    kind = re.sub(r"[ .]", "", match.group("kind") or "").lower()
    year = match.group("year")
    if law:
        if kind == "dlgs" and law in ("10", "117") and year in ("26", "2026"):
            # Already a 2027 reference
            return match.group(0), True
        if kind == "dlgs" or law not in LAW_YEARS:
            return None, False
        if year and year not in LAW_YEARS[law]:
            return None, False
    certain = bool(law)
    law = law or "633"
    art = match.group("art")
    if match.group("sup"):
        art = "%s-%s" % (art, _norm(match.group("sup")))
    if (law, art) in FLAT_MAP:
        return FLAT_MAP[(law, art)], certain
    comma = _norm_comma(match.group("com"))
    detail = _norm(match.group("let") or match.group("num"))
    if art == "10" and law == "633" and comma == "1":
        # Article 10 is quoted both as "n. 18" and as "c. 1 n. 18"
        comma = ""
    if art == "8" and law == "633" and detail and not comma:
        comma = "1"
    new = LAW_MAP.get((law, art, comma, detail))
    if not new:
        new = LAW_MAP.get((law, art, "", ""))
        certain = False
    if not new:
        return None, False
    return "%s %s" % (new, NEW_LAW), certain


def convert_law(text):
    """Translate every citation of a text.

    Args:
        text (str): text with law references, i.e. "N.I. art. 8 c.1 lett. a DPR 633/72"

    Returns:
        A tuple (text, state) where state is:
        * "done": all the references are translated with certainty
        * "check": translated, but the user must check the result
        * "none": nothing translated; the original text is returned
    """
    if not text or RE_MULTI.search(text):
        return text, "none"
    state = {"found": False, "certain": True, "failed": False}

    def replace(match):
        new, certain = _convert(match)
        if new is None:
            state["failed"] = True
            return match.group(0)
        state["found"] = True
        state["certain"] = state["certain"] and certain
        if match.group(0)[0].isupper():
            new = new[0].upper() + new[1:]
        return new

    new_text = RE_CITATION.sub(replace, text)
    if not state["found"] or state["failed"] or new_text == text:
        return text, "none"
    return new_text, "done" if state["certain"] else "check"
