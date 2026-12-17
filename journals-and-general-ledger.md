# Journal Entries and General Ledger

## Journal entry data

A journal entry should contain:
- Journal ID.
- Organization ID.
- Entry number.
- Entry date.
- Accounting period.
- Source type and source ID.
- Description / memo.
- Currency.
- Exchange rate and rate date, where applicable.
- Status: draft, pending approval, approved, posted, reversed, voided.
- Created by and approved by.
- Posting timestamp.
- Reversal reference.
- Audit metadata.

Each journal line:
- Account ID.
- Debit amount.
- Credit amount.
- Transaction currency amount.
- Functional currency amount.
- Description.
- Vendor/customer/project/cost-center dimensions where applicable.
- Tax code reference where applicable.
- Source document line reference.

## Posting invariants

- Debits and credits must be non-negative.
- A line must not contain both debit and credit unless explicit policy permits a special format; standardize to one side per line.
- Total debits equal total credits in the journal currency / functional-currency basis according to system policy.
- All accounts belong to the same organization.
- All accounts are active and postable.
- Date belongs to an open period.
- Required dimensions are present.
- Approval policy is satisfied.
- Idempotency key prevents duplicate posting.
- Posted records are immutable; corrections use controlled reversal/adjustment.

## Example patterns

### Buy office supplies for cash
Debit Office Supplies Expense; Credit Cash/Bank.

### Buy equipment for cash
Debit Fixed Asset (if capitalization criteria and policy are met); Credit Cash/Bank.

### Customer invoice under accrual accounting
Debit Accounts Receivable; Credit Revenue and applicable tax liability, where required.

### Customer payment
Debit Cash/Bank; Credit Accounts Receivable.

### Supplier bill under accrual accounting
Debit relevant Expense or Asset; Credit Accounts Payable and applicable tax accounts as appropriate.

### Pay supplier bill
Debit Accounts Payable; Credit Cash/Bank.

### Credit card purchase
Debit Expense/Asset; Credit Credit Card Payable.

### Pay credit card
Debit Credit Card Payable; Credit Cash/Bank.

### Loan proceeds
Debit Cash/Bank; Credit Loan Payable.

### Loan installment
Debit Loan Payable for principal; Debit Interest Expense for interest; Credit Cash/Bank for total payment. Fees and other components may require separate lines.

### Customer advance
Debit Cash/Bank; Credit Contract Liability/Deferred Revenue where applicable.

### Supplier prepayment
Debit Prepaid Expense / Supplier Advance; Credit Cash/Bank.

### Owner contribution
Debit Cash/Bank or contributed asset; Credit Equity account, based on entity form and documentation.

### Owner withdrawal
Debit Drawings/Distribution or appropriate equity account; Credit Cash/Bank, based on entity form.

### Depreciation
Debit Depreciation Expense; Credit Accumulated Depreciation.

These are patterns, not universal answers. Check policy, tax treatment, source evidence, and entity form.

## General ledger requirements

- Filter by account, date range, source, dimensions, and status.
- Show opening balance, debit, credit, and closing balance.
- Drill down to journal and original source document.
- Support export and audit-ready report.
- Reconcile control accounts to subsidiary ledgers.
- Preserve historical account name/code at posting time or maintain versioned account metadata.
