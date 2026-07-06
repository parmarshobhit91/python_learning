import re

# Without the 'r', Python thinks \b means "backspace"
# With the 'r', it correctly means "word boundary" to the regex engine
pattern = r"\bword\b"


# What is word boundary ?

# ex: The cat sat
# pattern: cat
# r"\bcat\b"
# this \b indicates word boundary, it can be either white spaces, comma, or anything else other than A-Z, a-z, 0-9