# Word certificates with python-docx
from docx import Document

DATE = "November 23, 2026"
attendees = ["Anna Taylor", "Brian Davis", "Carla Reed"]

for name in attendees:
    document = Document()
    document.add_heading("Certificate of Participation", level=0)
    paragraph = document.add_paragraph("This is to certify that ")
    paragraph.add_run(name).bold = True
    paragraph.add_run(" took part in the Python automation workshop.")
    document.add_paragraph(f"Date: {DATE}")
    filename = f"certificate-{name.lower().replace(' ', '-')}.docx"
    document.save(filename)
    print("Created:", filename)
