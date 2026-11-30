# LedgerLens

### AI-Powered Invoice Processing & Validation Automation

**LedgerLens** is an AI-powered invoice processing system built using **n8n, Google Gemini, Python, Google Drive, and Google Sheets**.

The project automates PDF invoice intake, extracts structured financial information using AI, validates the extracted data with deterministic Python business rules, detects potential duplicates, and routes invoices based on validation results.

The goal is to demonstrate how AI can be combined with workflow automation and traditional programming to build a reliable, auditable invoice-processing pipeline.

> **Project Status:** Active Development — Core PDF processing and validation pipeline implemented.

---

## Motivation

Invoice processing is often repetitive and time-consuming.

Organizations may need to manually:

- Download invoice PDFs.
- Identify vendors and invoice numbers.
- Extract financial information.
- Verify VAT and invoice totals.
- Check for duplicate invoices.
- Record invoice information in spreadsheets or accounting systems.

These tasks are suitable for automation, but AI-generated information should not be trusted without validation.

LedgerLens explores an approach that combines **AI-powered extraction with deterministic business rules**.

---

## Implemented Features

### 1. Automated PDF Invoice Intake

- Monitors a designated Google Drive folder using an n8n trigger.
- Automatically detects new invoice PDFs.
- Downloads invoice files from Google Drive.
- Extracts text from text-based PDF documents.
- Passes extracted text into the AI processing pipeline.

### 2. AI-Powered Invoice Data Extraction

Uses Google Gemini to extract structured invoice information, including:

- Vendor name
- Vendor VAT ID
- Invoice number
- Invoice date
- Due date
- Currency
- Net amount
- VAT rate
- VAT amount
- Gross amount

The extracted information is converted into structured JSON using Python.

### 3. Python-Based Financial Validation

The validation engine performs deterministic checks on extracted invoice data.

Implemented validations include:

- Required-field verification
- Invoice date validation
- Future invoice date detection
- Currency validation
- VAT rate verification
- VAT calculation verification
- Gross amount verification
- Negative amount detection
- Approval threshold checking

**Example:**

```text
Net Amount:       €1,000
VAT Amount:         €190
Expected Gross:   €1,190

Extracted Gross:  €1,500

Result: VALIDATION FAILED

Reason: Gross amount mismatch
```

The invoice is flagged for review rather than silently accepted.

### 4. Duplicate Invoice Detection

LedgerLens generates a normalized invoice key based on:

```text
vendor_name + invoice_number
```

Example:

```text
mustertechnik gmbh|RE-2026-001
```

Before inserting a new invoice, the system searches Google Sheets for an existing matching key.

If a match is found:

```text
status = duplicate_detected
```

The existing invoice is not appended again during sequential processing.

**Limitation:** The current Google Sheets lookup-based approach is not concurrency-safe.

### 5. Missing Information Handling

Invoices with missing critical information are routed for review.

For example, if the vendor name is missing:

```json
{
  "vendor_name": null,
  "invoice_number": "RE-2026-004",
  "validation_passed": false,
  "duplicate_check_status": "not_checked",
  "status": "needs_review"
}
```

Invoices with incomplete duplicate keys are prevented from entering the normal duplicate-checking path.

### 6. Google Sheets Integration

Processed invoice records are stored in Google Sheets.

The system maintains fields such as:

- Invoice identification
- Vendor information
- Financial amounts
- Validation results
- Validation errors
- Duplicate-check status
- Processing status
- Processing timestamp

Current invoice statuses include:

| Status | Meaning |
|---|---|
| `validated_pending_review` | Passed current validation rules; awaiting review |
| `needs_review` | Failed validation or contains incomplete information |
| `duplicate_detected` | Existing invoice key found; duplicate attempt flagged |

**Automatic accounting approval is currently disabled.**

---

## System Architecture

```mermaid
flowchart TD
    A["Google Drive: Incoming PDFs"] --> B["Google Drive Trigger"]
    B --> C["Download Invoice PDF"]
    C --> D["Extract PDF Text"]
    D --> E["Google Gemini"]
    E --> F["Python JSON Parser"]
    F --> G["Python Validation Engine"]
    G --> H["Prepare Invoice Metadata"]

    H --> I{"Invoice Key Complete?"}

    I -- No --> J["Flag Incomplete Invoice"]
    J --> K[("Google Sheets: Needs Review")]

    I -- Yes --> L["Google Sheets: Duplicate Lookup"]
    L --> M{"Duplicate Found?"}

    M -- Yes --> N["Flag Duplicate"]

    M -- No --> O{"Validation Passed?"}

    O -- Yes --> P[("Google Sheets: Validated Invoice")]
    O -- No --> K
```

---

## Technology Stack

| Technology | Purpose |
|---|---|
| n8n Community Edition | Workflow orchestration |
| Docker & Docker Compose | Self-hosted deployment |
| Python | JSON parsing and business validation |
| Google Gemini API | AI-powered invoice extraction |
| Google Drive API | Automated PDF intake |
| Google Sheets API | Invoice storage and duplicate lookup |
| Google Cloud OAuth 2.0 | Secure Google API authentication |
| ReportLab | Synthetic PDF invoice generation |
| Git & GitHub | Version control and documentation |

