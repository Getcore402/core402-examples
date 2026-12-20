#!/usr/bin/env python3
"""Minimal Core402 PDF extraction client (POST /v1/pdf).

Prerequisites:
- Python 3.9+ and `requests` (`pip install requests`)
- An active Core402 API key with a prepaid USD balance
  (recharged via Stripe at https://getcore402.com — no subscriptions)

Supports both remote URLs and local PDF files encoded as base64.
Cost: $0.002 / request.
"""

import base64
import os
import sys
from pathlib import Path
from typing import Optional

import requests

API_URL = os.getenv("CORE402_PDF_URL", "https://getcore402.com/v1/pdf")
API_KEY = os.getenv("CORE402_API_KEY", "")


def extract_pdf(
    pdf_url: Optional[str] = None,
    file_path: Optional[str] = None,
    api_key: str = API_KEY,
) -> dict:
    if not api_key:
        raise ValueError(
            "CORE402_API_KEY is not set. An active Core402 API key with a prepaid "
            "USD balance (recharged via Stripe at https://getcore402.com) is required."
        )
    if bool(pdf_url) == bool(file_path):
        raise ValueError("Provide exactly one of pdf_url or file_path.")

    if pdf_url:
        payload = {"url": pdf_url}
    else:
        raw_bytes = Path(file_path).read_bytes()
        encoded = base64.b64encode(raw_bytes).decode("ascii")
        payload = {"base64": encoded}

    resp = requests.post(
        API_URL,
        headers={
            "X-API-Key": api_key,
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=30,
    )

    if resp.status_code == 402:
        info = resp.json()
        print(f"[402 Payment Required] {info.get('message', 'Insufficient balance.')}")
        print(f"Price per request: ${info.get('price_per_request_usd', 0.002)}")
        print(f"Top up at: {info.get('topup_url', 'https://getcore402.com')}")
        sys.exit(2)

    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    # Example 1: Remote PDF via URL
    sample_url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    result = extract_pdf(pdf_url=sample_url)
    print(f"Pages processed: {result['metadata']['processed_pages']}")
    print(f"Cost: ${result['cost_usd']} | Remaining balance: ${result['remaining_balance_usd']}")
    print("Page 1 text:", result["pages"][0]["text"])

    # Example 2: Local PDF via base64
    # result_local = extract_pdf(file_path="./sample.pdf")
    # print(result_local["pages"][0]["text"])
