import urllib.request, json, re, os, time
FS=os.environ.get("FLARESOLVERR_URL","http://localhost:8191").rstrip("/")+"/v1"
def post(p, retries=5):
    last=None
    for i in range(retries):
        try:
            req=urllib.request.Request(FS,data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
            return json.load(urllib.request.urlopen(req,timeout=150))
        except Exception as e:
            last=e; time.sleep(6*(i+1))
    raise last
def get(u):
    try: post({"cmd":"sessions.create","session":u})
    except Exception: pass
    d=post({"cmd":"request.get","url":u,"session":u,"maxTimeout":120000})
    return d["solution"]["response"]
u="https://app.vmiss.com/store/us-los-angeles-tri"
h=get(u)
print("len",len(h))
# 提取所有 /store/ 子页链接
links=sorted(set(re.findall(r'href="(/store/[^"#?]+)"', h)))
print("LINKS:")
for l in links: print(" ",l)
# 也找 order/cart 链接
for m in re.finditer(r'href="([^"]*(?:cart|order|add)[^"]*)"', h, re.I):
    print("ORDER:",m.group(1)[:90])
