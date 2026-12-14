from _helpers import var

T = "Cracking the Coding Interview"


def check_first_char(m):
    var(m, "first_char", "C")


def check_last_char(m):
    var(m, "last_char", "w")


def check_first_word(m):
    var(m, "first_word", "Cracking")


def check_reversed_text(m):
    var(m, "reversed_text", T[::-1])


def check_lowercase(m):
    var(m, "lowercase", T.lower())


def check_count_i(m):
    var(m, "count_i", T.count("i"))


def check_words(m):
    var(m, "words", ["Cracking", "the", "Coding", "Interview"])


def check_urlified(m):
    var(m, "urlified", "Cracking%20the%20Coding%20Interview")


def check_has_coding(m):
    var(m, "has_coding", True)


def check_letter_position(m):
    var(m, "letter_position", 2)
