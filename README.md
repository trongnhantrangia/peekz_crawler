# peekz_crawler

Crawl Shopee shop product lists using authenticated cookies. Uses the Shopee product API with rate limiting and a kill-switch to stop on errors.

## Requirements

- Python 3.x
- `requests`
- `playwright` (for exporting cookies only)

## Setup

```bash
pip install requests playwright
playwright install chromium
```

## Usage

### 1. Export cookies (one-time or when expired)

Log in to Shopee in a browser and export cookies to `cookies.json`:

```bash
python login_and_export_cookies.py
```

- A Chromium window opens at Shopee login.
- Log in manually, then press Enter in the terminal.
- Cookies are saved to `cookies.json`.

### 2. Run the crawler

```bash
python run.py
```

- Loads cookies from `cookies.json`.
- Iterates over a fixed list of shop IDs and fetches each shop’s product list (popular tab).
- Stops immediately if the kill-switch triggers (see below).

## Kill-switch

Crawling stops when any of these occur:

| Condition | Reason |
|-----------|--------|
| HTTP 403 / 429 | `HTTP_403` / `HTTP_429` |
| Response is HTML (login page) | `HTML_LOGIN_PAGE` |
| Response is not valid JSON | `INVALID_JSON` |
| API `error` field ≠ 0 | `API_ERROR_<code>` |

## Files

| File | Description |
|------|-------------|
| `config.py` | API URL, timeouts, sleep ranges for rate limiting |
| `headers.py` | HTTP headers for API requests |
| `cookies.py` | Load Playwright-exported cookies into a dict |
| `shopee.py` | `fetch_product_list(shop_id, cookies)` – POST to Shopee product API |
| `login_and_export_cookies.py` | Playwright script to log in and save cookies to `cookies.json` |
| `run.py` | Main script: load cookies, crawl shops, apply kill-switch |

## Configuration

Edit `config.py`:

- `SHOPEE_PRODUCT_API` – product tab API endpoint
- `REQUEST_TIMEOUT` – request timeout in seconds
- `SLEEP_BETWEEN_SHOPS` – (min, max) seconds between shops
- `SLEEP_BEFORE_REQUEST` – (min, max) seconds before each request

Shop IDs are defined in `run.py` as `SHOP_IDS`.
