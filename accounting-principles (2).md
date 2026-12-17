# 00 — Accounting Foundations and Principles

## 1. Purpose

The accounting foundation is the source of truth for all other Bookkeeper Pro features. Agents may explain and recommend, but the ledger engine must enforce the applicable accounting policies and double-entry invariants.

## 2. The accounting equation

Assets = Liabilities + Equity

Expanded equation:
Assets = Liabilities + Contributed Capital + Retained Earnings

Revenue and expenses affect equity through profit or loss, subject to the applicable accounting framework and entity structure.

Every posted journal entry must satisfy:
- Total debits = total credits.
- Each line references a valid account.
- The accounting period is open.
- The transaction currency and functional currency are known.
- Required source evidence and approval rules are satisfied.

A balanced journal is necessary but not sufficient for correctness.

## 3. Five account categories

### Assets
Resources controlled by the entity as a result of past events from which future economic benefits are expected, subject to the applicable framework's recognition criteria.

Examples:
- Cash and cash equivalents.
- Bank deposits.
- Accounts receivable.
- Inventory.
- Prepaid expenses.
- Property, plant and equipment.
- Accumulated depreciation (contra-asset).
- Intangible assets.
- Deposits and other receivables.

### Liabilities
Present obligations arising from past events, subject to the applicable framework's recognition criteria.

Examples:
- Accounts payable.
- Credit card payable.
- Loans payable.
- Accrued payroll.
- Taxes payable.
- Deferred/unearned revenue.
- Lease liabilities.
- Interest payable.

### Equity
Residual interest in assets after deducting liabilities.

Examples:
- Owner/member/share capital.
- Additional paid-in capital.
- Retained earnings.
- Current-year earnings.
- Drawings/distributions (classification depends on entity form).
- Treasury shares, where applicable.

### Revenue / income
Income arising from ordinary activities and other gains, recognized when applicable criteria are met.

Examples:
- Product sales.
- Service revenue.
- Subscription revenue.
- Rental income.
- Commission income.
- Interest income.
- Sales returns and discounts as contra-revenue where appropriate.

### Expenses
Outflows or consumption of resources incurred in earning revenue or operating the entity, recognized under the applicable framework.

Examples:
- Cost of goods sold.
- Payroll.
- Rent.
- Utilities.
- Marketing.
- Software.
- Insurance.
- Professional fees.
- Repairs.
- Depreciation.
- Bank fees.

## 4. Debit and credit rules

| Account class | Debit effect | Credit effect | Typical normal balance |
|---|---|---|---|
| Assets | Increase | Decrease | Debit |
| Contra-assets | Decrease | Increase | Credit |
| Liabilities | Decrease | Increase | Credit |
| Equity | Decrease | Increase | Credit |
| Revenue | Decrease | Increase | Credit |
| Contra-revenue | Increase | Decrease | Debit |
| Expenses | Increase | Decrease | Debit |

Debit does not mean “good,” and credit does not mean “bad.” The effect depends on the account type.

## 5. Core accounting concepts

The knowledge base should explain, with framework-specific qualifications:
- Business entity / economic entity.
- Going concern.
- Monetary unit and functional currency.
- Accounting period.
- Accrual basis.
- Cash basis where legally and operationally applicable.
- Revenue recognition.
- Expense recognition.
- Matching concept where applicable.
- Historical cost and other measurement bases.
- Consistency.
- Materiality.
- Prudence.
- Substance over form.
- Full disclosure.
- Comparability.
- Verifiability.
- Timeliness.
- Understandability.
- Double-entry bookkeeping.

Do not present every traditional textbook concept as an unconditional rule in every reporting framework. Map requirements to the entity's selected accounting framework.

## 6. Cash basis versus accrual basis

### Cash basis
Transactions are generally recorded when cash is received or paid, subject to local law and the entity's reporting requirements.

### Accrual basis
Transactions are recognized when the relevant economic event and recognition criteria occur, not simply when cash moves.

Examples:
- Services performed and invoice issued, payment later: potentially revenue and receivable under accrual accounting.
- Supplier invoice for goods/services received, payment later: potentially expense/asset and payable.
- Customer pays before service is delivered: may be a contract liability/deferred revenue rather than earned revenue.
- Insurance paid in advance: may be a prepaid asset, then expensed over the coverage period.

The system must ask or retrieve the entity's accounting basis and policies before proposing treatment.

## 7. Accounting cycle

1. Identify and collect source documents.
2. Analyze transaction and economic substance.
3. Determine accounts and applicable accounting policy.
4. Draft journal entry.
5. Validate account mapping, dates, currency, arithmetic, and debit/credit equality.
6. Obtain required approval.
7. Post to general ledger.
8. Reconcile subsidiary ledgers and bank accounts.
9. Prepare unadjusted trial balance.
10. Prepare adjusting entries.
11. Prepare adjusted trial balance.
12. Generate financial statements.
13. Review, close, and lock period.
14. Retain evidence and audit trail.

## 8. Financial statements

- Statement of Financial Position / Balance Sheet.
- Statement of Profit or Loss / Income Statement.
- Statement of Cash Flows.
- Statement of Changes in Equity.
- Notes and disclosures where required.

Statements must be generated from posted ledger balances and approved adjustments, not directly from AI-generated summaries.

## 9. Fundamental controls

- Every posted journal balances.
- No posting to invalid or inactive accounts.
- No posting to a locked period without controlled reopening.
- No silent alteration of posted transactions.
- Corrections use reversal/adjustment workflows with traceability.
- Source document is retained and linked where required.
- Currency, exchange rate, and rate date are recorded.
- User and organization permissions are checked server-side.
- Financial reports are reproducible for a selected period and version.
