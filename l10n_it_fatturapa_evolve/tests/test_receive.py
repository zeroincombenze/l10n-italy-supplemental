#  License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import os
from base64 import b64encode
from datetime import datetime

import mock

from odoo.modules.module import get_module_resource
from odoo.tests.common import TransactionCase

FILE_NAME = "IT01234567890_FPR03.xml"
UID = "0123456789abcdef"


class FakeResponse(object):
    status_code = 200
    text = ""

    def __init__(self, data):
        self.data = data

    def json(self):
        return self.data


class TestEvolveReceive(TransactionCase):
    def setUp(self):
        super(TestEvolveReceive, self).setUp()
        self.channel = self.env.ref("l10n_it_fatturapa_evolve.sdi_channel_evolve")
        self.channel.write(
            {
                "client_id": "test",
                "client_key": "0123456789abcdef0123456789abcdef",
                "client_company_id": 93,
                "sender_url": "http://localhost/rest/api/v1/",
            }
        )
        self.env.user.company_id.sdi_channel_id = self.channel
        with open(
            get_module_resource("l10n_it_fatturapa_in", "tests", "data", FILE_NAME),
            "rb",
        ) as fd:
            self.content = fd.read()
        self.calls = []

    def evolve_document(self):
        return {
            "Uid": UID,
            "CampiDinamici": [
                {"Nome": "Uid", "Valore": UID},
                {"Nome": "NomeFile", "Valore": FILE_NAME},
                {"Nome": "DataRicezione", "Valore": "2026-07-01T10:30:00"},
            ],
        }

    def fake_post(self, url, headers=None, data=None):
        action = os.path.basename(url)
        self.calls.append(action)
        res = {"EsitoChiamata": 0, "Documenti": [self.evolve_document()]}
        if action == "Recupera":
            res["Files"] = [
                {"Nome": FILE_NAME, "Bytes": b64encode(self.content).decode()}
            ]
        return FakeResponse(res)

    def receive(self):
        self.calls = []
        with mock.patch("requests.post", side_effect=self.fake_post):
            return self.channel.receive_via_evolve()

    def test_receive(self):
        attachments = self.receive()
        self.assertEqual(self.calls, ["Cerca", "Recupera"])
        self.assertEqual(len(attachments), 1)
        self.assertEqual(attachments.name, FILE_NAME)
        self.assertEqual(attachments.evolve_uid, UID)
        self.assertEqual(attachments.company_id, self.channel.company_id)
        # Italian summer time is UTC + 2
        self.assertEqual(
            attachments.e_invoice_received_date, datetime(2026, 7, 1, 8, 30, 0)
        )
        self.assertEqual(attachments.invoices_number, 2)
        # Second run: e-bill is already here, no download
        self.assertFalse(self.receive())
        self.assertEqual(self.calls, ["Cerca"])

    def test_receive_already_uploaded(self):
        attachment = self.env["fatturapa.attachment.in"].create(
            {
                "name": FILE_NAME + ".p7m",
                "datas_fname": FILE_NAME + ".p7m",
                "datas": b64encode(self.content),
            }
        )
        self.assertFalse(self.receive())
        self.assertEqual(attachment.evolve_uid, UID)
        self.assertFalse(self.receive())
        self.assertEqual(self.calls, ["Cerca"])

    def test_receive_error(self):
        with mock.patch(
            "requests.post", return_value=FakeResponse({"EsitoChiamata": 2})
        ):
            self.assertFalse(self.channel.receive_via_evolve())
            self.env["res.company"].receive_all_einvoices()
