# -*- coding: utf-8 -*-
#
# Copyright 2018-26 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
"""Send to SdI tests

Regression tests on send and receive xml files run against Evolve Simulator:
start it with tests/before_test.sh and stop it with tests/after_test.sh.
Without simulator these tests are skipped.
"""

import logging
import os
from contextlib import contextmanager
from base64 import b64decode, b64encode

import requests

from .testenv import MainTest as SingleTransactionCase

_logger = logging.getLogger(__name__)
MODULE_LOGGER = "odoo.addons.l10n_it_einvoice_send2sdi.models.attachment"


class _DropErrors(logging.Filter):
    """Python 2.7 requires a Filter object (a function has no .filter)."""

    def filter(self, record):
        return record.levelno < logging.ERROR


@contextmanager
def expected_errors():
    """Drop the ERROR records the module logs on purpose when the simulator fails.

    The test runner marks the whole run as failed when the log holds an ERROR line.
    """
    logger = logging.getLogger(MODULE_LOGGER)
    flt = _DropErrors()
    logger.addFilter(flt)
    try:
        yield
    finally:
        logger.removeFilter(flt)


TEST_ITALY_ADE_SENDER = {
    "l10n_it_einvoice_base.einvoice_json": {
        "max_invoices_ctr": 1000,
    },
}
TEST_SETUP_LIST = [
    "italy.ade.sender",
]

SIM_URL = "http://%s:%s" % (
    os.environ.get("EVOLVE_SIM_HOST", "127.0.0.1"),
    os.environ.get("EVOLVE_SIM_PORT", "5099"),
)
# Simulator default credentials
CLIENT_ID = "test.odoo@zeroincombenze.it"
CLIENT_KEY = "0123456789abcdef0123456789abcdef"
COMPANY_ID = "93"
ARCHIVE_OUT, ARCHIVE_IN, ARCHIVE_SENT = 1, 2, 3

INVOICE_XML = """<?xml version="1.0" encoding="UTF-8"?>
<p:FatturaElettronica versione="FPR12"
    xmlns:p="http://ivaservizi.agenziaentrate.gov.it/docs/xsd/fatture/v1.2">
  <FatturaElettronicaHeader/>
  <FatturaElettronicaBody>
    <DatiGenerali>
      <DatiGeneraliDocumento>
        <TipoDocumento>TD01</TipoDocumento>
        <Divisa>EUR</Divisa>
        <Data>%(date)s</Data>
        <Numero>%(number)s</Numero>
      </DatiGeneraliDocumento>
    </DatiGenerali>
  </FatturaElettronicaBody>
</p:FatturaElettronica>
"""


def sim(method, path, **kwargs):
    response = requests.request(
        method, SIM_URL + "/sim/api" + path, timeout=10, **kwargs
    )
    response.raise_for_status()
    return response.json()


def sim_documents(archive, number=None):
    return [
        doc
        for doc in sim("GET", "/documents", params={"archive": archive})
        if not number or doc["number"] == number
    ]


