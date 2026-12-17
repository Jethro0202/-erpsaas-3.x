# Machine Learning (starter pack — how Bookkeeper Pro learns)

- Learn from approved items: vendor → category, account, tax treatment,
  payment method and client. Repeat vendors should pre-fill correctly.
- Learn from rejected/corrected items as negative feedback; a correction
  saved to the Brain overrides the starter packs.
- Confidence: high = exact vendor/rule match; medium = keyword match;
  low = guess. Low-confidence items always wait for the bookkeeper.
- Duplicate detection: same vendor + amount + date (or near date) is
  flagged before approval.
- Feedback loop: every approval/correction can become a Brain memory, so
  next month's receipts need less manual work.
- Safety: machine learning suggests; it never posts to QuickBooks/Xero or
  sends email without human approval.
