from .security import injection_flag
def audit(doc, cls, jrnl, seen_hashes=None):
    f=[]; risk=0
    if not doc.get("amount"): f.append("missing_amount"); risk+=40
    if not doc.get("date"): f.append("missing_date"); risk+=20
    if cls["account"]=="Uncategorised": f.append("uncategorised"); risk+=25
    if not jrnl["balanced"]: f.append("unbalanced_journal"); risk+=50
    if (doc.get("amount") or 0)>=10000: f.append("high_amount_review"); risk+=15
    if injection_flag(doc.get("raw_text")): f.append("prompt_injection_suspected"); risk+=30
    decision="DONE" if risk<20 else "NEEDS HUMAN REVIEW"
    return {"decision":decision,"risk_score":min(risk,100),"findings":f,
      "human_approval_required":True}
