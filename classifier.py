RULES=[("adobe","expense","Software Subscriptions"),("rent","expense","Rent"),
 ("client payment","income","Sales Revenue"),("sales","income","Sales Revenue"),
 ("loan","liability","Loans Payable"),("groceries","equity","Owner Draw")]
def classify(doc, chart_of_accounts=None):
    t=(doc.get("raw_text") or "").lower()
    for k,seg,acct in RULES:
        if k in t: return {"segment":seg,"account":acct,"category":acct}
    return {"segment":"expense","account":"Uncategorised","category":"Uncategorised"}
