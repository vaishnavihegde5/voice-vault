import re

PATTERNS = {
    "email": r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b",
    "phone": r"(?<!\w)(?:\+?\d[\d .()-]{7,}\d)(?!\w)",
    "card-like number": r"\b(?:\d[ -]*?){13,16}\b",
}


def redact(text: str) -> tuple[str, list[str]]:
    found = []
    for label, pattern in PATTERNS.items():
        if re.search(pattern, text):
            found.append(label)
            text = re.sub(pattern, f"[{label.upper()} REDACTED]", text)
    return text, found
