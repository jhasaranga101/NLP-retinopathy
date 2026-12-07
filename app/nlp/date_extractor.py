
import re
from datetime import datetime

# Labels commonly used for laboratory test dates
DATE_LABELS = [
    "collection date",
    "collected on",
    "collected date",
    "sample collection date",
    "specimen collection date",
    "specimen collected",
    "specimen date",
    "test date",
    "date of test",
    "date of report",
    "report date",
    "date reported",
    "reporting date",
    "received date",
    "sample received",
    "date"
]

DATE_PATTERN = (
    r"(\d{4}[-/.]\d{1,2}[-/.]\d{1,2}"
    r"|\d{1,2}[-/.]\d{1,2}[-/.]\d{4}"
    r"|\d{1,2}[- ](?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[- ,]+\d{4}"
    r"|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4})"
)

DATE_FORMATS = [
    "%Y-%m-%d",
    "%Y/%m/%d",
    "%Y.%m.%d",
    "%d/%m/%Y",
    "%d-%m-%Y",
    "%d.%m.%Y",
    "%d %b %Y",
    "%d-%b-%Y",
    "%d %B %Y",
    "%d-%B-%Y",
    "%B %d, %Y",
    "%B %d %Y",
    "%b %d, %Y",
    "%b %d %Y",
]


def parse_date(date_text):
    date_text = re.sub(r"\s+", " ", date_text.strip())

    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(
                date_text,
                fmt
            ).strftime("%Y-%m-%d")
        except ValueError:
            continue

    return None


def extract_report_date(pages):

    for page in pages:

        text = page.get("text", "")
        text = re.sub(r"\s+", " ", text)

        for label in DATE_LABELS:

            pattern = (
                rf"\b{re.escape(label)}\b"
                rf"\s*[:\-]?\s*"
                rf"{DATE_PATTERN}"
            )

            match = re.search(
                pattern,
                text,
                re.IGNORECASE
            )

            if match:
                parsed_date = parse_date(match.group(1))

                if parsed_date:
                    return parsed_date

    return None
