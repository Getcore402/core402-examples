# Core402 Examples (v1.4.1)

Lightweight code examples and workflow blueprints for integrating Core402 M2M scraping and PDF extraction pay-per-request API endpoints.

## Endpoints & Pricing
Pay-per-request via a prepaid USD balance (recharged through Stripe). No monthly subscriptions.

- **Web Scraping** (`POST https://getcore402.com/v1/scrape`) — **$0.001 / request**  
  Clean HTML-to-JSON extraction with optional server-side CSS `selectors`, plus `missing_selectors` and `has_missing_selectors` for silent failure detection.
- **PDF Extraction** (`POST https://getcore402.com/v1/pdf`) — **$0.002 / request**  
  Structured text and metadata extraction from PDF documents (`url` or `base64` input).

Documentation & interactive examples: [https://core402.dev](https://core402.dev)  
API Portal: [https://getcore402.com](https://getcore402.com)

## Prerequisites & Authentication
- **API Key & Prepaid Balance**: You need an active Core402 API key with a prepaid **USD balance** (recharged via **Stripe** at [https://getcore402.com](https://getcore402.com)). No monthly subscriptions.
- Pass your API key in the `X-API-Key` header on every request.
- For the Python examples: Python 3.9+ and `requests` (`pip install requests`).

## Structure
- `python/`: Python client scripts demonstrating HTTP 402 handling, server-side CSS `selectors` extraction (`/v1/scrape`), and PDF extraction via `url` or `base64` (`core402_pdf_client.py` for `/v1/pdf`).
- `workflows/`: Integration templates (Make / n8n JSON blueprints).
