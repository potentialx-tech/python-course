# Email the certificates, with a template and an attachment
import mimetypes
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path
from string import Template

SERVER = os.environ.get("SMTP_SERVER", "localhost")
PORT = int(os.environ.get("SMTP_PORT", "1025"))
USER = os.environ.get("SMTP_USER")
PASSWORD = os.environ.get("SMTP_PASSWORD")
SENDER = "workshops@example.com"
WORKSHOP = "Automation with Python"

TEMPLATE = Template("""Hi $name,

Thanks for taking part in the "$workshop" workshop.
Your certificate is attached.

Best regards.""")

attendees = [
    ("Anna Taylor", "anna@example.com"),
    ("Brian Davis", "brian@example.com"),
    ("Carla Reed", "carla@example.com"),
]


def build_email(name, address):
    message = EmailMessage()
    message["From"] = SENDER
    message["To"] = address
    message["Subject"] = "Your workshop certificate"
    body = TEMPLATE.substitute(name=name, workshop=WORKSHOP)
    message.set_content(body)
    filename = f"certificate-{name.lower().replace(' ', '-')}.docx"
    path = Path("certificates") / filename
    kind, _ = mimetypes.guess_type(path)
    main, sub = kind.split("/")
    message.add_attachment(path.read_bytes(), maintype=main,
                           subtype=sub, filename=path.name)
    return message


with smtplib.SMTP(SERVER, PORT, timeout=10) as server:
    if USER:
        server.starttls()
        server.login(USER, PASSWORD)
    for name, address in attendees:
        server.send_message(build_email(name, address))
        print("Sent to", address)
