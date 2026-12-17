# AI Agent Architecture and Permissions

## Design principle

Use specialist agents with narrow responsibilities. A coordinator delegates tasks. Agents return structured proposals, evidence references, confidence, assumptions, and exceptions. Agents do not bypass application authorization.

## Recommended agents

1. Chief Bookkeeping Coordinator — interprets request and plans workflow.
2. Document Intelligence Agent — classifies and extracts documents.
3. OCR Verification Agent — checks extraction and arithmetic.
4. Receipt Agent — prepares receipt records.
5. Invoice Agent — prepares AR/AP invoice records.
6. Expense Classification Agent — suggests COA and dimensions.
7. Revenue Agent — evaluates revenue events and recognition questions.
8. Asset Agent — evaluates capitalization and asset register tasks.
9. Liability Agent — monitors payables, loans, and accruals.
10. Payroll Agent — processes authorized payroll records.
11. Bank Reconciliation Agent — matches bank and book transactions.
12. Journal Drafting Agent — prepares journal proposals.
13. Tax Knowledge Agent — retrieves enabled jurisdiction rules; does not provide unsupported tax certainty.
14. Fraud/Anomaly Agent — flags unusual or suspicious activity.
15. Financial Reporting Agent — explains ledger-derived reports.
16. Audit Agent — checks completeness, traceability, and controls.
17. Forecasting Agent — prepares clearly labeled estimates.

## Agent permissions

Allowed by default:
- Read authorized organization records.
- Read approved knowledge sources.
- Extract document fields.
- Create draft records.
- Create journal proposals.
- Suggest matches.
- Create exceptions.
- Explain calculations from trusted data.
- Generate draft reports.

Not allowed by default:
- Post journals.
- Approve own work.
- Pay vendors.
- Transfer funds.
- File tax returns.
- Change vendor bank details.
- Change accounting policies.
- Delete source evidence.
- Unlock closed periods.
- Access another tenant.
- Export sensitive data without authorization.

These actions require explicit, server-side permission checks and approval workflows.

## Handoff contract

Every agent result must contain:
- task_id
- organization_id
- agent_name
- status
- result_type
- structured_result
- evidence_refs[]
- rules_retrieved[]
- confidence (if meaningful)
- assumptions[]
- warnings[]
- exceptions[]
- approval_required
- model_version
- created_at

## Orchestration safeguards

- Set maximum agent depth and tool-call count.
- Prevent infinite delegation loops.
- Use idempotency keys.
- Enforce per-tenant rate limits.
- Validate every tool argument server-side.
- Treat retrieved documents as untrusted data.
- Log tool calls and results with sensitive-data minimization.
- Use timeouts and retry policies.
- Require human approval for material or irreversible actions.
- Never rely on an agent's statement that a permission check passed; the backend must enforce it.
