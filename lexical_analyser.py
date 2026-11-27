import re
from collections import Counter

KEYWORDS = {
    "if", "else", "while", "int", "float", "farouk"
}

TOKEN_PATTERNS = [
    ("COMMENT", r"//[^\n]*"),
    ("WHITESPACE", r"\s+"),
    ("INVALID_IDENTIFIER", r"\d+[A-Za-z_]\w*"),
    ("LEADING_ZERO", r"0\d+"),
    ("REAL", r"(?:0|[1-9]\d*)\.\d+"),
    ("INTEGER", r"0|[1-9]\d*"),
    ("IDENTIFIER", r"[A-Za-z_]\w*"),
    ("OPERATOR", r"==|!=|<=|>=|[+\-*/<>]"),
    ("ASSIGNMENT", r"="),
    ("SEPARATOR", r"[;,(){}]"),
    ("INVALID", r"."),
]

pattern = "|".join(
    f"(?P<{name}>{regex})"
    for name, regex in TOKEN_PATTERNS
)

TOKEN_REGEX = re.compile(pattern)


def lexical_analyzer(source_code):
    tokens = []
    errors = []
    line_number = 1

    for match in TOKEN_REGEX.finditer(source_code):
        token_type = match.lastgroup
        lexeme = match.group()

        if token_type in ("COMMENT", "WHITESPACE"):
            line_number += lexeme.count("\n")
            continue

        if token_type == "IDENTIFIER":
            if lexeme in KEYWORDS:
                token_type = "KEYWORD"

        if token_type == "INVALID_IDENTIFIER":
            errors.append({
                "lexeme": lexeme,
                "line": line_number,
                "message": "Invalid identifier starting with a number"
            })

        elif token_type == "LEADING_ZERO":
            errors.append({
                "lexeme": lexeme,
                "line": line_number,
                "message": "Integer cannot start with zero"
            })

        elif token_type == "INVALID":
            errors.append({
                "lexeme": lexeme,
                "line": line_number,
                "message": "Invalid character"
            })

        else:
            tokens.append({
                "type": token_type,
                "lexeme": lexeme,
                "line": line_number
            })

        line_number += lexeme.count("\n")

    return tokens, errors


def display_tokens(tokens):
    print("\nTOKENS:")
    print("-" * 40)

    for token in tokens:
        print(
            f"Type: {token['type']:<12} "
            f"Lexeme: {token['lexeme']:<10} "
            f"Line: {token['line']}"
        )


def display_errors(errors):
    print("\nLEXICAL ERRORS:")
    print("-" * 40)

    if not errors:
        print("No lexical errors.")
        return

    for error in errors:
        print(
            f"Lexeme: {error['lexeme']:<10} "
            f"Line: {error['line']} "
            f"Error: {error['message']}"
        )


def display_statistics(tokens):
    print("\nTOKEN STATISTICS:")
    print("-" * 40)

    statistics = Counter(token["type"] for token in tokens)

    for token_type, count in sorted(statistics.items()):
        print(f"{token_type:<15}: {count}")

    print(f"{'TOTAL':<15}: {len(tokens)}")


source_code = """
int x = 010; // initialize x
float y@ = 2.5;
1farouk = 0;
"""

tokens, errors = lexical_analyzer(source_code)

display_tokens(tokens)
display_errors(errors)
display_statistics(tokens)