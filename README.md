# LedgerLens

### AI-Powered Invoice Processing Automation

LedgerLens is an AI-powered invoice processing workflow built
using n8n, Google Gemini, Python, and Google Sheets.

The project aims to automate invoice data extraction,
validate financial information, detect duplicates,
and support human-in-the-loop approvals.

## Project Status

🚧 Work in Progress

Current milestone: Invoice extraction, validation,
Google Sheets integration, and basic duplicate detection.

## Architecture

```text
Manual Trigger
      |
      v
Sample Invoice
      |
      v
Google Gemini
      |
      v
Python JSON Parser
      |
      v
Python Validation Engine
      |
      v
Prepare Invoice Metadata
      |
      v
Google Sheets Duplicate Lookup
      |
      v
Duplicate Check
      |
      +-- Duplicate --> Flag Duplicate
      |
      +-- New Invoice
              |
              v
        Validation Check
              |
         +----+----+
         |         |
        Valid    Invalid
         |         |
         v         v
      Store      Store
      Invoice    Flagged Invoice
```

## Tech Stack

- n8n Community Edition
- Docker and Docker Compose
- Python
- Google Gemini API
- Google Sheets API
- Google Cloud OAuth 2.0

## Implemented Features

- AI-based invoice data extraction
- Structured JSON parsing using Python
- Invoice date validation
- VAT calculation validation
- Gross amount verification
- Approval threshold checking
- Basic duplicate invoice detection
- Google Sheets integration
- Validation-based workflow routing

## Planned Features

- PDF invoice intake
- Telegram-based human approval
- Centralized error handling
- Workflow execution logging
- ROI monitoring dashboard
- Synthetic invoice evaluation dataset

## Getting Started

### Requirements

- Docker and Docker Compose
- Google account
- Google Gemini API access
- Google Cloud OAuth credentials

### Setup

1. Clone the repository.
2. Copy `.env.example` to `.env`.
3. Generate your own encryption and runner authentication keys.
4. Start n8n using Docker Compose.
5. Open http://localhost:5678.
6. Import `workflows/01_invoice_intake.json`.
7. Configure your own Gemini and Google Sheets credentials.
8. Create a Google Sheet with the expected invoice columns.

### Start n8n

```bash
docker compose up -d
```

### Stop n8n

```bash
docker compose down
```

Do not use `docker compose down -v` unless you intend
to remove persistent Docker volumes.

## Security

- API keys are not included in this repository.
- Credentials must be configured locally in n8n.
- Environment variables are stored in `.env`.
- Synthetic invoices are used during development.
- Automatic approval is disabled during initial testing.

## Limitations

- The current prototype uses manually supplied invoice text.
- Duplicate detection is not concurrency-safe.
- Google Sheets is used as prototype storage.
- Financial validation currently supports simple EUR invoices.
- Human review and PDF intake are not yet implemented.

## Future Improvements

- Add automated PDF intake using Google Drive.
- Implement Telegram approve/reject workflows.
- Improve duplicate detection using database constraints.
- Add extraction accuracy benchmarking.
- Build an ROI dashboard with Looker Studio.

## Author

Developed as a portfolio project demonstrating
AI automation, Python, workflow orchestration,
API integration, and financial validation.