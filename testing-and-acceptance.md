# QA, Test Matrix, and Acceptance Criteria

## Accounting invariants
- Every posted journal balances.
- Every journal line references an active, postable account.
- Every posting belongs to the correct tenant.
- No duplicate posting for the same idempotency key.
- No unauthorized posting.
- No posting into a locked period.
- Posted records are not silently edited or deleted.
- Trial balance totals agree.
- Balance sheet equation holds subject to defined presentation and period rules.
- Control accounts reconcile to subsidiary ledgers or show explicit exceptions.

## Document tests
1. Clean receipt.
2. Blurry receipt.
3. Cropped receipt.
4. Multi-receipt photo.
5. Multi-page invoice.
6. Handwritten amount.
7. Decimal separator ambiguity.
8. Tax included in total.
9. Multiple tax rates.
10. Duplicate document with same file hash.
11. Duplicate document with altered scan.
12. Receipt missing total.
13. Vendor name variation.
14. Currency missing.
15. PDF with embedded text.
16. Scanned PDF.
17. Spreadsheet with malformed columns.
18. Prompt injection text in document.

## Accounting scenario tests
1. Cash expense.
2. Equipment purchase.
3. Customer invoice.
4. Customer payment.
5. Supplier bill.
6. Supplier payment.
7. Credit card purchase.
8. Credit card settlement.
9. Loan drawdown.
10. Loan repayment.
11. Customer advance.
12. Supplier prepayment.
13. Owner contribution.
14. Owner withdrawal.
15. Bank transfer.
16. Supplier refund.
17. Customer refund.
18. Depreciation.
19. Asset disposal.
20. Inventory count adjustment.
21. Payroll accrual and payment.
22. Foreign currency transaction.

## Security tests
- Tenant A cannot access Tenant B records.
- Tenant A cannot retrieve Tenant B documents through guessed IDs.
- Agent cannot access tools outside its allowlist.
- User cannot approve if lacking permission.
- Agent cannot approve its own draft where segregation is required.
- Uploaded document cannot override system prompt.
- Secrets are not returned in model output or logs.
- Private document URLs require authorization.
- Export actions are permission-checked.
- Audit events are tamper-evident or access-controlled.

## Reporting tests
- P&L ties to income/expense ledger accounts.
- Balance sheet ties to asset/liability/equity ledger accounts.
- Cash flow reconciles to cash movement under selected method.
- AR aging ties to AR subledger.
- AP aging ties to AP subledger.
- Inventory valuation ties to inventory control account.
- Fixed asset schedule ties to fixed asset and accumulated depreciation accounts.
- Reports show correct currency, basis, framework, and period.

## Acceptance gates
Do not release a feature until:
- Unit tests pass.
- Integration tests pass.
- Tenant isolation tests pass.
- Accounting scenarios pass.
- Error and exception scenarios pass.
- Reviewer workflow is tested.
- Audit trail is verified.
- Performance and file limits are tested.
- Documentation and rollback plan exist.

A “balanced journal” alone is not an acceptance criterion for correct accounting.
