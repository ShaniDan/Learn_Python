# Solutions for lesson 03.

text = "Cracking the Coding Interview"

first_char = text[0]
last_char = text[-1]
first_word = text[:8]            # or text.split()[0]
reversed_text = text[::-1]
lowercase = text.lower()
count_i = text.count("i")
words = text.split()
urlified = text.replace(" ", "%20")
has_coding = "Coding" in text

letter = "c"
letter_position = ord(letter) - ord("a")
