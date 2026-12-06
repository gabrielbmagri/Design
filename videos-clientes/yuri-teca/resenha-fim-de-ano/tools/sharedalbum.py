import json, sys, urllib.request, os
tok = sys.argv[1]; out = sys.argv[2]
def post(host, path, body):
    req = urllib.request.Request(f"https://{host}/{tok}/sharedstreams/{path}", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "text/plain", "Origin": "https://www.icloud.com"})
    try:
        r = urllib.request.urlopen(req, timeout=60); return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")
host = "p23-sharedstreams.icloud.com"
st, d = post(host, "webstream", {"streamCtag": None})
if st == 330:
    host = d["X-Apple-MMe-Host"]; st, d = post(host, "webstream", {"streamCtag": None})
photos = d.get("photos", [])
print("status", st, "itens", len(photos), "album:", d.get("streamName"))
guids = [p["photoGuid"] for p in photos]
st, u = post(host, "webasseturls", {"photoGuids": guids})
items = u.get("items", {})
os.makedirs(out, exist_ok=True)
manifest = []
for i, p in enumerate(photos):
    best = None
    for k, der in p.get("derivatives", {}).items():
        cs = der.get("checksum")
        if cs in items and (best is None or int(der.get("fileSize", 0)) > int(best[1].get("fileSize", 0))):
            best = (k, der)
    if not best: continue
    loc = items[best[1]["checksum"]]
    url = "https://" + u["locations"][loc["url_location"]]["hosts"][0] + loc["url_path"]
    ext = ".mp4" if p.get("mediaAssetType") == "video" else ".jpg"
    fn = f"{out}/{i:02d}_{p.get('mediaAssetType','foto')}{ext}"
    urllib.request.urlretrieve(url, fn)
    manifest.append({"arquivo": fn, "tipo": p.get("mediaAssetType"), "data": p.get("dateCreated"), "derivado": best[0]})
    print(fn, best[0], best[1].get("width"), best[1].get("height"))
json.dump(manifest, open(f"{out}/manifest.json", "w"), indent=1)
