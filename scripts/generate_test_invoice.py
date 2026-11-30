from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

# Output directory
output_dir = Path("sample-data")
output_dir.mkdir(exist_ok=True)

file_path = output_dir / "invoice_RE-2026-005.pdf"

# Create PDF
pdf = canvas.Canvas(str(file_path), pagesize=A4)

width, height = A4

pdf.setFont("Helvetica-Bold", 18)
pdf.drawString(50, height - 60, "RECHNUNG")

pdf.setFont("Helvetica", 11)

invoice_lines = [
    "Mustertechnik GmbH",
    "Berlin, Deutschland",
    "USt-IdNr: DE123456789",
    "",
    "Rechnungsnummer: RE-2026-005",
    "Rechnungsdatum: 10.11.2026",
    "Faelligkeitsdatum: 24.11.2026",
    "",
    "Beschreibung: IT Consulting Services",
    "",
    "Nettobetrag: 1000,00 EUR",
    "Mehrwertsteuer (19%): 190,00 EUR",
    "Gesamtbetrag: 1190,00 EUR",
]

y_position = height - 110

for line in invoice_lines:
    pdf.drawString(50, y_position, line)
    y_position -= 22

pdf.save()

print(f"Invoice created: {file_path}")