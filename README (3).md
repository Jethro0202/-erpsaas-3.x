# Bookkeeper Pro — AI Brain & Accounting Knowledge Pack

Version: 1.0  
Purpose: A modular, jurisdiction-aware knowledge base and implementation specification for a bookkeeping ERP with document intelligence, machine learning, AI agents, accounting validation, financial reporting, and audit controls.

## What this package is

This is a project-ready blueprint and starter knowledge pack. It is designed to be added to an existing Laravel/PHP ERP while using Python services for OCR, document intelligence, machine learning, and selected AI workflows.

It includes:
- Core accounting principles and double-entry rules.
- Chart-of-accounts knowledge for assets, liabilities, equity, revenue, and expenses.
- Transaction scenarios and journal-entry patterns.
- Receipt, invoice, statement, image, PDF, and spreadsheet processing requirements.
- OCR extraction schemas and document verification checklists.
- AI agent roles, system prompts, tool permissions, and handoff rules.
- Machine-learning use cases, data governance, and feedback-learning controls.
- Reconciliation, financial reporting, month-end close, audit, and exception workflows.
- Security, tenant isolation, prompt-injection defense, and approval controls.
- QA scenarios and acceptance criteria.
- Open-source repository research list and license-review checklist.
- Jurisdiction-pack structure for Philippines, US, UK, and future countries.

## Important limitations

This package is an engineering and educational specification, not legal, tax, or professional accounting advice. Accounting treatment depends on the entity, jurisdiction, reporting framework, contract terms, evidence, and accounting policies. Local standards and tax rules must be reviewed by a qualified professional and kept versioned with effective dates.

AI output is a proposal, not a posted accounting record. The deterministic accounting engine must calculate and validate journals. Authorized users approve material or uncertain actions. No model confidence score overrides accounting invariants, permissions, or approval requirements.

## Suggested integration

1. Keep Laravel/PHP as the system of record and main ERP.
2. Keep the ledger posting service deterministic.
3. Add a Python/FastAPI service for OCR and ML where needed.
4. Store original documents privately and preserve hashes.
5. Store extracted fields with provenance and field-level confidence.
6. Have agents create drafts and exceptions, not directly post to the ledger.
7. Use retrieval (RAG) over approved, versioned knowledge documents.
8. Keep tenant data and embeddings isolated by organization.
9. Use reviewed, approved examples only for model training.
10. Test all accounting rules and workflows before production.

## Folder guide

- `00-foundations/`: accounting basics and accounting cycle.
- `01-chart-of-accounts/`: account classification and normal balances.
- `02-document-intelligence/`: image, PDF, OCR, and extraction requirements.
- `03-bookkeeping/`: journals, AR, AP, cash, bank, inventory, assets, payroll.
- `04-financial-reporting/`: statements, metrics, and period close.
- `05-machine-learning/`: ML tasks, evaluation, feedback, governance.
- `06-ai-agents/`: agent contracts and prompts.
- `07-scenarios/`: normal, complex, ambiguous, and failure scenarios.
- `08-compliance/`: jurisdiction-specific knowledge-pack templates.
- `09-quality-assurance/`: tests, acceptance criteria, and failure modes.
- `10-architecture/`: Laravel/Python integration, data model, API contracts.
- `11-source-repositories/`: GitHub research and license review.
- `12-prompts/`: reusable master and specialist prompts.
- `schemas/`: JSON Schema-style data contracts.
- `checklists/`: operational and implementation checklists.

## First implementation milestone

Build and test:
- Accounting profile and reporting basis.
- Chart of accounts.
- Journal entry and journal lines.
- Balanced posting validation.
- General ledger and trial balance.
- Basic P&L and balance sheet.
- Document upload and immutable original storage.
- Receipt extraction draft and manual review queue.

Do not begin with autonomous posting. Begin with accurate, explainable draft preparation and deterministic validation.
