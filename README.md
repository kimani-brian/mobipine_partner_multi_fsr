# Contact Multiple FSR Employees (`mobipine_partner_multi_fsr`)

Standalone Odoo 19 module that lets a contact/customer be assigned **more than
one FSR (Field Sales Representative)** while preserving the existing single-FSR
behaviour that the rest of the system depends on.

## What it adds

| Field | Model | Purpose |
|---|---|---|
| `additional_fsr_employee_ids` | `res.partner` | Multi-select list of extra FSR employees |
| `all_fsr_employee_ids` | `res.partner` | Computed union of the primary and additional FSRs |
| `fsr_employee_count` | `res.partner` | Computed total number of FSRs on the contact |

## How it behaves

* The original **FSR Employee** (`fsr_employee_id`) is untouched. It remains
  the **primary FSR** that sales orders, invoices, payments, reports and the
  mobile application already use.
* A new **Additional FSR Employees** field is shown immediately below it on the
  Contact form. It uses the standard Odoo tag widget, so you can select one or
  many employees and still use *Search more...* exactly as before.
* The primary FSR is automatically excluded from the additional list. If you
  change the primary to an employee who is already in the additional list, that
  employee is removed from the additional list.
* Route-based and parent-contact FSR auto-assignment keeps working; if the
  auto-assigned primary is already in the additional list, it is de-duplicated.
* Existing contacts are not modified during installation.

## Installation

1. Restart the Odoo service so the new addon directory is scanned.
2. Go to **Apps**, click **Update Apps List**.
3. Search for **Contact Multiple FSR Employees** and install it.

The module depends on `mobipine_odoo_customer_fsr`, so that module must already
be installed (or will be installed automatically).

## Important note about sales orders and reports

The existing sales order, invoice, payment and reporting logic is built around
the single primary `fsr_employee_id`. It continues to work exactly as before and
uses the primary FSR of the contact.

The additional FSRs are stored on the contact for assignment/visibility. If the
additional FSRs also need to be copied onto sales orders, invoices and analysis
reports, that is a separate downstream change.
