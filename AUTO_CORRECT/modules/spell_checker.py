from spellchecker import SpellChecker

spell = SpellChecker()

CUSTOM_WORDS = {
    "helo": "hello",
    "helllo": "hello",
    "frend": "friend",
    "frends": "friends",
    "lerning": "learning",
    "programing": "programming",
    "sucessful": "successful",
    "softwere": "software",
    "enginer": "engineer",
    "artifical": "artificial",
    "inteligence": "intelligence",
    "intresting": "interesting",
    "beautifull": "beautiful",
    "recieve": "receive",
    "definately": "definitely",
    "enviroment": "environment",
    "goverment": "government",
    "knowlege": "knowledge"
}


def check_spelling(word):

    return word.lower() not in CUSTOM_WORDS and word.lower() not in spell


def correct_word(word):

    lower_word = word.lower()

    if lower_word in CUSTOM_WORDS:
        return CUSTOM_WORDS[lower_word]

    corrected = spell.correction(lower_word)

    if not corrected:
        return word

    # Avoid replacing words with very different spellings
    if edit_distance(lower_word, corrected) > 2:
        return word

    return corrected


def edit_distance(a, b):

    previous = list(range(len(b) + 1))

    for i, char_a in enumerate(a, 1):

        current = [i]

        for j, char_b in enumerate(b, 1):

            cost = 0 if char_a == char_b else 1

            current.append(
                min(
                    current[-1] + 1,
                    previous[j] + 1,
                    previous[j - 1] + cost
                )
            )

        previous = current

    return previous[-1]