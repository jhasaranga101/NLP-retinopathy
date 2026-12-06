
import re
from app.nlp.medical_dictionary import MEDICAL_PARAMETERS


# ---------------------------------------------------------
# 1. NUMBER, UNIT, REFERENCE RANGE AND FLAG PATTERNS
# ---------------------------------------------------------

# Important: boundaries prevent extracting the "1" in HbA1c.
NUMBER = r"(?<![A-Za-z0-9])[-+]?(?:\d+(?:\.\d+)?|\.\d+)(?![A-Za-z0-9])"

UNIT = (
    r"(?:"
    r"mg\s*/\s*d[lL]|"
    r"g\s*/\s*d[lL]|"
    r"mmol\s*/\s*[lL]|"
    r"umol\s*/\s*[lL]|µmol\s*/\s*[lL]|"
    r"mIU\s*/\s*[lL]|"
    r"uIU\s*/\s*[lL]|"
    r"IU\s*/\s*[lL]|"
    r"U\s*/\s*[lL]|"
    r"10\^?\d+\s*/\s*(?:uL|µL)|"
    r"cells\s*/\s*(?:uL|µL)|"
    r"fl|pg|"
    r"ng\s*/\s*m[lL]|"
    r"µg\s*/\s*[lL]|ug\s*/\s*[lL]|"
    r"seconds?|sec|"
    r"%|"
    r"g\s*/\s*[lL]|"
    r"mEq\s*/\s*[lL]|"
    r"mL\s*/\s*min(?:\s*/\s*1\.73\s*m2)?|"
    r"mg\s*/\s*[lL]|"
    r"µg\s*/\s*m[lL]|"
    r"ng\s*/\s*[lL]|"
    r"pg\s*/\s*m[lL]|"
    r"mm\s*/\s*hr|"
    r"mm\s*/\s*h"
    r")"
)

RANGE = (
    rf"(?<![A-Za-z0-9])"
    rf"(?P<reference>{NUMBER}\s*(?:-|–|to)\s*{NUMBER})"
)

FLAG = (
    r"\b(?P<flag>VERY\s+HIGH|VERY\s+LOW|HIGH|LOW|"
    r"ABNORMAL|CRITICAL|H|L)\b"
)


# ---------------------------------------------------------
# 2. TEXT NORMALIZATION
# ---------------------------------------------------------

def normalize_line(line: str) -> str:
    line = str(line)

    replacements = {
        "：": ":",
        "−": "-",
        "—": "-",
        "–": "-",
        "µ": "µ",
    }

    for old, new in replacements.items():
        line = line.replace(old, new)

    return re.sub(r"\s+", " ", line).strip()


# ---------------------------------------------------------
# 3. MEDICAL ALIAS PREPARATION
# ---------------------------------------------------------

ALIASES = sorted(
    [
        (canonical, alias.strip())
        for canonical, names in MEDICAL_PARAMETERS.items()
        for alias in names
        if alias.strip()
    ],
    key=lambda pair: len(pair[1]),
    reverse=True
)


def find_parameter_label(text: str):
    """
    Find the longest matching medical parameter alias.
    """

    lower = text.lower()

    for canonical, alias in ALIASES:
        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(alias.lower())
            + r"(?![a-z0-9])"
        )

        match = re.search(pattern, lower, re.IGNORECASE)

        if match:
            return canonical, alias, match

    return None


# ---------------------------------------------------------
# 4. RESULT NUMBER VALIDATION
# ---------------------------------------------------------

def find_result_number(remainder: str):
    """
    Find a number that is likely to represent a laboratory result.

    Rejects numbers embedded in words, such as the 1 in HbA1c.
    Avoids numbers far away from the parameter label.
    """

    search_area = remainder[:65]

    number_match = re.search(NUMBER, search_area)

    if not number_match:
        return None

    before_number = search_area[:number_match.start()]

    # A result normally appears shortly after its test label.
    # Too many words before the number usually indicate prose.
    word_count = len(re.findall(r"[A-Za-z]+", before_number))

    has_result_separator = bool(
        re.search(r"[:=]", before_number)
    )

    if word_count > 4 and not has_result_separator:
        return None

    return number_match


# ---------------------------------------------------------
# 5. UNIT EXTRACTION
# ---------------------------------------------------------

def find_unit(text: str):
    """
    Search for a recognized unit in the result section.
    """

    match = re.search(
        rf"(?<![A-Za-z])(?P<unit>{UNIT})(?![A-Za-z])",
        text,
        re.IGNORECASE
    )

    if match:
        return match.group("unit").strip()

    return None


# ---------------------------------------------------------
# 6. REFERENCE RANGE EXTRACTION
# ---------------------------------------------------------

