import sys

import ply.lex as lex
import ply.yacc as yacc

tokens = ("STRING", "NUMBER", "COLON", "COMMA", "LBRACKET", "RBRACKET", "NEWLINE")

t_COLON = r":"
t_COMMA = r","
t_LBRACKET = r"\["
t_RBRACKET = r"\]"

t_ignore = " \t"


def t_NEWLINE(t):
    r"\n+"
    t.lexer.lineno += len(t.value)
    return t


def t_COMMENT(_):
    r"(\#|//).*"
    pass


def t_NUMBER(t):
    r"\d+"
    t.value = int(t.value)
    return t


def t_STRING(t):
    r'"([^\\"]|\\.)*"|[^\s:\[\],"]+'
    t.value = t.value.strip('"')
    return t


def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)


def p_statements(p):
    """statements : statement_list
    | statement_list newlines
    | newlines statement_list
    | newlines statement_list newlines"""
    if len(p) == 2:
        p[0] = p[1]  # just statement_list
    elif len(p) == 3:
        if isinstance(p[1], list):  # statement_list newlines
            p[0] = p[1]
        else:  # newlines statement_list
            p[0] = p[2]
    else:  # newlines statement_list newlines
        p[0] = p[2]


def p_statement_list(p):
    """statement_list : statement
    | statement_list newlines statement"""
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = p[1] + [p[3]]


def p_newlines(p):
    """newlines : NEWLINE
    | newlines NEWLINE"""
    pass


def p_statement(p):
    "statement : key_value"

    p[0] = p[1]


def p_key_value(p):
    "key_value : STRING COLON value"
    p[0] = (p[1], p[3])


def p_value(p):
    """value : STRING
    | NUMBER
    | array"""
    p[0] = p[1]


def p_array(p):
    "array : LBRACKET elements RBRACKET"
    p[0] = p[2]


def p_elements(p):
    """elements : value
    | elements COMMA value"""
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = p[1] + [p[3]]


def p_error(p):
    if p:
        print("Syntax error at '%s'" % p.value)
    else:
        print("Syntax error at EOF")


lexer = lex.lex()
parser = yacc.yacc()
if len(sys.argv) != 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)

filename = sys.argv[1]
with open(filename, "r") as file:
    data = file.read()
result = parser.parse(data)
print(result)
