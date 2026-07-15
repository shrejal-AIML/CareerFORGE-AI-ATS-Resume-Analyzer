from pypdf import PdfReader
import re


def extract_contact(pdf_path):

    # Read PDF
    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    # Remove spaces
    clean_text = text.replace(" ", "")

    # Extract Email
    email = re.findall(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        clean_text
    )

    # Extract Phone
    phone = re.findall(
        r'\+91[-]?\d{10}',
        clean_text
    )

    # Extract GitHub
    github = re.findall(
        r'https://github\.com/[^\s|]+',
        clean_text
    )

    # Extract LinkedIn
    linkedin = re.findall(
        r'https://www\.linkedin\.com/[^\s|]+',
        clean_text
    )

    # Extract Name
    name = text.split("\n")[0].replace(" ", "")

    contact_details = {
        "name": name,
        "email": email[0] if email else "Not Found",
        "phone": phone[0] if phone else "Not Found",
        "github": github[0] if github else "Not Found",
        "linkedin": linkedin[0] if linkedin else "Not Found"
    }

    return contact_details