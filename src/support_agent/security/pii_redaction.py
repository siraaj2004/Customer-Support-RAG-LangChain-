import re


def redact_pii(text):
    text = re.sub(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b", "[EMAIL]", text)
    text = re.sub(r"(?<!\d)(?:\+?\d[\s-]?){10,13}(?!\d)", "[PHONE]", text)
    text = re.sub(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b", "[CARD]", text)
    return text
