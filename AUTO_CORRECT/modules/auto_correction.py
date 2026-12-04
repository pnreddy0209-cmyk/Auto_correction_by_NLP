import re

from modules.spell_checker import correct_word


def preserve_case(original, corrected):

    if original.isupper():
        return corrected.upper()

    if original.istitle():
        return corrected.capitalize()

    return corrected.lower()


def auto_correct_text(text):

    corrections = {}

    def replace_word(match):

        original = match.group()

        # Ignore very short words
        if len(original) <= 2:
            return original

        corrected = correct_word(original)

        corrected = preserve_case(
            original,
            corrected
        )

        if corrected.lower() != original.lower():

            corrections[original] = corrected

        return corrected

    corrected_text = re.sub(
        r"[A-Za-z]+",
        replace_word,
        text
    )

    return corrected_text, corrections