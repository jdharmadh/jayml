import lexer

tokens = lexer.tokens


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
    """array : LBRACKET elements RBRACKET
    | LBRACKET RBRACKET"""
    if len(p) == 4:
        p[0] = p[2]
    else:
        p[0] = []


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
