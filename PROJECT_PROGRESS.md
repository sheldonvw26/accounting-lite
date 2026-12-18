# Accounting Lite | Project Progress

**Status:** Early development prototype  
**Last progress update:** December 2026  
**Repository:** https://github.com/sheldonvw26/accounting-lite  
**Tech stack:** Python 3.14, SQLite (`sqlite3`), VS Code, Git/GitHub  
**Environment:** Local `.venv` virtual environment

## Project goal

Build a simple, affordable accounting application for a small business, with customer and product records, invoicing, credit notes, payment tracking, and eventually financial reports. This is also a step-by-step Python learning and portfolio project.

## Completed / demonstrated

- [x] Python classes and objects for customers, products, invoices, and invoice items.
- [x] Customer and product serialization concepts using `to_dict()` / `from_dict()` and JSON.
- [x] SQLite-based customer lookup by ID, used when rebuilding invoice objects.
- [x] Insert an invoice into SQLite with invoice number, customer ID, date, and status; assign its generated database ID to the Python object.
- [x] Retrieve all invoices from SQLite and reconstruct `Invoice` objects.
- [x] Retrieve an individual invoice by ID; return `None` when missing.
- [x] Update an invoice's number, date, and status via SQLite.
- [x] Reject edits when the invoice's **stored database status** is not `draft`.
- [x] Test this protection: attempting to change invoice 1 from `paid` to `draft` left the stored status as `paid`.
- [x] Set up a local Python virtual environment (`.venv`).
- [x] Push work to the GitHub `main` branch successfully following a merge.

> **Scope note:** These are features discussed or demonstrated in development tests, not a production-readiness claim. The full state of every project file has not been audited here.

## Current invoice database functions

- `add_invoice_db(invoice)`: insert an invoice and set `invoice.id`.
- `get_invoices_db()`: list invoices as Python objects.
- `get_invoice_id(id)`: retrieve one invoice or return `None`.
- `update_invoice(invoice)`: check the original status in SQLite and allow editing only when it is `draft`.

### Important design rule

The database is the source of truth. Changing `invoice.status` on a Python object does **not** update SQLite until a database function commits the change. Finalised and paid invoices must not be made editable merely by changing the object's status.

## Current limitations / safeguards to improve

- [ ] Ensure `update_invoice` returns a consistent success/failure result.
- [ ] Separate editing draft invoice details from issuing invoices and recording payments. The current update statement also changes `status` if the stored invoice was a draft.
- [ ] Add consistent validation for statuses, invoice dates, customer reference integrity, and invoice numbers.
- [ ] Use explicit SQL column lists rather than relying on `SELECT *` column ordering.
- [ ] Add tests for missing invoice IDs and invalid state transitions.
- [ ] Save invoice line items in dedicated SQLite table(s) and reconstruct full invoices.
- [ ] Add clear database setup/migration instructions so a new clone can create its own tables.
- [ ] Confirm `.gitignore` excludes `.venv/`, local databases (including `accounting.db`), caches, and secrets; check whether any were previously tracked.

## Next milestone: cancel draft invoices

Implement `cancel_invoice(invoice_id)`:

1. Look up the invoice by ID in SQLite.
2. Return a clear result if it does not exist.
3. Read the current status **from SQLite**.
4. Permit cancellation only when the current status is `draft`.
5. Set its status to `cancelled` while keeping the record.
6. Commit, close the connection, and return a clear outcome.
7. Test draft and paid invoices, plus a missing ID.

Do **not** treat cancellation of an issued or paid invoice as merely changing its status. That will require a separate correction/credit-note workflow.

## Longer-term roadmap

- [ ] Persist invoice items and totals in SQLite.
- [ ] Invoice status transitions and proper issuance workflow.
- [ ] Credit notes and correction workflow.
- [ ] Payment and partial-payment tracking.
- [ ] Financial reports and reconciliation.
- [ ] User interface.
- [ ] Multi-user/cloud sharing and permissions if needed for the business and bookkeeper.
- [ ] Database backup/restore, testing, and validation before use with real business records.

## Git workflow

At each finished feature:

1. Run relevant manual/automated tests.
2. Review `git status` and `git diff` for accidental data or secrets.
3. Update this file and, if needed, `README.md`.
4. Commit with a descriptive message.
5. Push to GitHub.

**Suggested next commit message:** `feat: add draft invoice cancellation`

## Session handoff

**Last demonstrated:** An attempted status change on invoice ID 1 (stored as `paid`) was rejected by `update_invoice`; reloading invoices still showed `paid`. Git push to `main` succeeded.  
**Next coding task:** Build and test `cancel_invoice(invoice_id)` for drafts only.  
**Teaching preference:** Work incrementally, explain why each line exists, and let the developer write the code rather than copying a full implementation.
