# Database security: parameterized queries only, tenant scoping on every query.
import sqlite3
def connect(path=":memory:"):
    c=sqlite3.connect(path); c.row_factory=sqlite3.Row
    c.execute("CREATE TABLE IF NOT EXISTS drafts(id INTEGER PRIMARY KEY,tenant_id TEXT,idempotency_key TEXT UNIQUE,decision TEXT)")
    return c
def save_draft(c,tenant_id,key,decision):
    c.execute("INSERT OR IGNORE INTO drafts(tenant_id,idempotency_key,decision) VALUES(?,?,?)",(tenant_id,key,decision)); c.commit()
def list_drafts(c,tenant_id):
    return [dict(r) for r in c.execute("SELECT * FROM drafts WHERE tenant_id=?",(tenant_id,))]
