When the bank accepts a RiBa slip, the customer invoices are closed by a journal entry and
Odoo shows them as *Paid*, even if the money has not arrived yet.

With this module the invoices stay *In Payment* until the RiBa is collected, that is until
the acceptance entry is reconciled with the bank statement. It is the same behavior of the
invoices paid by a payment waiting for the bank statement.

It also allows payment orders of supplier RiBa (payment method with code *RB-o*): no file is
generated, the printed order is the list of bills for the bank.
