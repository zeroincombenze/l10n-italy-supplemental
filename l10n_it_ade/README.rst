============================================================================
|icon| Agenzia delle Entrate (italian IRS)/Agenzia delle Entrate 10.0.0.3.11
============================================================================

**Codes & Definitions from IRS**

.. |icon| image:: https://raw.githubusercontent.com/zeroincombenze/l10n-italy-supplemental/10.0/l10n_it_ade/static/description/icon.png


.. contents::



Overview | Panoramica
=====================

|en| This module has no specific function for End-user.

It defines the structures by Italian IRS (Tax Authority) to manage
all fiscal communications.
Inside there are xml schema files used by FatturaPA, EInvoice and VAT settlement.

This module requires `PyXB 1.2.5 <http://pyxb.sourceforge.net/>`__ or `PyXB 1.2.6 <http://pyxb.sourceforge.net/>`__

This code partially inherits some parts from *l10n_it_account*
and *l10n_it_fiscal_document_type* of OCA.


|it| Questo modulo non ha funzioni specifiche per l'utente finale.
Contiene dati e definizioni come stabilito dall'Agenzia delle Entrate
All'interno sono presenti gli schemi xml usati da FatturaPA,
Fattura Elettronica B2B, Liquidazione IVA elettronica e Comunicazione IVA.

Destinatari
-----------

Tutti i soggetti passivi IVA in regime


Normativa e prassi
------------------

* `DPR 633/72 <https://www.gazzettaufficiale.it/eli/id/1972/11/11/072U0633/sg>`__
* `DL 331/93 <https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=1993-12-07&amp;atto.codiceRedazionale=093A6723&amp;elenco30giorni=false>`__
* `DL 41/95 <https://www.gazzettaufficiale.it/atto/serie_generale/caricaDettaglioAtto/originario?atto.dataPubblicazioneGazzetta=1995-02-23&amp;atto.codiceRedazionale=095G0076&amp;elenco30giorni=false>`__

Tutti i moduli che generano file xml dipendenti dallo schema dell'Agenzia delle Entrate
devono dichiare il modulo `l10n_it_ade <https://github.com/zeroincombenze/l10n-italy-supplemental/tree/10.0/l10n_it_ade>`__
come dipendenza.

Questo modulo eredita alcune parti di codice dai moduli *l10n_it_account*
e *l10n_it_fiscal_document_type* di OCA.


|thumbnail|

.. |thumbnail| image:: https://raw.githubusercontent.com/zeroincombenze/l10n-italy-supplemental/10.0/l10n_it_ade/static/description/description.png


Features | Caratteristiche
--------------------------

+--------------------------------------------+----------+-----+----------------------------------------------+
| Description | Descrizione                  | Z0incomb | OCA | Note(s)                                      |
+--------------------------------------------+----------+-----+----------------------------------------------+
| Fiscal Invoice Type | Tipo fattura fiscale | ✅       | ✅  | Codifica tipo di fattura come da AdE         |
+--------------------------------------------+----------+-----+----------------------------------------------+
| N/A | Codice Carica                        | ✅       | ✅  | Codifica codice carica come da AdE           |
+--------------------------------------------+----------+-----+----------------------------------------------+
| Tax Nature | Natura fiscale dell'IVA       | ✅       | ✅  | Codifica natura fiscale dell'IVA come da AdE |
+--------------------------------------------+----------+-----+----------------------------------------------+
| N/A | Codici Assosoftware                  | ✅       | ❌  | Codifica per interscambio                    |
+--------------------------------------------+----------+-----+----------------------------------------------+



Certifications | Certificazioni
-------------------------------

Logo | Logo,Certification | Certificazione,Date,Expiration date,Notes(s)
|xml\_schema|,`ISO + Agenzia delle Entrate <http://www.agenziaentrate.gov.it/wps/content/Nsilib/Nsi/Strumenti/Specifiche+tecniche/Specifiche+tecniche+comunicazioni/Fatture+e+corrispettivi+ST/>`__,01-06-2017,31-12-2026,Validazione contro schema xml
|FatturaPA|,`FatturaPA <https://www.agenziaentrate.gov.it/wps/content/Nsilib/Nsi/Schede/Comunicazioni/Fatture+e+corrispettivi/Fatture+e+corrispettivi+ST/ST+invio+di+fatturazione+elettronica/?page=schedecomunicazioni/>`__,01-06-2017,31-12-2026,Controllo tramite sito Agenzia delle Entrate



