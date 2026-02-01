import json

def load_cookies(path="cookies.json"):
    """
    cookies.json được export từ Playwright
    """
    with open(path, "r") as f:
        raw = json.load(f)

    return {c["name"]: c["value"] for c in raw}
