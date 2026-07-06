# ORDINARY CHARACTERS
"""
Ordinary Characters: A-Z, a-z, 0-9, @, # _, :, , etc
"""

# CORE SPECIAL CHARACTERS
"""
CORE SPECIAL CHARACTERS

1. .(dot, The Wildcard): Matches any single character(except a new line).

    Pattern: c.t
    Matches: cat, cot, cqt, c9t

2. ^(caret, The Start Anchor): Forces the match to happen at the very beginning of the text.

    Pattern: ^Hello
    Matches: "Hello world"
    Misses: "She said Hello"

3. $(dollar, The End Anchor): Forces the match to happen at the very end of the text.

    Pattern: bye$
    Matches: "Goodbye"
    Misses: "Goodbye everyone"

4. \(The Escape Artist): If we want to search for a literal period . or question mark ?, we have to "escape" it with a backslash so regex knows it's not a special command.

    Pattern: Mr\. (Matches exactly "Mr.")
"""

# REPEATATION QUALIFIERS(HOW MANY TIMES)
"""
1. *(zero or more): The character before it can be missing or repeat forever.

    Pattern: ah*
    Matches: a(zero h's), ah, ahhhhh

2. +(one or more): The character before it must appear atleast once.

    Pattern: ah+
    Matches: ah, ahhhhh
    Misses: a (needs at least one 'h')

3. ?(optional - zero or one):  The character before it is optional.

    Pattern: colou?r
    Matches: color or colour (The 'u' is optional)

4. {m,n} (A specific range): Tells regex exactly how many repeatations you want.

    Pattern: a{2,4} (Matches 2, 3, or 4 'a's)
    Matches: aa, aaa, aaaa

5. {m}: Tells regex exact m times

    Pattern: a{5}
    Matches: aaaaa

    Pattern: \d{4}
    Matches: 2025, 2026, 0000, 2223

6. {m,}: Tells regex atleast m times

    Pattern: a{3,}
    Matches: aaa, aaaa, aaaaa, aaaaaaa
"""

# GREEDY VS NON-GREEDY (? modifier)
"""
Let assume text: [Apple] and [Banana]

    Greedy(.*): If we search for \[.*\], it grabs from the first [ to the very last ].
    Result: [Apple] and [Banana]

    Non-Greedy(.*?): If we search for \[.*?\] adding a ? tells it to stop at the very first opportunity.
    Result: [Apple]

    This is called as LAZY VERSION.
    Every quantifier has this lazy version.
    *?
    +?
    ??
    {m,n}?
"""

# SETS AND ALTERNATIONS (CHOOSING OPTIONS)
"""
1. [] (The Character Menu): Match any one character inside the brackets.

    Pattern: c[aou]t
    Matches: cat, cot, cut
    Ranges: [a-z] means any lowercase letter; [0-9] means any number.
    Inverting(^ inside brackets): [^0-9] means "any character that is not a number".

2. | (The OR Operator): Matches the left side OR the right side.

    Pattern: cat|dog
    Matches: cat or dog
"""

# GROUPS AND EXTENSIONS(?...)
"""
1. (...) (Capturing Group): Groups part of the pattern and remembers what it matches.

    Pattern: (ha)+
    Matches: ha, hahaha(repeats the whole group ha, not only just 'a')

    Example 1:
    Pattern: (cat)
    Text: I have a cat.
    Match: cat
    Captured Group 1: cat

    Example 2:
    Pattern: (\d+)-(\d+)
    Text: 123-456
    Matches:
        Full match: 123-456
        Group 1: 123
        Group 2: 456
    

        # PYTHON CODE
        import re
        text = "123-456"
        match = re.search(r"(\d+)-(\d+)", text)
        print(match.group(0))  # 123-456
        print(match.group(1))  # 123
        print(match.group(2))  # 456

2. (?:...) (Non-Capturing Group): Groups parts of the regex but does not save them.

    Example 1: Suppose we want to match both:
        Mr. John
        Mrs. Alice
    Pattern: (?:Mr|Mrs)\. \w+
    
    Here (?:Mr|Mrs) match either Mr or Mrs
    don't save which one matched

    Matches: Mr. John
             Mrs. Alice

    Example 2: 
    Pattern: (?:ha)+
    Text: hahaha
    Matches: hahaha (Unlike (ha)+ , nothing is captured)

3. (?P<name>...) (Named Group): capturing group with a meaningful name.

    Example 1: Extract date
    Pattern: (?P<day>\d{2})/({P<month>\d{2})/(?P<year>\d{4})
    Text: 15/08/2025
    Captured Values: 
        day: 15
        month: 08
        year: 2025
    
    # PYTHON CODE
    import re
    text = "15/08/2025"
    match = re.search(
        r"(?P<day>\d{2})/(?P<month>\d{2})/(?P<year>\d{4})",
        text
    )
    print(match.group("day"))    # 15
    print(match.group("month"))  # 08
    print(match.group("year"))   # 2025

    Example 2: Extract an email
    Pattern: (?P<username>\w+)@(?P<domain>\w+\.\w+)
    Text: alice@gmail.com
    Captured Values: 
        username: alice
        domain: gmail.com

    # PYTHON CODE
    import re
    text = "alice@gmail.com"
    match = re.search(
        r"(?P<username>\w+)@(?P<domain>\w+\.\w+)",
        text
    )
    print(match.group("username"))  # alice
    print(match.group("domain"))    # gmail.com
"""

