# login_and_export_cookies.py
from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,  # bắt buộc
        args=["--disable-blink-features=AutomationControlled"]
    )

    context = browser.new_context(
        locale="vi-VN",
        user_agent=(
            "Mozilla/5.0 (X11; Linux x86_64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/121.0.0.0 Safari/537.36"
        )
    )

    page = context.new_page()
    page.goto("https://shopee.vn/buyer/login")

    print("👉 Login Shopee xong thì Enter")
    input()

    cookies = context.cookies()
    with open("cookies.json", "w") as f:
        json.dump(cookies, f, indent=2)

    browser.close()
