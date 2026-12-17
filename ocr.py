import re
# Production: plug Tesseract / cloud OCR here; core extracts fields from text.
def extract(text):
    amt=re.search(r"\$?\s*(\d{1,3}(?:,\d{3})*\.\d{2}|\d+\.\d{2})",text or "")
    date=re.search(r"(\d{4}-\d{2}-\d{2})",text or "")
    tax=re.search(r"tax\D*(\d+\.\d{2})",text or "",re.I)
    vendor=(text or "").strip().splitlines()[0][:80] if (text or "").strip() else ""
    return {"vendor":vendor,"amount":float(amt.group(1).replace(",","")) if amt else None,
      "date":date.group(1) if date else None,"tax":float(tax.group(1)) if tax else 0.0,
      "raw_text":text}