# SPECIAL SEQUENCES (SHORTHANDS)
"""
quick shortcuts instead of writing long brackets

1. \d (digits): matches [0-9]
2. \D (not digits): matches anything except a number
3. \w (word character): matches any letter, number, or underscore _
4. \s (space): Matches spaces, tabs, or newlines.
5. \b (word boundary): Makes sure your match is a whole, standalone word.

    Pattern: \bcat\b
    Matches: "The cat slept."
    Misses: "The catch was great." (because 'cat' is trapped inside 'catch')
6. \W (opposite of \w): matches @, #, !, %
7. \S (opposite of \s): matches anything that isn't whitespace.
8. \B (opposite of \b): 
    
    Pattern: \Bcat\B
    Matches: concatenate
9. \A : Beginning of entire string or Matches only at the start of the string.
10. \Z : End of entire string or Matches only at the end of the string.
"""

# MODULE FLAGS
"""
TO CHANGE RULES

1. re.IGNORECASE(or re.I): Makes our search ignore upper/lowercase.
    cat will now match CAT, Cat, or caT

    # PYTHON CODE
    import re
    text = "Cat cat CAT cAt"
    matches = re.findall(r"cat", text, re.IGNORECASE)

    # PYTHON CODE
    import re
    text = "Python PYTHON python PyThOn"
    for match in re.finditer(r"python", text, re.I):
        print(match.group())

    OUTPUT:
        Python
        PYTHON
        python
        PyThOn

2. re.MULTILINE(or re.M):
    ^ matches only the beginning of the entire string
    $ matches only the end of the entire string
    With re.MULTILINE, they match the start and end of the every line.

    Example 1: without re.MULTILINE
    import re
    text =  '''Apple
            Banana
            Apple Pie
            Orange'''
    matches = re.findall(r"^Apple", text)
    print(matches)
    Output:
        ['Apple']

    Example 2: with re.MULTILINE
    import re
    text = '''Apple
            Banana
            Apple Pie
            Orange'''
    matches = re.findall(r"^Apple", text, re.MULTILINE)
    print(matches)
    Output: 
        ['Apple', 'Apple']

    same is with $ this also

3. re.DOTALL(r.S): It matches letters, digits, spaces, punctuation, newlines

    Example: Hello 
             World

    Pattern: Hello.*World

    # PYTHON CODE
    import re
    text = '''Hello
    World'''
    match = re.search(r"Hello.*World", text, re.DOTALL)
    print(match.group())

4. verbose flag(re.X): Large regex becomes unreadable

    Example: \d{4}-\d{2}-\d{2}
    but imagine
    ([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+)\.[A-Za-z]{2,}
    
    while using verbose
    # PYTHON CODE
    import re
    pattern = r'''
    \d{4}   # Year
    -       # Dash
    \d{2}   # Month
    -       # Dash
    \d{2}   # Day
    '''
    re.search(pattern, "2025-03-23", re.VERBOSE)

    NOTICE: 
        spaces are ignored
        line breaks are ignored
        comments are ignored
    
5. ASCII flag(re.A)
    import re
    text = "café"
    print(re.findall(r"\w+", text, re.ASCII))

    OUTPUT: ['caf']

6. Raw Strings(r""):
    Blackslash means two different things
    Python uses: "\n" for newline
    Regex uses: \d for digit
    This conflict.

    Example 1: Without raw strings
    pattern = "\\d+"
    python sees \\
    and converts it into \
    which regex finally receives. and works.. but this is ugly

    Instead
    pattern = r"\d+"
    now python leaves everything untouched.
    Regex gets \d+, exactly what we wanted

7. Character detail set ([]) 
    Matches any one character from the list
    for ex: [abc]
        it matches either a, or b, or c

    Example 1:
    Text: apple
    Pattern: [abc]
    Matches: a

8. Special characters outside []
    Example: (cat) these parenthesis doesn't mean match parenthesis instead they mean create a capturing group.
    Similarly ex: a+b doesn't mean plus here instead it means repeat the previous character one or more time.

9. Inside [], Most Special Characters Lose Their Meaning
    Example: [()], these doesn't create a group instead it means match () parenthesis.
    Example: [+*?], these also lose meaning here and means match these symbols ex: 5*4+3?

10. Characters That Are Still Special Inside []

a. ^ 
    if ^ is the first character, it means NOT
    Example: [^0-9]
    Matches anything except a digit

    if ^ is not the first character, 
    Example: [a^b]
    Matches: a, ^, b

b. -
    creates a range
    Example: [a-z]
    Matches: characters from a to z

    But suppose we actually want to match dash itself then
    
    OPTION 1:
    Escape it: [a\-z]

    OPTION 2:
    Put it at the beginning: [-az]

    OPTION 3:
    Put it at the end: [az-]

c. ]
    normally it ends the character set, so we can match itself using escape
    Example: [\]]
    
11. Backreferences (\1, \2, ...)
    If we want the same text to appear twice.
    Example: "hello hello"
             should match but
             "hello world" 
             should not

    What is a Backreference?
    A backreference tells regex:
    "Go back to an earlier capturing group and match exactly the same text again."
    Step 1:
    Capture something.
    Step 2:
    Repeat exactly that samething.

    Example 1:
    Pattern: (\w+) \1
    Text: hello hello
    Matches: hello hello

    Example 2:
    Pattern: (\d+)-\1
    Text: 123-123
    Matches: 123-123
    Fails: 123-456

12. Named Backreferences
    Numbering groups work, but what if there are too many groups ie \1 \2 \3 \4 \5
    so we give names to groups

    Example 1:
    Pattern: (?P<quote>['"]).*?(?P=quote)
    Split the above pattern in smaller parts
    part 1: 
        (?P<quote>['"])
        a group called quote which captures ' and "
        example text = "Hello"
        group quote contains "
    part 2:
        .*?
        reads everything lazily
        so it reads Hello
    part 3:
    (?P=quote)
    means match whatever the group named ie quote earlier caputerd "
    so regex expects another "

13. Lookarounds
    It's simply like a security guard, it checks for ID but doesn't keep the ID
    There are 4 kinds of lookarounds:

a. Positive Lookaheads:
    (?=...)
    meaning: check what comes next
    if it matches, continue, otherwise fail
    example:
        Pattern: Python(?=3)
        Text: Python3
        so regex first matches Python
        then looks ahead
        next character is 3
        exactly what we wanted
        so Python is returned
        NOTE: 3 is not part of the match
    
    Real life example: suppose we want prices followed by USD
    Pattern: \d+(?=USD)
    Text: 235 USD
    Matches: 235 NOT USD

b. Negative Lookaheads:
    (?!...)
    meaning: the next thing must NOT be this.
    Pattern: Python(?!3)
    Text: Python2 matches
    but Python3 not matches

c. Positive Lookbehind:
    (?<=...)
    meaning: make sure these characters exist immediately before me
    example:
        Pattern: (?<=\$)d+
        Text: Price: $250
        Regex reaches 250 looks behind and sees $ perfect so returns
        250 NOTE $ is NOT included
    
d. Negative. Lookbehind:
    (?<!...)
    meaning: the previous characters must NOT match
    example: 
        Pattern: (?<!\$)\d+
        Text: 250 matches
        but $250 fails because there is a $ behind

14. Comments
    Regex can contain comments

    Example: (?#This matches digits)\d+
    regex ignores: This matches digits
    and only sees \d+
    but this is rarely used nowadays people prefer re.VERBOSE

15. Inline flags
    generally outside the regex ie
    re.search(pattern, text, re.I)

    but we can pass flags inside the regex also
    (?i)cat
    means
    TURN ON
    IGNORECASE for this regex

    (?m)^Hello
    means
    TURN NO
    MULTILINE

16. Partial flags
    example: (?i:cat)
    only cat
    ignores case.

    Suppose pattern
    (?i:cat) Dog
    matches
    cat Dog
    NOT cat dog
    because only cat is case insensitve

17. Conditional Groups
    think of like
    if group_exists:
        yes_pattern
    else:
        no_pattern

    regex syntax:
        (?(group)yes-pattern|no-pattern)
    example:
        Pattern: (<)?(\w+@\w+\.\w+)(?(1)>|$)
        break it
        
        part 1:
        (<)?
        optionally match <
        if found, store it in Group 1

        part 2:
        (\w+@\w+\.\w+)
        read an email

        part 3:
        (?(1)>|$)
        means IF group 1 exists
        expect > ELSE expect end of the string.

        Example 1:
        Text: <alice@example.com>
        Group 1: < exists
        Therefore regex demands > at the end
        Found.
        Match.

        Example 2:
        Text: alice@example.com
        Group 1 doesn't exist.
        Therefore regex expects $ (end of the string)
        Match.

        Example 3:
        Text: <alice@example.com
        Group 1 exists
        regex expects >
        didn't find it
        failed

        Example 4:
        Text: alice@example.com>
        group 1 doesn't exist.
        regex expects end of the string.
        Instead finds >
        Fail.
"""