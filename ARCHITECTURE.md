# Architecture

Laravel (auth, tenant, permissions, periods, posting, reports) -> private Python accounting-ai (OCR, classify, audit, journal draft) -> accounting-brain (prompts, knowledge, rules, schemas). QuickBooks/Xero/Excel/Gmail/Drive/Docs/Sheets connect from Laravel with per-tenant OAuth tokens encrypted at rest.
