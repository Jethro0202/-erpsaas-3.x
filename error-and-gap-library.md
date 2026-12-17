# Error, Gap, and Failure Library

## Accounting errors
- Debits do not equal credits.
- Wrong account class.
- Wrong normal balance.
- Duplicate journal.
- Wrong date or period.
- Wrong entity.
- Wrong currency or exchange rate.
- Incorrect rounding.
- Missing tax line.
- Tax double-counted.
- Asset expensed contrary to policy.
- Expense capitalized without support.
- Principal treated as interest.
- Credit card payment double-counted as expense.
- Bank transfer treated as revenue.
- Customer advance treated as earned revenue prematurely.
- Owner withdrawal treated as operating expense.
- Revenue recorded twice.
- Refund not linked to original transaction.
- AR/AP control account does not reconcile to subledger.
- Inventory quantity and value disagree.
- Depreciation omitted or duplicated.
- Closed period altered without authorization.

## Document errors
- Blurry image.
- Cropped page.
- Missing page.
- Wrong document type.
- OCR confusion between 0/O, 1/I, 5/S, 8/3.
- Decimal separator confusion.
- Date locale confusion.
- Currency symbol ambiguity.
- Vendor name misread.
- Subtotal/total confusion.
- Tax-inclusive/exclusive confusion.
- Multiple receipts in one image.
- Duplicate scan.
- Manipulated or inconsistent document.
- Handwritten value uncertain.
- Unsupported file format.

## AI/ML errors
- Hallucinated field.
- Unsupported accounting explanation.
- Overconfident prediction.
- Training-data leakage.
- Tenant data leakage.
- Model drift.
- Bias toward frequent vendors.
- Poor performance on new layouts.
- Incorrect semantic match.
- False-positive anomaly.
- False-negative anomaly.
- Prompt injection through document.
- Agent delegation loop.
- Tool permission bypass attempt.
- Stale knowledge retrieval.
- Wrong jurisdiction retrieved.
- Deprecated tax rule retrieved.

## System and security gaps
- Missing tenant filter.
- Broken role/permission check.
- Insecure file URL.
- Publicly accessible financial document.
- No audit log.
- Mutable posted ledger.
- No idempotency.
- Duplicate background job.
- Missing backup/restore test.
- No encryption at rest or in transit.
- Secrets in logs.
- Excessive agent tool permissions.
- No approval segregation.
- No period close control.
- No model version record.
- No source provenance.
- No retention/deletion policy.

## Required response for uncertainty

When evidence is insufficient, the AI must:
1. State what is known.
2. State what is missing or conflicting.
3. Explain why it matters.
4. Avoid inventing values.
5. Ask one focused clarification or request better evidence.
6. Create an exception if workflow needs tracking.
7. Avoid posting until resolved.
