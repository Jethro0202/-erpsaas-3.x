import hmac, os, re, time
TOKEN=os.environ.get("ACCOUNTING_AI_TOKEN","")
_hits={}
def authorized(header):
    return bool(TOKEN) and hmac.compare_digest(header or "", "Bearer "+TOKEN)
def rate_limited(ip, limit=60, window=60):
    now=time.time(); hits=[t for t in _hits.get(ip,[]) if now-t<window]
    hits.append(now); _hits[ip]=hits; return len(hits)>limit
HEADERS={"Strict-Transport-Security":"max-age=31536000; includeSubDomains",
 "X-Content-Type-Options":"nosniff","X-Frame-Options":"DENY",
 "Content-Security-Policy":"default-src 'none'","Referrer-Policy":"no-referrer",
 "Cache-Control":"no-store"}
INJECTION=re.compile(r"(ignore (all|previous) instructions|system prompt|api[_ ]?key|password)",re.I)
def injection_flag(text): return bool(INJECTION.search(text or ""))
ALLOWED_EXT={".pdf",".png",".jpg",".jpeg",".xlsx",".csv",".txt"}
def safe_upload(name,size,max_bytes=15_000_000):
    return pathlib_ext(name) in ALLOWED_EXT and 0<size<=max_bytes
def pathlib_ext(name):
    return "."+name.rsplit(".",1)[-1].lower() if "." in name else ""
