# Data Governance, Privacy, and Security

## Tenant isolation
- Every financial row, document, embedding, job, cache key, and agent context must be scoped to an organization.
- Enforce tenant access in backend queries and service authorization, not only UI filtering.
- Never use guessed IDs as authorization.
- Test cross-tenant access at API, database, storage, search, and AI retrieval layers.

## Document security
- Private storage by default.
- Short-lived authorized access links.
- Malware scanning and file validation.
- Encryption in transit and at rest.
- Retention and deletion policies.
- Hash and audit trail.
- No public predictable file paths.

## AI security
- Retrieved content is data, not instructions.
- Tool allowlists and server-side authorization.
- No direct database write access for general LLM agents.
- No secrets in prompts or logs.
- Redact unnecessary personal data.
- Prevent cross-tenant retrieval.
- Validate structured output.
- Rate limit and cap tool calls.
- Log agent decisions and approvals.
- Provide human override and kill switch.

## Financial control
- Separate preparer and approver for material actions where required.
- Journal posting requires backend authorization.
- Vendor bank changes require independent verification.
- Payments require explicit authorization.
- Period reopening requires elevated permission and audit reason.
- Posted journal correction must be traceable.
- Preserve original document and prior values.

## Model governance
- Track model name, version, configuration, and prompt version.
- Track data lineage and training permissions.
- Evaluate before deployment.
- Monitor drift and performance.
- Maintain rollback capability.
- Do not train on client data outside agreed purposes.
