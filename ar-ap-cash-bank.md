# Accounts Receivable, Accounts Payable, Cash, and Banking

## Accounts receivable (AR)

Capabilities:
- Customer master records.
- Invoice drafting and numbering.
- Invoice line items, taxes, discounts, terms, due date.
- Credit notes and refunds.
- Partial and overpayments.
- Customer deposits and advances.
- Receipt allocation.
- Aging buckets configured by organization.
- Customer statements.
- Bad-debt assessment and allowance workflows.
- AR subledger to control-account reconciliation.

Controls:
- Invoice is not proof of payment.
- Prevent duplicate invoice numbers per configured scope.
- Do not allocate one payment twice.
- Preserve unapplied cash.
- Track disputed invoices.
- Do not write off receivables without authorization.

## Accounts payable (AP)

Capabilities:
- Vendor master records.
- Bill capture from documents.
- Purchase order matching.
- Two-way and three-way matching where supported.
- Due dates and payment terms.
- Credit notes.
- Partial payments.
- Supplier statement reconciliation.
- AP aging.
- Payment batch preparation.
- AP control-account reconciliation.

Controls:
- Duplicate vendor invoice detection.
- Vendor bank detail change verification.
- Invoice-versus-PO-versus-delivery mismatch alerts.
- Approval before payment.
- Do not treat bill payment as a second expense.
- Maintain payment evidence.

## Cash management

- Cash on hand.
- Petty cash float.
- Cash receipts and disbursements.
- Cash count and variance.
- Cash replenishment.
- Cash transfer.
- Cash-flow classification.
- Missing voucher detection.

## Bank statement import

Support structured formats where feasible:
- CSV.
- OFX/QFX.
- QIF.
- CAMT formats.
- MT940 or other bank formats when supported.
- PDF statements with OCR fallback.

Normalize:
- Account reference.
- Statement period.
- Opening and closing balances.
- Transaction date.
- Value date.
- Posting date.
- Description.
- Reference.
- Debit/credit or signed amount.
- Currency.
- Running balance.

## Bank reconciliation

1. Verify statement account and period.
2. Verify opening balance against prior reconciled closing balance.
3. Import and deduplicate bank lines.
4. Match exact amount/date/reference candidates.
5. Use fuzzy matching only to suggest, not silently confirm ambiguous matches.
6. Match one-to-one, one-to-many, or many-to-one only under explicit supported rules.
7. Identify deposits in transit and outstanding payments.
8. Identify bank fees, interest, returned payments, and unidentified items.
9. Draft missing-book entries where appropriate.
10. Reconcile statement closing balance to book balance with explained reconciling items.
11. Require review for unresolved differences.
12. Lock reconciliation with user and timestamp.

Do not assume every unmatched bank deposit is revenue or every withdrawal is expense.
