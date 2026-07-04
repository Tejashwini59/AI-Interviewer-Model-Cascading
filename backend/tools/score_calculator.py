import re


def extract_score(feedback):
    """
    Extract score like '8/10' from Gemini's feedback.
    """

    match = re.search(r'(\d+)\s*/\s*10', feedback)

    if match:
        return int(match.group(1))

    return 0