---

## Repository Structure

```text
LedgerLens/
│
├── README.md
├── compose.yaml
├── .env.example
├── .gitignore
├── n8n-task-runners.json
│
├── workflows/
│   ├── 01_invoice_intake.json
│   └── 02_pdf_invoice_intake.json
│
├── scripts/
│   └── generate_test_invoice.py
│
├── sample-data/
│   └── invoice_RE-2026-007.pdf
│
├── eval/
│
└── docs/
```

The workflow exports contain the n8n automation configurations and embedded Python Code nodes.

---

## Getting Started

### Prerequisites

Before running LedgerLens, install or configure:

- Docker and Docker Compose
- Git
- Python 3
- A Google account
- Google Cloud OAuth credentials
- A Gemini API key from Google AI Studio

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/LedgerLens.git
cd LedgerLens
```

Replace `YOUR_USERNAME` with the repository owner's GitHub username.

### 2. Configure Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Generate a secure encryption key:

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

Generate another independent key for task-runner authentication.

Add the values to `.env`:

```dotenv
N8N_VERSION=2.45.4
N8N_ENCRYPTION_KEY=your_generated_encryption_key
N8N_RUNNERS_AUTH_TOKEN=your_generated_runner_token
```

Never commit `.env` to GitHub.

### 3. Start n8n

```bash
docker compose up -d
```

Verify container status:

```bash
docker compose ps
```

Open:

http://localhost:5678

Create your local n8n account if this is your first installation.

The Docker configuration includes an external task runner for executing Python Code nodes.

### 4. Configure Google Cloud

Create a Google Cloud project and enable:

- Google Sheets API
- Google Drive API

Configure OAuth consent and create an OAuth 2.0 Web Application client.

Add the redirect URI displayed by your n8n Google credentials.

For local installations, it typically resembles:

```text
http://localhost:5678/rest/oauth2-credential/callback
```

### 5. Configure n8n Credentials

Create the following credentials in n8n:

- Google Gemini API
- Google Sheets OAuth2
- Google Drive OAuth2

Use your own API keys and OAuth credentials.

### 6. Prepare Google Sheets

Create a spreadsheet named:

`LedgerLens_DB`

Create the following tabs:

```text
Invoices
RunLog
Errors
Config
```

The current implementation uses the `Invoices` tab. The remaining tabs are reserved for later monitoring and configuration features.

### 7. Import Workflows

Import the JSON files located in:

```text
workflows/
```

Import the manual invoice-processing workflow first.

Then import the PDF intake workflow.

Verify node credentials, spreadsheet references, expressions, and Google Drive folder configuration.

### 8. Generate a Synthetic Invoice

Install ReportLab:

```bash
python3 -m pip install reportlab
```

Generate a test invoice:

```bash
python3 scripts/generate_test_invoice.py
```

The script generates a synthetic invoice PDF in `sample-data/`.

### 9. Execute the Automation

Create the following folders in Google Drive:

```text
LedgerLens/
├── incoming/
├── processed/
└── rejected/
```

Configure the Google Drive Trigger to monitor `incoming/`.

Publish the PDF intake workflow.

Upload a new synthetic invoice PDF to the incoming folder.

LedgerLens will detect the file, extract its contents, validate the invoice, check for duplicates, and store the result in Google Sheets.

---

## Security and Design Decisions

### AI Extraction + Deterministic Validation

Gemini is responsible for extracting information.

Python independently checks financial consistency and business rules.

This separation reduces reliance on unchecked AI output.

### Human Review Before Approval

The current implementation marks validated invoices as:

```text
validated_pending_review
```

Invoices that fail validation receive:

```text
needs_review
```

Automatic accounting approval is not implemented.

### Synthetic Test Data

Development and testing use synthetic invoices rather than real company financial records.

### Credential Protection

- API keys are not intentionally included in exported workflows.
- Credentials are configured locally in n8n.
- Environment variables are stored in `.env`.
- Sensitive files are excluded through `.gitignore`.
- Workflow exports should be inspected before public distribution.

---

## Current Limitations

- Optimized for text-based PDF invoices.
- Scanned PDFs require OCR or multimodal extraction.
- Financial validation currently supports simple EUR invoices.
- Duplicate detection is not safe against concurrent inserts.
- Google Sheets is used instead of a transactional database.
- Human approval through Telegram is not implemented.
- Centralized error logging and ROI monitoring are planned.
- No comprehensive field-level extraction accuracy benchmark has been completed.

---

## License

MIT — subject to adding a `LICENSE` file to the repository.

---

## About This Project

LedgerLens is a portfolio project developed to demonstrate practical experience in:

- AI-powered automation
- Workflow orchestration
- Python programming
- API integration
- Financial data validation
- Docker-based deployment
- Data processing
- System reliability and error handling
- Git-based version control

