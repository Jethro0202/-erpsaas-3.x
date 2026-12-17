def journal(doc, cls):
    a=doc.get("amount") or 0
    if cls["segment"]=="income":
        lines=[{"account":"Cash","debit":a,"credit":0},{"account":cls["account"],"debit":0,"credit":a}]
        profit=a
    elif cls["segment"]=="liability":
        lines=[{"account":"Cash","debit":a,"credit":0},{"account":cls["account"],"debit":0,"credit":a}]
        profit=0
    else:
        lines=[{"account":cls["account"],"debit":a,"credit":0},{"account":"Cash","debit":0,"credit":a}]
        profit=-a if cls["segment"]=="expense" else 0
    return {"lines":lines,"balanced":round(sum(l["debit"] for l in lines),2)==round(sum(l["credit"] for l in lines),2),
      "profit_effect":profit,"net_worth_effect":profit}