def find_reference_range(text: str):
    match = re.search(RANGE, text, re.IGNORECASE)

    if match:
        return match.group("reference").strip()

    return None


# ---------------------------------------------------------
# 7. FLAG EXTRACTION
# ---------------------------------------------------------

def find_reported_flag(text: str):
    match = re.search(FLAG, text, re.IGNORECASE)

    if not match:
        return None

    flag = match.group("flag").upper()

    if flag == "VERY HIGH":
        return "HIGH"

    if flag == "VERY LOW":
        return "LOW"

    return flag


# ---------------------------------------------------------
# 8. EXTRACT ONE LINE
# ---------------------------------------------------------

def extract_line(line: str, page: int, method: str):

    clean = normalize_line(line)

    if not clean:
        return None

    label_data = find_parameter_label(clean)

    if not label_data:
        return None

    canonical, alias, label_match = label_data

    # Everything after the parameter label
    remainder = clean[label_match.end():]

    number_match = find_result_number(remainder)

    # A label without a result is not automatically a result.
    # This prevents ordinary explanatory sentences becoming results.
    if not number_match:
        return None

    value = float(number_match.group())

    # Text after the extracted result
    after_value = remainder[number_match.end():]

    # Some reports place the unit after the reference range,
    # so search the complete remaining result section.
    unit = find_unit(after_value)

    reference_range = find_reference_range(after_value)

    reported_flag = find_reported_flag(after_value)

    # -----------------------------------------------------
    # Review conditions
    # -----------------------------------------------------

    review_reasons = []

    if method.upper() == "OCR":
        review_reasons.append(
            "OCR result must be checked against the original report."
        )

    if unit is None:
        review_reasons.append(
            "Unit was not recognized; verify the source report."
        )

    if reference_range is None:
        review_reasons.append(
            "Reference range was not found; verify the source report."
        )

    return {
        "parameter": canonical,
        "matched_label": alias,
        "value": value,
        "unit": unit,
        "reference_range": reference_range,
        "reported_flag": reported_flag,
        "source_text": clean,
        "page": page,
        "extraction_method": method,
        "review_required": len(review_reasons) > 0,
        "review_reason": (
            "; ".join(review_reasons)
            if review_reasons else None
        )
    }


# ---------------------------------------------------------
# 9. NEARBY-LINE MATCHING
# ---------------------------------------------------------

def extract_with_nearby_lines(lines, index, page, method):
    """
    Supports reports where a test name and result are on
    separate lines.

    Example:

        Fasting Blood Glucose
        245 mg/dL

    Only combines a parameter heading with a following line
    that starts with a numeric result.
    """

    current_line = lines[index]

    result = extract_line(current_line, page, method)

    if result:
        return result

    label_data = find_parameter_label(current_line)

    if not label_data:
        return None

    for offset in (1, 2):

        next_index = index + offset

        if next_index >= len(lines):
            break

        next_line = normalize_line(lines[next_index])

        if not next_line:
            continue

        # The next line must begin with a number.
        # Do not combine unrelated explanatory paragraphs.
        if re.match(
            r"^\s*[:=,\-]?\s*" + NUMBER,
            next_line
        ):

            combined = current_line + " " + next_line

            result = extract_line(combined, page, method)

            if result:
                return result

        else:
            # Stop when the following line is not a result line.
            break

    return None


# ---------------------------------------------------------
# 10. DUPLICATE REMOVAL
# ---------------------------------------------------------

def remove_duplicates(results):
    """
    Remove duplicate parameter results.

    Prefer a result containing a unit and reference range.
    """

    selected = {}

    for item in results:

        key = (
            item["parameter"],
            item["value"],
            item["unit"],
            item["page"]
        )

        score = 0

        if item["unit"]:
            score += 1

        if item["reference_range"]:
            score += 1

        if item["reported_flag"]:
            score += 1

        if key not in selected:
            selected[key] = (score, item)

        elif score > selected[key][0]:
            selected[key] = (score, item)

    return [
        item for score, item in selected.values()
    ]


# ---------------------------------------------------------
# 11. MAIN EXTRACTION FUNCTION
# ---------------------------------------------------------

def extract_parameters(pages):

    results = []
    unmatched = []

    for page_data in pages:

        page = page_data["page"]
        method = page_data["method"]

        lines = [
            normalize_line(line)
            for line in page_data["text"].splitlines()
        ]

        for index, line in enumerate(lines):

            if not line:
                continue

            item = extract_with_nearby_lines(
                lines,
                index,
                page,
                method
            )

            if item:

                results.append(item)

            else:

                unmatched.append({
                    "text": line,
                    "page": page,
                    "extraction_method": method
                })

    results = remove_duplicates(results)

    return results, unmatched
