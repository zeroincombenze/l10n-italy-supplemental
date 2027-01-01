Odoo sets the reference of a validated customer invoice to the invoice number followed by
2 check digits, i.e. *FATT/2025/0002/02*. The same value is the reference of the journal
items and of the customer payments.

This module:

* sets the reference to the plain invoice number, i.e. *FATT/2025/0002*
* clears this reference when the invoice goes back to draft, so it always follows the
  number even if the invoice is renumbered

A reference typed by the user is never changed. References of the invoices validated
before the installation are not changed.
