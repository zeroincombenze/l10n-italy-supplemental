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
