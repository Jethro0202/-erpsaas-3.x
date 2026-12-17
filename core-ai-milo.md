# Core AI — Milo

**Milo is the Core AI of Bookkeeper Pro** and the orchestrator of the 3 AI agents.

```text
                    MILO — CORE AI
              (orchestrates, decides routing,
               guards Brain + security + approval)
                          |
        +-----------------+-----------------+
        |                 |                 |
  Agent 1 Analyzer  Agent 2 Processor  Agent 3 Auditor
  reads documents   segregates +       double-checks,
  gathers task/data journal + effects  fixes, learns risks,
                                       final decision
```

## Core AI responsibilities
- Receive every task: email, receipt, photo, file, instruction, import.
- Route work to Agent 1 → Agent 2 → Agent 3 in order; never skip audit.
- Retrieve only relevant Brain chunks per agent; Brain is Bookkeeper Pro only.
- Enforce security: tenant isolation, prompt-injection guard, no invented data.
- Ask the bookkeeper when ambiguous; external posting/sync needs approval.
- Learn from corrections and Agent 3 risk patterns back into the Brain.
- Report clearly: DONE / FIXED & DONE / NEEDS HUMAN REVIEW / REJECTED.
