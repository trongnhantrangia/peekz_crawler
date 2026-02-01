import requests
import time
import random
from headers import HEADERS
from config import (
    SHOPEE_PRODUCT_API,
    REQUEST_TIMEOUT,
    SLEEP_BEFORE_REQUEST,
)

def fetch_product_list(shop_id, cookies):
    payload = {
        "shop_id": shop_id,
        "limit": 40,
        "offset": 0,
        "order": "desc",
        "by": "popular",
        "item_card_use_scene": "products_tab_popular",
        "is_so": True,
    }

    headers = HEADERS.copy()
    headers["referer"] = f"https://shopee.vn/shop/{shop_id}"

    time.sleep(random.uniform(*SLEEP_BEFORE_REQUEST))

    resp = requests.post(
        SHOPEE_PRODUCT_API,
        headers=headers,
        cookies=cookies,
        json=payload,
        timeout=REQUEST_TIMEOUT,
    )

    return resp