Configuration | Configurazione
------------------------------

☰ Accounting > Configuration > Accounting > Tax Authority definition > Tax Nature

☰ Accounting > Configuration > Accounting > Tax Authority definition > Invoice Type

☰ Accounting > Configuration > Accounting > Tax Authority definition > Codici Carica



Getting started | Primi passi
=============================

|Try Me|


Prerequisites | Prerequisiti
----------------------------

* python 2.7+ (best 2.7.5+)
* postgresql 9.2+ (best 9.5)

::

    cd $HOME
    # Follow statements activate deployment, installation and upgrade tools
    cd $HOME
    [[ ! -d ./tools ]] && git clone https://github.com/zeroincombenze/tools.git
    cd ./tools
    ./install_tools.sh -pUT
    source $HOME/devel/activate_tools



Installation | Installazione
----------------------------

+---------------------------------+------------------------------------------+
| |en|                            | |it|                                     |
+---------------------------------+------------------------------------------+
| These instructions are just an  | Istruzioni di esempio valide solo per    |
| example; use on Linux CentOS 7+ | distribuzioni Linux CentOS 7+,           |
| Ubuntu 14+ and Debian 8+        | Ubuntu 14+ e Debian 8+                   |
|                                 |                                          |
| Installation is built with:     | L'installazione è costruita con:         |
+---------------------------------+------------------------------------------+
| `Zeroincombenze Tools <https://zeroincombenze-tools.readthedocs.io/>`__ |
+---------------------------------+------------------------------------------+
| Suggested deployment is:        | Posizione suggerita per l'installazione: |
+---------------------------------+------------------------------------------+
| $HOME/10.0 |
+----------------------------------------------------------------------------+

::

    # Odoo repository installation; OCB repository must be installed
    deploy_odoo clone -r l10n-italy-supplemental -b 10.0 -G zero -p $HOME/10.0
    # Upgrade virtual environment
    vem amend $HOME/10.0/venv_odoo



Upgrade | Aggiornamento
-----------------------

::

    deploy_odoo update -r l10n-italy-supplemental -b 10.0 -G zero -p $HOME/10.0
    vem amend $HOME/10.0/venv_odoo
    # Adjust following statements as per your system
    sudo systemctl restart odoo



Support | Supporto
------------------

|Zeroincombenze| This module is supported by the `SHS-AV s.r.l. <https://www.zeroincombenze.it/>`__



Get involved | Ci mettiamo in gioco
===================================

Bug reports are welcome! You can use the issue tracker to report bugs,
and/or submit pull requests on `GitHub Issues
<https://github.com/zeroincombenze/l10n-italy-supplemental/issues>`_.

In case of trouble, please check there if your issue has already been reported.



Known issues | Roadmap
----------------------

This module is incompatible with:

* l10n_it_account_tax_kind
* l10n_it_causali_pagamento
* l10n_it_fiscal_document_type
* l10n_it_fiscal_payment_term
* l10n_it_esigibilita_iva
* l10n_it_fatturapa



Proposals for enhancement
-------------------------

|en| If you have a proposal to change this module, you may want to send an email to <cc@shs-av.com> for initial feedback.
An Enhancement Proposal may be submitted if your idea gains ground.

|it| Se hai proposte per migliorare questo modulo, puoi inviare una mail a <cc@shs-av.com> per un iniziale contatto.



ChangeLog History | Cronologia modifiche
----------------------------------------

10.0.0.3.11 (2026-12-27)
~~~~~~~~~~~~~~~~~~~~~~~~

* [REF] Model italy.ade.tax.nature replaced by OCA model account.tax.kind (module l10n_it_account_tax_kind) / Modello italy.ade.tax.nature sostituito dal modello OCA account.tax.kind
* [IMP] Update stops if both old and new tables of tax natures exist / L'aggiornamento si ferma se esistono sia la vecchia che la nuova tabella delle nature
* [QUA] Test coverage 64% (177: 64+113) [38 TestPoints] - quality rating 53 (target 100)
* [IMP] Old external references l10n_it_ade.n* still work / I vecchi riferimenti esterni l10n_it_ade.n* restano validi

