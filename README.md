# Core402 Examples (v1.4.0)

Lightweight code examples and workflow blueprints for integrating Core402 M2M scraping and PDF extraction pay-per-request API endpoints.

## Endpoints & Pricing
Pay-per-request via a prepaid USD balance (recharged through Stripe). No monthly subscriptions.

- **Web Scraping** (`POST https://getcore402.com/v1/scrape`) — **$0.001 / request**  
  Clean HTML-to-JSON extraction with optional server-side CSS `selectors`.
- **PDF Extraction** (`POST https://getcore402.com/v1/pdf`) — **$0.002 / request**  
  Structured text and metadata extraction from PDF documents (`url` or `base64` input).

Documentation & interactive examples: [https://core402.dev](https://core402.dev)  
API Portal: [https://getcore402.com](https://getcore402.com)

## Authentication
Pass your API key in the `X-API-Key` header on every request.

## Structure
- `python/`: Python client script demonstrating HTTP 402 handling and server-side CSS `selectors` extraction.
- `workflows/`: Integration templates (Make / n8n JSON blueprints).
