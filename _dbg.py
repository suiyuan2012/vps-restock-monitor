
import urllib.request, json, re
FS=json.loads(__import__("os").environ.get("FLARESOLVERR_URL","http://localhost:8191"))
def post(p):
    req=urllib.request.Request(FS.rstrip("/")+"/v1",data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(req,timeout=120))
post({"cmd":"sessions.create","session":"vpsmon"})
urls=["https://app.vmiss.com/store/us-los-angeles-cn2",
      "https://app.vmiss.com/store/us-los-angeles-tri",
      "https://app.vmiss.com/store/us-los-angeles-bgp",
      "https://app.vmiss.com/store/us-los-angeles-9929"]
for u in urls:
    try:
        d=post({"cmd":"request.get","url":u,"session":"vpsmon","maxTimeout":60000})
        h=d["solution"]["response"]
        t=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",h))
        print("\n===URL===",u,"len",len(h))
        # 抓所有含 available/可用/缺货 的片段
        for m in re.finditer(r".{0,50}(?:Available|可用|缺货|售罄).{0,25}", t, re.I):
            print("QTY:",t[m.start():m.end()])
        # 抓套餐名附近
        for m in re.finditer(r"US\s*\.\s*LA\s*\.\s*[A-Z0-9.]+", t):
            print("PLAN:",t[m.start():m.start()+70])
    except Exception as e:
        print("ERR",u,repr(e))
