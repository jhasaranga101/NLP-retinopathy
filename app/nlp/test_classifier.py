
import re

from app.nlp.test_dictionary import MEDICAL_TESTS


def normalize_text(text):
    return re.sub(r"\s+", " ", str(text).lower()).strip()


def identify_test(source_text, parameter):
    """
    Identify the medical test associated with an extracted parameter.
    """

    text = normalize_text(source_text)
    parameter = normalize_text(parameter)

    # FBS reports sometimes write:
    # GLUCOSE, FASTING, 245 mg/dL

    if "fasting" in text and "glucose" in text:
        return "Fasting Blood Sugar (FBS)"

    if "random" in text and "glucose" in text:
        return "Random Blood Sugar (RBS)"

    if "postprandial" in text:
        return "Postprandial Blood Sugar (PPBS)"

    # Direct parameter-to-test associations

    if parameter == "hba1c":
        return "HbA1c"

    if parameter == "fasting blood glucose":
        return "Fasting Blood Sugar (FBS)"

    if parameter == "random blood glucose":
        return "Random Blood Sugar (RBS)"

    # Search for explicit test names in the result line

    for test_name, aliases in MEDICAL_TESTS.items():
        for alias in sorted(aliases, key=len, reverse=True):
            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(alias.lower())
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, text):
                return test_name

    # Do not guess a test when evidence is insufficient.
    return "Unidentified Test"


def group_parameters_by_test(parameters):
    """
    Group extracted parameters under their corresponding tests.
    """

    grouped = {}

    for item in parameters:

        test_name = identify_test(
            item.get("source_text", ""),
            item.get("parameter", "")
        )

        if test_name not in grouped:
            grouped[test_name] = []

        grouped[test_name].append({
            "parameter": item["parameter"],
            "value": item["value"],
            "unit": item.get("unit"),
            "reference_range": item.get("reference_range"),
            "status": item.get("reported_flag")
        })

    return [
        {
            "test_name": test_name,
            "parameters": test_parameters
        }
        for test_name, test_parameters in grouped.items()
    ]
