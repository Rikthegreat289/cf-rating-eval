import json, time, pathlib, requests

CACHE = pathlib.Path("data")
CACHE.mkdir(exist_ok=True)

def get(method, **params):
    name = method + "_" + "_".join(f"{k}{v}" for k, v in sorted(params.items()))
    path = CACHE / (name + ".json")
    if path.exists():
        return json.loads(path.read_text())
    r = requests.get(f"https://codeforces.com/api/{method}", params=params)
    time.sleep(2)
    data = r.json()
    if data["status"] != "OK":
        raise RuntimeError(data.get("comment", "API error"))
    path.write_text(json.dumps(data["result"]))
    return data["result"]