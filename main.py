import ply.lex as lex
import ply.yacc as yacc

tokens = ('STRING', 'NUMBER', 'COLON', 'COMMA', 'LBRACKET', 'RBRACKET', 'COMMENT', 'NEWLINE')

t_COLON = r':'
t_COMMA = r','
t_LBRACKET = r'\['
t_RBRACKET = r'\]'

t_ignore = ' \t'
t_ignore_COMMENT = r'(\#|//).*'

def t_NEWLINE(t):
    r'\n+'
    t.lexer.lineno += len(t.value)
    return t

def t_COMMENT(t):
    r'(\#|//).*'
    pass

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)    
    return t

def t_STRING(t):
    r'"([^\\"]|\\.)*"|[^\s:\[\],"]+'
    t.value = t.value.strip('"')
    return t

def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)

lexer = lex.lex()

data = """key1: value1
key2: [1, 2, 3] // This is another "comment"
key3:       "A string value"
# This is a comment
"""

lexer.input(data)

# Tokenize
while True:
    tok = lexer.token()
    if not tok: 
        break      # No more input
    print(tok)