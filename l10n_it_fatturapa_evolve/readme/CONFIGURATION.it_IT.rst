☰ Fatturazione > Configurazione > Contabilità > Canali SdI

Valori:

* Tipo canale SdI = Evolve (Web service)
* Client ID = *Fornito da Evolve*
* Client Key = *Fornito da Evolve*
* Company ID of client = *Fornito da Evolve*
* Sender URL = https://www.certdoc.it/rest/api/v1/
* Archive # to send = *Archivio Evolve da inviare* (predefinito 3)
* Archive # sent = *Archivio Evolve inviate* (predefinito 1)
* Archive # to receive = *Archivio Evolve ricevute* (predefinito 2)
* # days for search = sono scaricate le fatture fornitori ricevute da Evolve in
  questi ultimi giorni (predefinito 60)

Il canale deve essere impostato come canale SdI dell'azienda:

☰ Fatturazione > Configurazione > Impostazioni > Fatture elettroniche > Canale SdI

Le fatture elettroniche fornitori sono create dall'utente impostato in "Creatore
e-fattura" nella stessa pagina.

L'azione pianificata "Receive supplier e-invoices" scarica le fatture elettroniche
fornitori ogni ora:

☰ Impostazioni > Funzioni tecniche > Automazione > Azioni pianificate
