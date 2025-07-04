import re
import sys

# ---- Lexer/Tokenizer ----

KEYWORDS = {
    "num": "DT", "float": "DT", "double": "DT", "char": "DT", "bool": "DT",
    "true": "bool_const", "false": "bool_const",
    "public": "public", "protected": "protected", "private": "private",
    "new": "new", "flex": "array", "this": "this",
    "abstract": "abstract", "final": "final",
    "slide": "slide", "if": "if", "else": "else", "switch": "switch",
    "default": "default", "break": "break", "case": "case", "continue": "continue",
    "static": "static", "give": "return", "void": "void",
    "main": "main", "struct": "struct", "class": "class",
    "func": "func", "operator": "operator", "enum": "enum", "const": "const", "constexpr": "constexpr"
}

OPERATORS = {
    "+": "+", "-": "-", "*": "*", "/": "/", "%": "%",
    "&&": "&&", "<": "<", ">": ">", "<=": "<=", ">=": ">=",
    "!=": "!=", "==": "==", "=": "=", "++": "++", "--": "--",
    "!": "!", "+=": "+=", "-=": "-=", "*=": "*=", "/=": "/=", "%=": "%="
}

PUNCTUATORS = {",", ";", ":", "(", ")", "{", "}", ".", "[", "]"}

IDENTIFIER = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")
INT_CONST = re.compile(r"^[+-]?[0-9]+$")
FLOAT_CONST = re.compile(r"^[+-]?[0-9]*\.[0-9]+$")
STRING_CONST = re.compile(r'^"([^"\\]|\\.)*"$')
CHAR_CONST = re.compile(r"^'(\\.|[^\\'])'$")

def tokenize(code):
    tokens = []
    pattern = re.compile(
        r'\w+|==|!=|<=|>=|&&|\+\+|--|\+=|-=|\*=|/=|%=|[{}()\[\],;:.=+\-*/%!]'
    )
    words = pattern.findall(code)
    for word in words:
        if word in KEYWORDS:
            tokens.append((KEYWORDS[word], word))
        elif word in OPERATORS:
            tokens.append((OPERATORS[word], word))
        elif word in PUNCTUATORS:
            tokens.append((word, word))
        elif re.match(INT_CONST, word):
            tokens.append(("int_const", word))
        elif re.match(FLOAT_CONST, word):
            tokens.append(("float_const", word))
        elif re.match(STRING_CONST, word):
            tokens.append(("string_const", word))
        elif re.match(CHAR_CONST, word):
            tokens.append(("char_const", word))
        elif re.match(IDENTIFIER, word):
            tokens.append(("ID", word))
        else:
            tokens.append(("UNKNOWN", word))
    tokens.append(('$', '$'))
    return tokens

# ---- Grammar/Productions ----

