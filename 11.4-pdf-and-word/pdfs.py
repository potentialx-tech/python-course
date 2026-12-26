# Read and merge PDFs with pypdf
from pathlib import Path

from pypdf import PdfReader, PdfWriter

merged = PdfWriter()
for path in sorted(Path("reports").glob("*.pdf")):
    reader = PdfReader(path)
    text = reader.pages[0].extract_text()
    if text:
        title = text.splitlines()[0]
    else:
        title = "no text (scanned?)"
    print(f"{path.name}: {len(reader.pages)} pp. · {title}")
    merged.append(reader)

merged.write("merged-reports.pdf")
print("Merged: merged-reports.pdf with", len(merged.pages), "pages")
