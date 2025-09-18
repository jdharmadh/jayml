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
    r"\d+(\.\d+)?"
    if "." in t.value:
        t.value = float(t.value)
    else:
        t.value = int(t.value)
    return t


def t_STRING(t):
    r'"([^\\"]|\\.)*"|[^\s:\[\],"]+'
    t.value = t.value.strip('"')
    return t


def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)
