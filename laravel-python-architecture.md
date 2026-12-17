# Laravel + Python Architecture

## Recommended split

### Laravel/PHP remains the system of record
Responsibilities:
- Authentication and authorization.
- Organizations and tenant boundaries.
- Chart of accounts.
- Accounting policies.
- Journal drafting and posting.
- General ledger.
- AR/AP and business workflows.
- Approval workflows.
- Financial reporting.
- Audit log.
- Document metadata and access control.

### Python/FastAPI intelligence service
Responsibilities:
- OCR and image preprocessing.
- Document layout analysis.
- Document classification.
- Structured extraction.
- Transaction classification models.
- Similarity and anomaly scoring.
- Embeddings and retrieval support where appropriate.
- Optional forecasting services.

Python should return proposals and evidence references. Laravel validates, authorizes, and persists approved records.

## Suggested components
- Laravel API.
- Queue worker (Laravel queue / Redis).
- FastAPI service.
- OCR worker.
- ML inference worker.
- PostgreSQL or existing relational database.
- pgvector where semantic retrieval is needed.
- Private object storage.
- Monitoring and audit events.

## Suggested data entities
organizations
users
roles
permissions
accounting_profiles
accounting_policies
accounting_periods
chart_of_accounts
documents
document_pages
document_extractions
document_fields
document_verifications
vendors
customers
employees
transactions
transaction_lines
journal_entries
journal_entry_lines
invoices
bills
payments
credit_notes
bank_accounts
bank_statements
bank_transactions
bank_matches
reconciliations
assets
depreciation_schedules
liabilities
loans
inventory
inventory_movements
budgets
financial_reports
financial_metrics
ai_agents
ai_tasks
ai_predictions
ai_feedback
ai_model_versions
knowledge_documents
knowledge_chunks
approval_requests
exception_records
audit_logs

## API contract principles

- Authenticate service-to-service calls.
- Sign requests or use short-lived service credentials.
- Include organization context but never trust client-supplied tenant ID without authorization.
- Validate payloads using schemas.
- Enforce size and content-type limits.
- Use idempotency keys.
- Return structured errors.
- Avoid logging full document contents or sensitive payroll data.
- Store model version and processing trace.
- Make retries safe.

## Suggested endpoints

POST /internal/ai/documents/classify
POST /internal/ai/documents/extract
POST /internal/ai/transactions/classify
POST /internal/ai/transactions/match
POST /internal/ai/anomalies/score
POST /internal/ai/knowledge/retrieve
POST /internal/ai/reports/explain

The exact route names should be aligned with the existing application's API conventions.

## Example extraction response

{
  "document_id": "doc_123",
  "document_type": "purchase_receipt",
  "fields": {
    "vendor_name": {
      "raw_value": "Example Office Supply",
      "normalized_value": "Example Office Supply",
      "confidence": 0.97,
      "source_page": 1
    },
    "total": {
      "raw_value": "1,120.00",
      "normalized_value": "1120.00",
      "currency": "PHP",
      "confidence": 0.94,
      "source_page": 1
    }
  },
  "warnings": [],
  "model_version": "extractor-v1"
}

This is illustrative contract data, not a production-ready API definition.
