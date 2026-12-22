import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_GATEWAY_URL = os.getenv("API_GATEWAY_URL", "https://getcore402.com/v1/scrape")
API_KEY = os.getenv("CORE402_API_KEY", "your_api_key_here")


def fetch_protected_data(target_url, selectors=None):
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    payload = {"url": target_url}
    if selectors:
        payload["selectors"] = selectors

    print(f"[*] Querying Core402 API for: {target_url}")
    response = requests.post(API_GATEWAY_URL, json=payload, headers=headers)

    if response.status_code == 200:
        print("[+] Data retrieved successfully!")
        return response.json()
    elif response.status_code == 402:
        print("[!] Payment Required (HTTP 402) - Top up your API key balance.")
        return None
    else:
        print(f"[x] Unexpected error: {response.status_code} - {response.text}")
        return None


if __name__ == "__main__":
    target = "https://example.com"
    css_selectors = {
        "heading": "h1",
        "paragraphs": "p"
    }
    data = fetch_protected_data(target, selectors=css_selectors)
    if data:
        if data.get("has_missing_selectors"):
            print(f"[!] Warning: missing selectors detected: {data.get('missing_selectors', [])}")
        print(json.dumps(data, indent=2, ensure_ascii=False))
