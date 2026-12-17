# erpsaas-3.x — Bookkeeper Pro AI Brain

Existing Laravel ERP SaaS (`app/`, `database/`, `resources/`, `routes/`) plus the
**accounting-brain/** AI knowledge system and **services/accounting-ai/** Python
OCR/AI service. This repository is the Brain of the Bookkeeper Pro workspace.

## Workflow
1. Document upload — invoices, receipts, bank statements, financial documents.
2. OCR and document intelligence — Python extracts text, tables, amounts, dates.
3. AI classification — transaction type + account from the tenant chart of accounts.
4. Audit and validation — deterministic rules: totals, duplicates, mappings, tax, missing info.
5. Journal preparation — draft debit-and-credit entry, always balanced.
6. Human approval — authorized users review uncertain or high-impact transactions.
7. Laravel accounting engine — permissions, periods, balances, idempotency before posting.
8. Reports and reconciliation — ledger updates, financial reports.

## 3 Agents
Agent 1 Analyzer · Agent 2 Accounting Processor · Agent 3 Auditor/Risk Expert
(final DONE / FIXED & DONE / NEEDS HUMAN REVIEW / REJECTED decision).
External posting always needs bookkeeper approval. See `accounting-brain/`.
Security: see `SECURITY.md` and `accounting-brain/security/`.

## Core AI

**Milo is the Core AI** of Bookkeeper Pro and orchestrator of the 3 agents (Analyzer, Accounting Processor, Auditor/Risk Expert). See `accounting-brain/agents/core-ai-milo.md`.
