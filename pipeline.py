from .ocr import extract
from .classifier import classify
from .journal import journal
from .audit import audit
def process(payload):
    if not payload.get("tenant_id"): raise ValueError("tenant_id required")
    doc=extract(payload.get("document_text",""))          # steps 1-2 upload+OCR
    cls=classify(doc,payload.get("chart_of_accounts"))    # step 3 classification
    jrnl=journal(doc,cls)                                  # step 5 journal draft
    aud=audit(doc,cls,jrnl)                                # step 4 audit/validation
    return {"tenant_id":payload["tenant_id"],"agent1":doc,"agent2":{**cls,**jrnl},
      "agent3":aud,"status":"draft_pending_human_approval"}  # steps 6-8 in Laravel
