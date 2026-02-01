import time
import random
from cookies import load_cookies
from shopee import fetch_product_list
from config import SLEEP_BETWEEN_SHOPS

SHOP_IDS = [
    1289173, 1316933859, 1322881837, 134001050,
    1394018655, 149456283, 1520746878, 169747304,
    18822939, 193349411, 19854596, 20497406,
    226003131, 230445808, 269992426, 286473819,
    327697413, 34055603, 349396922, 45813202,
]

def should_kill(resp):
    # HTTP level
    if resp.status_code in (403, 429):
        return True, f"HTTP_{resp.status_code}"

    ct = resp.headers.get("content-type", "")
    if "text/html" in ct:
        return True, "HTML_LOGIN_PAGE"

    try:
        data = resp.json()
    except Exception:
        return True, "INVALID_JSON"

    if data.get("error") != 0:
        return True, f"API_ERROR_{data.get('error')}"

    return False, None


def main():
    cookies = load_cookies("cookies.json")

    day_start = time.strftime("%Y-%m-%d")
    print(f"=== Peekz crawl start | day={day_start} ===")

    for idx, shop_id in enumerate(SHOP_IDS, start=1):
        print(f"[{idx}/{len(SHOP_IDS)}] Crawling shop {shop_id}")

        resp = fetch_product_list(shop_id, cookies)

        kill, reason = should_kill(resp)
        if kill:
            print(f"🚨 KILL-SWITCH TRIGGERED | shop={shop_id} | reason={reason}")
            print("⛔ Stop crawling immediately")
            return

        data = resp.json()
        items = data["data"].get("items", [])

        print(f"✅ SUCCESS | shop={shop_id} | products={len(items)}")

        time.sleep(random.uniform(*SLEEP_BETWEEN_SHOPS))

    print("=== Crawl finished normally ===")


if __name__ == "__main__":
    main()