productions = {
  "program": [
    {
      "rule": ["definition", "DT", "main", "(", ")", "{", "MST", "}", "definition"],
      "first": ["header", "name_space", "DT", "struct", "class", "func", "operator", "enum", "const"]
    }
  ],

  "definition": [
    { "rule": [], "first": ["ε"] },
    { "rule": ["header", "definition"], "first": ["header"] },
    { "rule": ["name_space", "definition"], "first": ["name_space"] },
    { "rule": ["dec_stmt", "definition"], "first": ["DT"] },
    { "rule": ["struct_def", "definition"], "first": ["struct"] },
    { "rule": ["class_declaration", "definition"], "first": ["class"] },
    { "rule": ["func_st", "definition"], "first": ["func"] },
    { "rule": ["operator_overload", "definition"], "first": ["operator"] },
    { "rule": ["enum_def", "definition"], "first": ["enum"] },
    { "rule": ["const_def", "definition"], "first": ["const", "constexpr"] }
  ],

  "struct_def": [
    { "rule": ["struct", "ID", "{", "struct_body", "}", ";"], "first": ["struct"] }
  ],

  "struct_body": [
    { "rule": [], "first": ["}"] },
    { "rule": ["struct_member_list"], "first": ["DT", "method", "public", "private", "protected"] }
  ],

  "struct_member_list": [
    { "rule": ["struct_member", "struct_member_list"], "first": ["DT", "method", "public", "private", "protected"] },
    { "rule": [], "first": ["}"] }
  ],

  "struct_member": [
    { "rule": ["DT", "struct_member_DT"], "first": ["DT"] },
    { "rule": ["void", "struct_member_void"], "first": ["void"] },
    { "rule": ["AM", ":", "ε"], "first": ["public", "private", "protected"] }
  ],

  "struct_member_DT": [
    { "rule": ["ID", ";"], "first": ["ID"] },
    { "rule": ["ID", "(", "para", ")", "{", "MST", "}"], "first": ["ID"] }
  ],

  "struct_member_void": [
    { "rule": ["ID", "(", "para", ")", "{", "MST", "}"], "first": ["ID"] }
  ],

  "method_def": [
    { "rule": ["func_def"], "first": ["func"] }
  ],

  "enum_def": [
    { "rule": ["enum", "ID"], "first": ["enum"] }
  ],

  "operator_overload": [
    { "rule": ["RT", "operator", "OP", "(", "para", ")", "{", "MST", "}"], "first": ["DT", "ID"] }
  ],

  "const_def": [
    { "rule": ["const_qualifier", "DT", "ID", "=", "exp", ";"], "first": ["const", "constexpr"] }
  ],

  "const_qualifier": [
    { "rule": ["const"], "first": ["const"] },
    { "rule": ["constexpr"], "first": ["constexpr"] }
  ],

  "AM": [
    { "rule": ["public"], "first": ["public"] },
    { "rule": ["private"], "first": ["private"] },
    { "rule": ["protected"], "first": ["protected"] }
  ],

  "body": [
    { "rule": [";"], "first": [";"] },
    { "rule": ["{", "MST", "}"], "first": ["{"] },
    { "rule": ["SST"], "first": ["slide", "DT", "switch", "if", "const", "array", "class", "return", "ID"] }
  ],

  "MST": [
    { "rule": [], "first": ["}", "ε"] },
    { "rule": ["SST", "MST"], "first": ["slide", "DT", "switch", "if", "const", "array", "class", "return", "ID"] }
  ],

  "SST": [
    { "rule": ["slide_st"], "first": ["slide"] },
    { "rule": ["switch_st"], "first": ["switch"] },
    { "rule": ["if_else"], "first": ["if"] },
    { "rule": ["return_st"], "first": ["return"] },
    { "rule": ["Const"], "first": ["const", "int_const", "float_const", "string_const", "char_const", "bool_const"] },
    { "rule": ["array_declaration"], "first": ["array"] },
    { "rule": ["class_declaration"], "first": ["class"] },
    { "rule": ["ID", "SST_ID_rest"], "first": ["ID"] }
  ],

  "SST_ID_rest": [
    { "rule": ["=", "exp", ";"], "first": ["="] },
    { "rule": ["(", "args", ")", ";"], "first": ["("] },
    { "rule": ["[", "array_suffix", "]"], "first": ["["] }
  ],

  "para": [
    { "rule": [], "first": [")", "ε"] },
    { "rule": ["para1", "para_lst"], "first": ["DT"] }
  ],

  "para1": [
    { "rule": ["DT", "ID"], "first": ["DT"] }
  ],

  "para_lst": [
    { "rule": [",", "para1", "para_lst"], "first": [","] },
    { "rule": [], "first": [")", "ε"] }
  ],

  "exp": [
    { "rule": ["OE"], "first": ["int_const", "ID", "("] }
  ],

  "OE": [
    { "rule": ["AE", "OE_"], "first": ["int_const", "ID", "("] }
  ],

  "OE_": [
    { "rule": ["||", "AE", "OE_"], "first": ["||"] },
    { "rule": [], "first": [";", "]", ",", ")", "ε"] }
  ],

  "AE": [
    { "rule": ["RE2", "AE_"], "first": ["int_const", "ID", "("] }
  ],

  "AE_": [
    { "rule": ["&&", "RE2", "AE_"], "first": ["&&"] },
    { "rule": [], "first": [";", "]", ",", ")", "ε"] }
  ],

  "RE2": [
    { "rule": ["RE1", "RE2_"], "first": ["int_const", "ID", "("] }
  ],

  "RE2_": [
    { "rule": ["Ro2", "RE1", "RE2_"], "first": ["Ro2"] },
    { "rule": [], "first": ["&&", "||", ";", "]", ",", ")", "ε"] }
  ],

  "RE1": [
    { "rule": ["E", "RE1_"], "first": ["int_const", "ID", "("] }
  ],

  "RE1_": [
    { "rule": ["Ro1", "E", "RE1_"], "first": ["Ro1"] },
    { "rule": [], "first": ["Ro2", "&&", "||", ";", "]", ",", ")", "ε"] }
  ]
}