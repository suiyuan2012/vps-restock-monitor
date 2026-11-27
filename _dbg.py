
import urllib.request, json, re, os, time
FS=os.environ.get("FLARESOLVERR_URL","http://localhost:8191").rstrip("/")+"/v1"
def post(p, retries=4):
    last=None
    for i in range(retries):
        try:
            req=urllib.request.Request(FS,data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
            return json.load(urllib.request.urlopen(req,timeout=150))
        except Exception as e:
            last=e; time.sleep(5*(i+1))
    raise last
def get_text(u):
    try:
        post({"cmd":"sessions.create","session":u})
    except Exception:
        pass
    d=post({"cmd":"request.get","url":u,"session":u,"maxTimeout":120000})
    h=d["solution"]["response"]
    return re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",h))
urls=["https://app.vmiss.com/store/us-los-angeles-cn2",
      "https://app.vmiss.com/store/us-los-angeles-tri",
      "https://app.vmiss.com/store/us-los-angeles-bgp",
      "https://app.vmiss.com/store/us-los-angeles-9929"]
for u in urls:
    try:
        t=get_text(u)
        print("\n===URL===",u,"len",len(t))
        for m in re.finditer(r".{0,45}(?:Available|可用|缺货|售罄|库存).{0,22}", t, re.I):
            print("QTY:",t[m.start():m.end()])
        for m in re.finditer(r"US\s*\.\s*LA\s*\.\s*[A-Z0-9.]+", t):
            print("PLAN:",t[m.start():m.start()+70])
    except Exception as e:
        print("ERR",u,repr(e)[:120])
