import sys

import ply.lex as lex
import ply.yacc as yacc
import lexer
import parser

lexer = lex.lex(module=lexer)
parser = yacc.yacc(module=parser)


def from_file(filename):
    with open(filename, "r") as file:
        data = file.read()
    result = parser.parse(data)
    return dict(result)


def from_string(data):
    result = parser.parse(data)
    return dict(result)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    result = from_file(filename)
    print(result)