10.0.0.3.10 (2026-10-10)
~~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Fiscal document TD29 / Documento fiscale TD29
* [IMP] New account tax mapping / Associazione conto IVA vendite acquisti su codice
* [IMP] Fiscal document type moved from l10n_it_einvoice_base / Documento fiscale 
* [QUA] Test coverage 65% (190: 66+124) [38 TestPoints] - quality rating 53 (target 100)



Credits | Ringraziamenti
========================

Copyright
---------

Odoo is a trademark of `Odoo S.A. <https://www.odoo.com/>`__ (formerly OpenERP)


Authors | Autori
----------------

* `Zeroincombenze srls <https://www.zeroincombenze.it>`__



Contributors | Partecipanti
---------------------------

* `Antonio Maria Vigliotti <antoniomaria.vigliotti@gmail.com>`__



Acknowledges | Riconoscimenti
-----------------------------

* `Davide Corio <info@davidecorio.com>`__
* `Lorenzo Battistini <lorenzo.battistini@agilebg.com>`__
* `Alex Comba <alex.comba@agilebg.com>`__
* `Sergio Zanchetta <https://github.com/primes2h>`__



Maintainer | Manutenzione
-------------------------

* `Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>`__



----------------

|en| **zeroincombenze®** is a trademark of `SHS-AV s.r.l. <https://www.shs-av.com/>`__
which distributes and promotes ready-to-use **Odoo** on own cloud infrastructure.
`Zeroincombenze® distribution of Odoo <https://www.zeroincombenze.it/>`__
is mainly designed to cover Italian law and markeplace.

|it| **zeroincombenze®** è un marchio registrato da `SHS-AV s.r.l. <https://www.shs-av.com/>`__
che distribuisce e promuove **Odoo** pronto all'uso sulla propria infrastuttura.
La distribuzione `Zeroincombenze® <https://www.zeroincombenze.it/>`__ è progettata per le esigenze del mercato italiano.


|
|

This module is part of l10n-italy-supplemental project.

Last Update / Ultimo aggiornamento: 2026-12-27

.. |Maturity| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :target: https://odoo-community.org/page/development-status
    :alt: 
.. |license gpl| image:: https://img.shields.io/badge/licence-LGPL--3-7379c3.svg
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3
.. |license opl| image:: https://img.shields.io/badge/licence-OPL-7379c3.svg
    :target: https://www.odoo.com/documentation/user/14.0/legal/licenses/licenses.html
    :alt: License: OPL
.. |Try Me| image:: https://www.zeroincombenze.it/wp-content/uploads/ci-ct/prd/button-try-it-10.svg
    :target: https://erp10.zeroincombenze.it
    :alt: Try Me
.. |Zeroincombenze| image:: https://avatars0.githubusercontent.com/u/6972555?s=460&v=4
   :target: https://www.zeroincombenze.it/
   :alt: Zeroincombenze
.. |en| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/flags/en_US.png
   :target: https://www.facebook.com/Zeroincombenze-Software-gestionale-online-249494305219415/
.. |it| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/flags/it_IT.png
   :target: https://www.facebook.com/Zeroincombenze-Software-gestionale-online-249494305219415/
.. |check| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/check.png
.. |no_check| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/no_check.png
.. |menu| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/menu.png
.. |right_do| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/right_do.png
.. |exclamation| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/exclamation.png
.. |warning| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/warning.png
.. |same| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/same.png
.. |late| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/late.png
.. |halt| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/halt.png
.. |info| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/info.png
.. |xml_schema| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/certificates/iso/icons/xml-schema.png
   :target: https://github.com/zeroincombenze/grymb/blob/master/certificates/iso/scope/xml-schema.md
.. |DesktopTelematico| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/certificates/ade/icons/DesktopTelematico.png
   :target: https://github.com/zeroincombenze/grymb/blob/master/certificates/ade/scope/Desktoptelematico.md
.. |FatturaPA| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/certificates/ade/icons/fatturapa.png
   :target: https://github.com/zeroincombenze/grymb/blob/master/certificates/ade/scope/fatturapa.md
