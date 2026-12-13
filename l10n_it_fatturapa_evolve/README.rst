=============================================================
|icon| ITA - Fattura elettronica - Supporto Evolve 12.0.1.0.3
=============================================================

**Invio e ricezione fatture elettroniche tramite Evolve**

.. |icon| image:: https://raw.githubusercontent.com/zeroincombenze/l10n-italy-supplemental/12.0/l10n_it_fatturapa_evolve/static/description/icon.png


.. contents::



Overview | Panoramica
=====================

|en| This module exchanges e-invoices with SdI through the Evolve portal (web service).

* Customer e-invoices are sent to the portal and their SdI state is checked every hour
* Supplier e-bills received by the portal are downloaded every hour


|it| Questo modulo scambia le fatture elettroniche con lo SdI tramite il portale Evolve
(web service).

* Le fatture elettroniche clienti sono inviate al portale e il loro stato SdI è
  verificato ogni ora
* Le fatture elettroniche fornitori ricevute dal portale sono scaricate ogni ora


|thumbnail|

.. |thumbnail| image:: https://raw.githubusercontent.com/zeroincombenze/l10n-italy-supplemental/12.0/l10n_it_fatturapa_evolve/static/description/


Configuration | Configurazione
------------------------------

☰ Invoicing > Configuration > Accounting > ES Channels

Values:

* ES channel type = Evolve (Web service)
* Client ID = *Supplied by Evolve*
* Client Key = *Supplied by Evolve*
* Company ID of client = *Supplied by Evolve*
* Sender URL = https://www.certdoc.it/rest/api/v1/
* Archive # to send = *Evolve sent archive* (default 3)
* Archive # sent = *Evolve out archive* (default 1)
* Archive # to receive = *Evolve in archive* (default 2)
* # days for search = supplier e-bills received by Evolve in these last days are
  downloaded (default 60)

The channel must be set as ES channel of the company:

☰ Invoicing > Configuration > Settings > Electronic Invoices > ES channel

Supplier e-bills are created by the user set in "E-bill creator" of the same page.

The scheduled action "Receive supplier e-invoices" downloads the supplier e-bills
every hour:

☰ Settings > Technical > Automation > Scheduled Actions



Usage | Utilizzo
----------------

Supplier e-bills are downloaded from Evolve every hour and are listed in:

☰ Invoicing > Purchases > Electronic Bill > Incoming E-bill Files

To download them at once:

☰ Invoicing > Configuration > Accounting > ES Channels > *CHANNEL* > [`Receive e-bills`]

Every e-bill is downloaded just once: the field "Evolve UID" of the e-bill file
holds the identifier of the document in the portal. An e-bill file with the same
name (signed or not) is never downloaded again.



Getting started | Primi passi
=============================

|Try Me|


Prerequisites | Prerequisiti
----------------------------

* python 3.7
* postgresql 9.6+ (best 10.0+)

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
| $HOME/12.0 |
+----------------------------------------------------------------------------+

::

    # Odoo repository installation; OCB repository must be installed
    deploy_odoo clone -r l10n-italy-supplemental -b 12.0 -G zero -p $HOME/12.0
    # Upgrade virtual environment
    vem amend $HOME/12.0/venv_odoo



Upgrade | Aggiornamento
-----------------------

::

    deploy_odoo update -r l10n-italy-supplemental -b 12.0 -G zero -p $HOME/12.0
    vem amend $HOME/12.0/venv_odoo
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



Proposals for enhancement
-------------------------

|en| If you have a proposal to change this module, you may want to send an email to <cc@shs-av.com> for initial feedback.
An Enhancement Proposal may be submitted if your idea gains ground.

|it| Se hai proposte per migliorare questo modulo, puoi inviare una mail a <cc@shs-av.com> per un iniziale contatto.



ChangeLog History | Cronologia modifiche
----------------------------------------

12.0.1.0.3 (2026-12-13)
~~~~~~~~~~~~~~~~~~~~~~~

* [QUA] Test coverage 49% (311: 159+152) [0 TestPoints] - quality rating 31 (target 100)
* [NEW] Receive supplier e-bills from Evolve portal (scheduled and by button)

12.0.1.0.2 (2026-11-04)
~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] Sent e-invoice marked as sender error, so it had to be checked and sent again
* [FIX] Multiple e-invoices: sending stopped after the first success instead of on error
* [FIX] Network error while calling Evolve crashed the send
* [FIX] Authentication header failed with pycryptodome: padded token passed as str

12.0.1.0.0 (2026-03-10)
~~~~~~~~~~~~~~~~~~~~~~~
* [QUA] Test coverage 100% (5: 0+5) [0 TestPoints] - quality rating 57 (target 100)

* Initial implementation / Implementazione iniziale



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

Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>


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

Last Update / Ultimo aggiornamento: 2026-12-13

.. |Maturity| image:: https://img.shields.io/badge/maturity-Alfa-black.png
    :target: https://odoo-community.org/page/development-status
    :alt: 
.. |license gpl| image:: https://img.shields.io/badge/licence-LGPL--3-7379c3.svg
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3
.. |license opl| image:: https://img.shields.io/badge/licence-OPL-7379c3.svg
    :target: https://www.odoo.com/documentation/user/14.0/legal/licenses/licenses.html
    :alt: License: OPL
.. |Try Me| image:: https://www.zeroincombenze.it/wp-content/uploads/ci-ct/prd/button-try-it-12.svg
    :target: https://erp12.zeroincombenze.it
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