class TestSdi(SingleTransactionCase):

    def setUp(self):
        super(TestSdi, self).setUp()
        # Add following statement just for get debug information
        self.debug_level = 0
        data = {"TEST_SETUP_LIST": TEST_SETUP_LIST}
        for resource in TEST_SETUP_LIST:
            item = "TEST_%s" % resource.upper().replace(".", "_")
            data[item] = globals()[item]
        self.declare_all_data(data)  # TestEnv swallows the data
        self.setup_env()  # Create test environment

    def tearDown(self):
        super(TestSdi, self).tearDown()
        if os.environ.get("ODOO_COMMIT_TEST", ""):  # pragma: no cover
            # Save test environment, so it is available to dump
            self.env.cr.commit()  # pylint: disable=invalid-commit
            _logger.info("✨ Test data committed")

    # --------------------------------------------------------------------------
    # Helpers
    # --------------------------------------------------------------------------
    def simulator_running(self):
        try:
            sim("GET", "/settings")
        except requests.RequestException:
            return False
        return True

    def setup_evolve(self):
        """Clean simulator and set the channel; every test starts from here"""
        sim("POST", "/reset")
        sim("PUT", "/settings", json={"FAULT": ""})
        self.channel = self.resource_browse("l10n_it_einvoice_base.einvoice_json")
        # used_invoices_ctr > 0: no count_xml_invoice() and no cr.commit()
        self.channel.write(
            {
                "sender_url": SIM_URL + "/rest/api/v1/",
                "client_id": CLIENT_ID,
                "client_key": CLIENT_KEY,
                "sender_company_id": COMPANY_ID,
                "param1": str(ARCHIVE_OUT),
                "param2": str(ARCHIVE_IN),
                "param3": str(ARCHIVE_SENT),
                "param4": False,
                "param5": False,
                "max_invoices_ctr": 1000,
                "used_invoices_ctr": 1,
                "trace": True,
            }
        )
        self.env.user.company_id.einvoice_sender_id = self.channel
        self.invoice = self.env.ref("l10n_generic_coa.demo_invoice_1")
        self.drop_attachment_out()

    def drop_attachment_out(self):
        att = self.invoice.fatturapa_attachment_out_id
        if att:
            self.invoice.fatturapa_attachment_out_id = False
            att.state = "ready"
            att.unlink()

    def create_attachment_out(self, content=None):
        invoice = self.invoice
        self.drop_attachment_out()
        if content is None:
            content = INVOICE_XML % {
                "number": invoice.number,
                "date": invoice.date_invoice,
            }
        fname = "IT02780790107_%s.xml" % invoice.number[-5:].replace("/", "")
        att = self.env["fatturapa.attachment.out"].create(
            {"name": fname, "datas_fname": fname, "datas": b64encode(content)}
        )
        invoice.fatturapa_attachment_out_id = att
        return att

    def send(self, att):
        att.send_einvoice()
        self.assertEqual(att.state, "sent", att.last_sdi_response)
        docs = sim_documents(ARCHIVE_SENT, self.invoice.number)
        self.assertEqual(len(docs), 1)
        return docs[0]

    def sdi_workflow(self, doc, outcome=None):
        """Let SdI deliver the document and give the outcome"""
        if outcome:
            sim("PATCH", "/documents/%d" % doc["id"], json={"outcome": outcome})
        while doc["step"] < 2:
            doc = sim("POST", "/documents/%d/advance" % doc["id"])
        return doc

    # --------------------------------------------------------------------------
    # Tests
    # --------------------------------------------------------------------------
    def _test_counters(self):
        _logger.info("🎺 Testing available invoices")
        channel = self.resource_browse("l10n_it_einvoice_base.einvoice_json")
        channel._compute_available()
        self.assertEqual(990, channel.avail_invoices_ctr)

    def _test_send_delivered(self):
        _logger.info("🎺 Testing send xml -> Ricevuta di consegna")
        self.setup_evolve()
        att = self.create_attachment_out()
        doc = self.send(att)
        self.assertTrue(att.sending_date)
        self.assertEqual(self.channel.used_invoices_ctr, 2)
        # Odoo 10 sends base64 split in lines: file must arrive unchanged
        self.assertTrue(doc["xml_valid"])
        self.assertEqual(doc["file_name"], att.name)
        self.assertEqual(
            doc["date"][:10], self.invoice.date or self.invoice.date_invoice
        )

        # SdI not answered yet
        att.send_verify()
        self.assertEqual(att.state, "sent")

        self.sdi_workflow(doc)
        att.send_verify()
        self.assertEqual(att.state, "validated")
        self.assertIn("Ricevuta di consegna", att.last_sdi_response)

    def _test_send_twice(self):
        _logger.info("🎺 Testing send of delivered xml is not repeated")
        self.setup_evolve()
        att = self.create_attachment_out()
        self.sdi_workflow(self.send(att))
        att.state = "ready"
        att.send_einvoice()
        self.assertEqual(att.state, "validated")
        self.assertEqual(len(sim_documents(ARCHIVE_SENT, self.invoice.number)), 1)

    def _test_send_outcomes(self):
        _logger.info("🎺 Testing send xml -> SdI outcomes")
        for outcome, state in (
            ("Notifica di scarto", "rejected"),
            # No VAT partner: final workflow, invoice is delivered
            ("Notifica di mancata consegna", "validated"),
            ("Notifica di esito: documento accettato", "accepted"),
            ("Notifica di esito: documento rifiutato dalla PA", "discarted"),
        ):
            self.setup_evolve()
            att = self.create_attachment_out()
            self.sdi_workflow(self.send(att), outcome=outcome)
            att.send_verify()
            self.assertEqual(att.state, state, "%s -> %s" % (outcome, att.state))

    def _test_send_invalid_xml(self):
        _logger.info("🎺 Testing send invalid xml -> validation error")
        self.setup_evolve()
        att = self.create_attachment_out(content="<NoFatturaPA/>")
        doc = self.sdi_workflow(self.send(att))
        self.assertFalse(doc["xml_valid"])
        self.assertFalse(sim_documents(ARCHIVE_OUT, self.invoice.number))
        att.send_verify()
        self.assertEqual(att.state, "rejected")

    def _test_send_faults(self):
        _logger.info("🎺 Testing send with service errors")
        self.setup_evolve()
        att = self.create_attachment_out()
        for fault in ("http500", "esito1", "auth"):
            sim("PUT", "/settings", json={"FAULT": fault})
            att.state = "ready"
            with expected_errors():
                att.send_einvoice()
            self.assertEqual(att.state, "sender_error", fault)
        sim("PUT", "/settings", json={"FAULT": ""})
        self.assertFalse(sim_documents(ARCHIVE_SENT))

    def _test_send_wrong_key(self):
        _logger.info("🎺 Testing send with wrong Client Key")
        self.setup_evolve()
        self.channel.client_key = "abcdefghijklmnopabcdefghijklmnop"
        att = self.create_attachment_out()
        with expected_errors():
            att.send_einvoice()
        self.assertEqual(att.state, "sender_error")
        self.assertFalse(sim_documents(ARCHIVE_SENT))
        calls = sim("GET", "/calls")
        self.assertEqual(calls[0]["esito"], 2)

    def _test_receive(self):
        _logger.info("🎺 Testing receive xml")
        self.setup_evolve()
        fname = "IT02780790107_FPR03.xml"
        with open(os.path.join(os.path.dirname(__file__), "data", fname)) as fd:
            content = fd.read()
        doc = sim(
            "POST",
            "/inbox",
            json={
                "xml": content.decode("utf-8"),
                "file_name": fname,
                "company_id": int(COMPANY_ID),
            },
        )
        attach_model = self.env["fatturapa.attachment.in"]
        attach_model.import_xml_invoice()
        att = attach_model.search([("uid", "=", doc["uid"])])
        self.assertEqual(len(att), 1)
        self.assertEqual(att.name, fname)
        self.assertEqual(b64decode(att.datas), content)
        self.assertTrue(att.e_invoice_received_date)
        self.assertEqual(att.xml_supplier_id.vat, "IT02780790107")
        self.assertEqual(self.channel.used_invoices_ctr, 2)
        self.assertTrue(sim_documents(ARCHIVE_IN)[0]["downloaded_at"])

        # Downloaded file is not imported again
        attach_model.import_xml_invoice()
        self.assertEqual(len(attach_model.search([("uid", "=", doc["uid"])])), 1)
        self.assertEqual(self.channel.used_invoices_ctr, 2)

    def _test_count_invoices(self):
        _logger.info("🎺 Testing count of sent and received invoices")
        self.setup_evolve()
        sim(
            "POST",
            "/inbox",
            json={
                "xml": INVOICE_XML % {"number": "A1", "date": "2026-11-01"},
                "company_id": int(COMPANY_ID),
            },
        )
        self.sdi_workflow(self.send(self.create_attachment_out()))
        self.channel.count_xml_invoice()
        self.assertEqual(self.channel.used_invoices_ctr, 2)
        self.assertEqual(self.channel.avail_invoices_ctr, 1000 - 2 - 10)

    def test_sdi(self):
        ##########################################################################
        # MAIN TEST - Evolve tests require Evolve Simulator: see before_test.sh
        ##########################################################################
        self._test_counters()

        if not self.simulator_running():
            _logger.warning(
                "⚠ Evolve Simulator not running at %s: tests skipped!" % SIM_URL
            )
            return
        _logger.info("🎺🎺 Starting Evolve tests on %s ..." % SIM_URL)
        self._test_send_delivered()
        self._test_send_twice()
        self._test_send_outcomes()
        self._test_send_invalid_xml()
        self._test_send_faults()
        self._test_send_wrong_key()
        self._test_receive()
        self._test_count_invoices()
        sim("POST", "/reset")
