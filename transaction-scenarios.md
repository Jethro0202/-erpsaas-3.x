# Bookkeeping Scenario Library

Each scenario should be represented in tests with: facts, missing facts, policy assumptions, expected treatment, alternative treatment, required evidence, journal proposal, validation, and approval level.

## Everyday scenarios

### 1. Office supplies paid in cash
Potential treatment: debit office supplies expense, credit cash. Check whether supplies remain on hand and whether policy treats them as inventory/prepaid supplies.

### 2. Equipment purchased
Potential treatment: capitalize if recognition criteria and capitalization policy are met; otherwise expense. Capture asset details and approval.

### 3. Customer invoice issued
Under accrual accounting, potentially debit AR and credit revenue plus applicable tax liability. Confirm performance/revenue recognition and tax treatment.

### 4. Customer pays invoice
Debit bank/cash and credit AR. Match payment to invoice; do not recognize revenue again.

### 5. Supplier bill received
Potentially debit expense/asset and credit AP, plus tax accounts where appropriate. Confirm goods/services received and period.

### 6. Supplier bill paid
Debit AP and credit bank. Do not duplicate expense.

### 7. Credit card purchase
Debit relevant expense/asset and credit card payable. Match statement later.

### 8. Credit card payment
Debit credit card payable and credit bank. Do not record expense again.

### 9. Loan proceeds
Debit bank and credit loan payable. Verify loan agreement and fees.

### 10. Loan installment
Split principal, interest, and fees using lender schedule. Do not guess split.

### 11. Customer deposit before service
Potentially credit contract liability/deferred revenue. Recognize revenue when applicable performance criteria are met.

### 12. Supplier prepayment
Potentially debit prepayment/advance and credit bank. Expense or asset recognition follows delivery/consumption and policy.

### 13. Owner contributes cash
Debit bank and credit appropriate equity account. Confirm entity form and documentation.

### 14. Owner pays a business expense personally
Potentially debit expense/asset and credit due to owner/equity, depending on legal structure and reimbursement arrangement.

### 15. Owner uses business funds personally
Flag and classify through appropriate drawings/distribution/receivable treatment. Do not call it operating expense automatically.

### 16. Bank transfer between own accounts
Record transfer between bank accounts; not income or expense. Match both sides.

### 17. Refund from supplier
Determine whether it reverses a prior expense, reduces asset cost, settles a receivable, or is another event. Match original transaction.

### 18. Customer refund
Reverse/adjust relevant revenue, tax, and receivable/cash balances according to original sale and policy.

### 19. Subscription recurring charge
Identify recurrence, period covered, vendor, price changes, and prepaid treatment if material.

### 20. Depreciation
Use approved asset register, method, useful life, residual value, and start date.

## Ambiguous and exception scenarios

- Receipt total differs from card charge due to tip or FX.
- Invoice contains multiple tax rates.
- Supplier credit note references unknown bill.
- Bank deposit contains multiple customer payments.
- One payment settles multiple invoices.
- Several bank lines correspond to one batch payment.
- Receipt is unreadable or cropped.
- Date on receipt differs from bank posting date.
- Invoice is dated in a closed period.
- Vendor name differs slightly from master record.
- Payment amount is close but not equal to invoice.
- Currency is missing.
- Expense purpose is unclear.
- Personal and business items appear on one receipt.
- Asset is purchased with financing.
- Inventory count differs from perpetual ledger.
- Payroll register does not match bank debit.
- Opening balance does not match prior closing balance.
- Transaction appears twice with different document images.
- Tax code is not configured for the entity.
- User instruction conflicts with source evidence or accounting policy.

## Fraud and suspicious indicators

These are indicators for investigation, not proof of fraud:
- Repeated round-dollar payments.
- Duplicate invoices with changed numbers.
- Vendor bank details changed shortly before payment.
- Split transactions around approval limits.
- Unusual weekend or out-of-hours transactions.
- Unusual new vendor.
- Repeated missing receipts.
- Unexplained journal entries near period end.
- Unusual credit notes or refunds.
- Payments to related parties.
- Unusual payroll changes.
- Transaction descriptions inconsistent with vendor activity.

The AI must say “flagged for review” rather than assert fraud without evidence.
