import json
import urllib.request
import urllib.parse

BASE_URL = "https://zutonline.com"

def sanitize(content):
    req = urllib.request.Request(
        f"{BASE_URL}/api/public/sanitize",
        data=json.dumps({"content": content}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as res:
        return json.loads(res.read().decode("utf-8"))

def verify(target: str, registry_type: str = "pypi_package"):
    params = urllib.parse.urlencode({"target": target, "type": registry_type})
    with urllib.request.urlopen(f"{BASE_URL}/api/public/verify?{params}") as res:
        return json.loads(res.read().decode("utf-8"))
