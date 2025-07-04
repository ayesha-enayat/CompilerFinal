# import re
# import sys

# # ---- Lexer/Tokenizer ----

# KEYWORDS = {
#     "num": "DT", "float": "DT", "double": "DT", "char": "DT", "bool": "DT",
#     "true": "bool_const", "false": "bool_const",
#     "public": "public", "protected": "protected", "private": "private",
#     "new": "new", "flex": "array", "this": "this",
#     "abstract": "abstract", "final": "final",
#     "slide": "slide", "if": "if", "else": "else", "switch": "switch",
#     "default": "default", "break": "break", "case": "case", "continue": "continue",
#     "static": "static", "give": "return", "void": "void",
#     "main": "main", "struct": "struct", "class": "class",
#     "func": "func", "operator": "operator", "enum": "enum", "const": "const", "constexpr": "constexpr"
# }

# OPERATORS = {
#     "+": "+", "-": "-", "*": "*", "/": "/", "%": "%",
#     "&&": "&&", "<": "<", ">": ">", "<=": "<=", ">=": ">=",
#     "!=": "!=", "==": "==", "=": "=", "++": "++", "--": "--",
#     "!": "!", "+=": "+=", "-=": "-=", "*=": "*=", "/=": "/=", "%=": "%="
# }

# PUNCTUATORS = {",", ";", ":", "(", ")", "{", "}", ".", "[", "]"}

# IDENTIFIER = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")
# INT_CONST = re.compile(r"^[+-]?[0-9]+$")
# FLOAT_CONST = re.compile(r"^[+-]?[0-9]*\.[0-9]+$")
# STRING_CONST = re.compile(r'^"([^"\\]|\\.)*"$')
# CHAR_CONST = re.compile(r"^'(\\.|[^\\'])'$")

# def tokenize(code):
#     tokens = []
#     pattern = re.compile(
#         r'\w+|==|!=|<=|>=|&&|\+\+|--|\+=|-=|\*=|/=|%=|[{}()\[\],;:.=+\-*/%!]'
#     )
#     words = pattern.findall(code)
#     for word in words:
#         if word in KEYWORDS:
#             tokens.append((KEYWORDS[word], word))
#         elif word in OPERATORS:
#             tokens.append((OPERATORS[word], word))
#         elif word in PUNCTUATORS:
#             tokens.append((word, word))
#         elif re.match(INT_CONST, word):
#             tokens.append(("int_const", word))
#         elif re.match(FLOAT_CONST, word):
#             tokens.append(("float_const", word))
#         elif re.match(STRING_CONST, word):
#             tokens.append(("string_const", word))
#         elif re.match(CHAR_CONST, word):
#             tokens.append(("char_const", word))
#         elif re.match(IDENTIFIER, word):
#             tokens.append(("ID", word))
#         else:
#             tokens.append(("UNKNOWN", word))
#     tokens.append(('$', '$'))
#     return tokens

# # ---- Grammar/Productions ----

# productions = {
#   "program": [
#     {
#       "rule": ["definition", "DT", "main", "(", ")", "{", "MST", "}", "definition"],
#       "first": ["header", "name_space", "DT", "struct", "class", "func", "operator", "enum", "const"]
#     }
#   ],

#   "definition": [
#     { "rule": [], "first": ["ε"] },
#     { "rule": ["header", "definition"], "first": ["header"] },
#     { "rule": ["name_space", "definition"], "first": ["name_space"] },
#     { "rule": ["dec_stmt", "definition"], "first": ["DT"] },
#     { "rule": ["struct_def", "definition"], "first": ["struct"] },
#     { "rule": ["class_declaration", "definition"], "first": ["class"] },
#     { "rule": ["func_st", "definition"], "first": ["func"] },
#     { "rule": ["operator_overload", "definition"], "first": ["operator"] },
#     { "rule": ["enum_def", "definition"], "first": ["enum"] },
#     { "rule": ["const_def", "definition"], "first": ["const", "constexpr"] }
#   ],

#   "struct_def": [
#     { "rule": ["struct", "ID", "{", "struct_body", "}", ";"], "first": ["struct"] }
#   ],

#   "struct_body": [
#     { "rule": [], "first": ["}"] },
#     { "rule": ["struct_member_list"], "first": ["DT", "method", "public", "private", "protected"] }
#   ],

#   "struct_member_list": [
#     { "rule": ["struct_member", "struct_member_list"], "first": ["DT", "method", "public", "private", "protected"] },
#     { "rule": [], "first": ["}"] }
#   ],

#   "struct_member": [
#     { "rule": ["DT", "struct_member_DT"], "first": ["DT"] },
#     { "rule": ["void", "struct_member_void"], "first": ["void"] },
#     { "rule": ["AM", ":", "ε"], "first": ["public", "private", "protected"] }
#   ],

#   "struct_member_DT": [
#     { "rule": ["ID", ";"], "first": ["ID"] },
#     { "rule": ["ID", "(", "para", ")", "{", "MST", "}"], "first": ["ID"] }
#   ],

#   "struct_member_void": [
#     { "rule": ["ID", "(", "para", ")", "{", "MST", "}"], "first": ["ID"] }
#   ],

#   "method_def": [
#     { "rule": ["func_def"], "first": ["func"] }
#   ],

#   "enum_def": [
#     { "rule": ["enum", "ID"], "first": ["enum"] }
#   ],

#   "operator_overload": [
#     { "rule": ["RT", "operator", "OP", "(", "para", ")", "{", "MST", "}"], "first": ["DT", "ID"] }
#   ],

#   "const_def": [
#     { "rule": ["const_qualifier", "DT", "ID", "=", "exp", ";"], "first": ["const", "constexpr"] }
#   ],

#   "const_qualifier": [
#     { "rule": ["const"], "first": ["const"] },
#     { "rule": ["constexpr"], "first": ["constexpr"] }
#   ],

#   "AM": [
#     { "rule": ["public"], "first": ["public"] },
#     { "rule": ["private"], "first": ["private"] },
#     { "rule": ["protected"], "first": ["protected"] }
#   ],

#   "body": [
#     { "rule": [";"], "first": [";"] },
#     { "rule": ["{", "MST", "}"], "first": ["{"] },
#     { "rule": ["SST"], "first": ["slide", "DT", "switch", "if", "const", "array", "class", "return", "ID"] }
#   ],

#   "MST": [
#     { "rule": [], "first": ["}", "ε"] },
#     { "rule": ["SST", "MST"], "first": ["slide", "DT", "switch", "if", "const", "array", "class", "return", "ID"] }
#   ],

#   "SST": [
#     { "rule": ["slide_st"], "first": ["slide"] },
#     { "rule": ["switch_st"], "first": ["switch"] },
#     { "rule": ["if_else"], "first": ["if"] },
#     { "rule": ["return_st"], "first": ["return"] },
#     { "rule": ["Const"], "first": ["const", "int_const", "float_const", "string_const", "char_const", "bool_const"] },
#     { "rule": ["array_declaration"], "first": ["array"] },
#     { "rule": ["class_declaration"], "first": ["class"] },
#     { "rule": ["ID", "SST_ID_rest"], "first": ["ID"] }
#   ],

#   "SST_ID_rest": [
#     { "rule": ["=", "exp", ";"], "first": ["="] },
#     { "rule": ["(", "args", ")", ";"], "first": ["("] },
#     { "rule": ["[", "array_suffix", "]"], "first": ["["] }
#   ],

#   "para": [
#     { "rule": [], "first": [")", "ε"] },
#     { "rule": ["para1", "para_lst"], "first": ["DT"] }
#   ],

#   "para1": [
#     { "rule": ["DT", "ID"], "first": ["DT"] }
#   ],

#   "para_lst": [
#     { "rule": [",", "para1", "para_lst"], "first": [","] },
#     { "rule": [], "first": [")", "ε"] }
#   ],

#   "exp": [
#     { "rule": ["OE"], "first": ["int_const", "ID", "("] }
#   ],

#   "OE": [
#     { "rule": ["AE", "OE_"], "first": ["int_const", "ID", "("] }
#   ],

#   "OE_": [
#     { "rule": ["||", "AE", "OE_"], "first": ["||"] },
#     { "rule": [], "first": [";", "]", ",", ")", "ε"] }
#   ],

#   "AE": [
#     { "rule": ["RE2", "AE_"], "first": ["int_const", "ID", "("] }
#   ],

#   "AE_": [
#     { "rule": ["&&", "RE2", "AE_"], "first": ["&&"] },
#     { "rule": [], "first": [";", "]", ",", ")", "ε"] }
#   ],

#   "RE2": [
#     { "rule": ["RE1", "RE2_"], "first": ["int_const", "ID", "("] }
#   ],

#   "RE2_": [
#     { "rule": ["Ro2", "RE1", "RE2_"], "first": ["Ro2"] },
#     { "rule": [], "first": ["&&", "||", ";", "]", ",", ")", "ε"] }
#   ],

#   "RE1": [
#     { "rule": ["E", "RE1_"], "first": ["int_const", "ID", "("] }
#   ],

#   "RE1_": [
#     { "rule": ["Ro1", "E", "RE1_"], "first": ["Ro1"] },
#     { "rule": [], "first": ["Ro2", "&&", "||", ";", "]", ",", ")", "ε"] }
#   ],

#   "E": [
#     { "rule": ["T", "E_"], "first": ["int_const", "ID", "("] }
#   ],

#   "E_": [
#     { "rule": ["+", "T", "E_"], "first": ["+"] },
#     { "rule": ["-", "T", "E_"], "first": ["-"] },
#     { "rule": [], "first": ["Ro1", "Ro2", "&&", "||", ";", "]", ",", ")", "ε"] }
#   ],

#   "T": [
#     { "rule": ["F", "T_"], "first": ["int_const", "ID", "("] }
#   ],

#   "T_": [
#     { "rule": ["", "F", "T_"], "first": ["", "/", "%"] },
#     { "rule": [], "first": ["+", "-", "Ro1", "Ro2", "&&", "||", ";", "]", ",", ")", "ε"] }
#   ],

#   "F": [
#     { "rule": ["func_call_expr"], "first": ["ID", "*", "::", "->"] },
#     { "rule": ["Const"], "first": ["int_const", "float_const", "string_const", "char_const", "bool_const"] },
#     { "rule": ["(", "exp", ")"], "first": ["("] },
#     { "rule": ["!", "F"], "first": ["!"] },
#     { "rule": ["this"], "first": ["this"] }
#   ]
# }


# def stub_accept_any(parser):
#     # Accept current token and move on to next
#     parser.pos += 1
#     return True

# MISSING_NONTERMINALS = [
#     "header", "name_space", "dec_stmt", "class_declaration", "func_st", "RT", "OP",
#     "slide_st", "switch_st", "if_else", "return_st", "Const",
#     "array_declaration", "func_call_expr", "args", "array_suffix"
# ]
# for missing in MISSING_NONTERMINALS:
#     productions[missing] = [
#         {"rule": [], "first": ["ε"]}  # Accept epsilon, for demonstration
#     ]

# # ---- Parser ----

# class Parser:
#     def __init__(self, tokens):
#         self.tokens = tokens
#         self.pos = 0
#         self.errors = []

#     def current(self):
#         return self.tokens[self.pos][0] if self.pos < len(self.tokens) else '$'

#     def match(self, expected):
#         if self.current() == expected:
#             self.pos += 1
#             return True
#         else:
#             return False

#     def parse(self, symbol="program"):
#         if symbol not in productions:
#             # Terminal
#             return self.match(symbol)
#         for prod in productions[symbol]:
#             saved_pos = self.pos
#             matched = True
#             if prod["rule"] == []:
#                 # epsilon
#                 return True
#             for sym in prod["rule"]:
#                 if not self.parse(sym):
#                     matched = False
#                     break
#             if matched:
#                 return True
#             self.pos = saved_pos
#         # Error
#         if symbol != "program":
#             got = self.tokens[self.pos][1] if self.pos < len(self.tokens) else "EOF"
#             self.errors.append(f"Syntax error at '{got}' (expected {symbol})")
#         return False

#     def syntax_check(self):
#         success = self.parse("program")
#         if not success or self.current() != '$':
#             if not self.errors:
#                 self.errors.append("Input not completely parsed or unexpected end")
#             return False, self.errors
#         return True, []

# # ---- Main ----

# def main():
#     print("Enter your code (end with an empty line):")
#     lines = []
#     while True:
#         line = sys.stdin.readline()
#         if not line or line.strip() == "":
#             break
#         lines.append(line)
#     code = "".join(lines)
#     tokens = tokenize(code)
#     parser = Parser(tokens)
#     ok, errors = parser.syntax_check()
#     if ok:
#         print("Input completely parsed")
#     else:
#         print("Errors found:")
#         for err in errors:
#             print(err)

# if __name__ == "__main__":
#     main()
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

# productions = {
#   "program": [
#     {
#       "rule": ["definition", "DT", "main", "(", ")", "{", "MST", "}", "definition"],
#       "first": ["header", "name_space", "DT", "struct", "class", "func", "operator", "enum", "const"]
#     }
#   ],

#   "definition": [
#     { "rule": [], "first": ["ε"] },
#     { "rule": ["header", "definition"], "first": ["header"] },
#     { "rule": ["name_space", "definition"], "first": ["name_space"] },
#     { "rule": ["dec_stmt", "definition"], "first": ["DT"] },
#     { "rule": ["struct_def", "definition"], "first": ["struct"] },
#     { "rule": ["class_declaration", "definition"], "first": ["class"] },
#     { "rule": ["func_st", "definition"], "first": ["func"] },
#     { "rule": ["operator_overload", "definition"], "first": ["operator"] },
#     { "rule": ["enum_def", "definition"], "first": ["enum"] },
#     { "rule": ["const_def", "definition"], "first": ["const", "constexpr"] }
#   ],

#   "struct_def": [
#     { "rule": ["struct", "ID", "{", "struct_body", "}", ";"], "first": ["struct"] }
#   ],

#   "struct_body": [
#     { "rule": [], "first": ["}"] },
#     { "rule": ["struct_member_list"], "first": ["DT", "method", "public", "private", "protected"] }
#   ],

#   "struct_member_list": [
#     { "rule": ["struct_member", "struct_member_list"], "first": ["DT", "method", "public", "private", "protected"] },
#     { "rule": [], "first": ["}"] }
#   ],

#   "struct_member": [
#     { "rule": ["DT", "struct_member_DT"], "first": ["DT"] },
#     { "rule": ["void", "struct_member_void"], "first": ["void"] },
#     { "rule": ["AM", ":", "ε"], "first": ["public", "private", "protected"] }
#   ],

#   "struct_member_DT": [
#     { "rule": ["ID", ";"], "first": ["ID"] },
#     { "rule": ["ID", "(", "para", ")", "{", "MST", "}"], "first": ["ID"] }
#   ],

#   "struct_member_void": [
#     { "rule": ["ID", "(", "para", ")", "{", "MST", "}"], "first": ["ID"] }
#   ],

#   "method_def": [
#     { "rule": ["func_def"], "first": ["func"] }
#   ],

#   "enum_def": [
#     { "rule": ["enum", "ID"], "first": ["enum"] }
#   ],

#   "operator_overload": [
#     { "rule": ["RT", "operator", "OP", "(", "para", ")", "{", "MST", "}"], "first": ["DT", "ID"] }
#   ],

#   "const_def": [
#     { "rule": ["const_qualifier", "DT", "ID", "=", "exp", ";"], "first": ["const", "constexpr"] }
#   ],

#   "const_qualifier": [
#     { "rule": ["const"], "first": ["const"] },
#     { "rule": ["constexpr"], "first": ["constexpr"] }
#   ],

#   "AM": [
#     { "rule": ["public"], "first": ["public"] },
#     { "rule": ["private"], "first": ["private"] },
#     { "rule": ["protected"], "first": ["protected"] }
#   ],

#   "body": [
#     { "rule": [";"], "first": [";"] },
#     { "rule": ["{", "MST", "}"], "first": ["{"] },
#     { "rule": ["SST"], "first": ["slide", "DT", "switch", "if", "const", "array", "class", "return", "ID"] }
#   ],

#   "MST": [
#     { "rule": [], "first": ["}", "ε"] },
#     { "rule": ["SST", "MST"], "first": ["slide", "DT", "switch", "if", "const", "array", "class", "return", "ID"] }
#   ],

#   "SST": [
#     { "rule": ["slide_st"], "first": ["slide"] },
#     { "rule": ["switch_st"], "first": ["switch"] },
#     { "rule": ["if_else"], "first": ["if"] },
#     { "rule": ["return_st"], "first": ["return"] },
#     { "rule": ["Const"], "first": ["const", "int_const", "float_const", "string_const", "char_const", "bool_const"] },
#     { "rule": ["array_declaration"], "first": ["array"] },
#     { "rule": ["class_declaration"], "first": ["class"] },
#     { "rule": ["ID", "SST_ID_rest"], "first": ["ID"] }
#   ],

#   "SST_ID_rest": [
#     { "rule": ["=", "exp", ";"], "first": ["="] },
#     { "rule": ["(", "args", ")", ";"], "first": ["("] },
#     { "rule": ["[", "array_suffix", "]"], "first": ["["] }
#   ],

#   "para": [
#     { "rule": [], "first": [")", "ε"] },
#     { "rule": ["para1", "para_lst"], "first": ["DT"] }
#   ],

#   "para1": [
#     { "rule": ["DT", "ID"], "first": ["DT"] }
#   ],

#   "para_lst": [
#     { "rule": [",", "para1", "para_lst"], "first": [","] },
#     { "rule": [], "first": [")", "ε"] }
#   ],

#   "exp": [
#     { "rule": ["OE"], "first": ["int_const", "ID", "("] }
#   ],

#   "OE": [
#     { "rule": ["AE", "OE_"], "first": ["int_const", "ID", "("] }
#   ],

#   "OE_": [
#     { "rule": ["||", "AE", "OE_"], "first": ["||"] },
#     { "rule": [], "first": [";", "]", ",", ")", "ε"] }
#   ],

#   "AE": [
#     { "rule": ["RE2", "AE_"], "first": ["int_const", "ID", "("] }
#   ],

#   "AE_": [
#     { "rule": ["&&", "RE2", "AE_"], "first": ["&&"] },
#     { "rule": [], "first": [";", "]", ",", ")", "ε"] }
#   ],

#   "RE2": [
#     { "rule": ["RE1", "RE2_"], "first": ["int_const", "ID", "("] }
#   ],

#   "RE2_": [
#     { "rule": ["Ro2", "RE1", "RE2_"], "first": ["Ro2"] },
#     { "rule": [], "first": ["&&", "||", ";", "]", ",", ")", "ε"] }
#   ],

#   "RE1": [
#     { "rule": ["E", "RE1_"], "first": ["int_const", "ID", "("] }
#   ],

#   "RE1_": [
#     { "rule": ["Ro1", "E", "RE1_"], "first": ["Ro1"] },
#     { "rule": [], "first": ["Ro2", "&&", "||", ";", "]", ",", ")", "ε"] }
#   ],

#   "E": [
#     { "rule": ["T", "E_"], "first": ["int_const", "ID", "("] }
#   ],

#   "E_": [
#     { "rule": ["+", "T", "E_"], "first": ["+"] },
#     { "rule": ["-", "T", "E_"], "first": ["-"] },
#     { "rule": [], "first": ["Ro1", "Ro2", "&&", "||", ";", "]", ",", ")", "ε"] }
#   ],

#   "T": [
#     { "rule": ["F", "T_"], "first": ["int_const", "ID", "("] }
#   ],

#   "T_": [
#     { "rule": ["", "F", "T_"], "first": ["", "/", "%"] },
#     { "rule": [], "first": ["+", "-", "Ro1", "Ro2", "&&", "||", ";", "]", ",", ")", "ε"] }
#   ],

#   "F": [
#     { "rule": ["func_call_expr"], "first": ["ID", "*", "::", "->"] },
#     { "rule": ["Const"], "first": ["int_const", "float_const", "string_const", "char_const", "bool_const"] },
#     { "rule": ["(", "exp", ")"], "first": ["("] },
#     { "rule": ["!", "F"], "first": ["!"] },
#     { "rule": ["this"], "first": ["this"] }
#   ],

#   # ---- ADDED BELOW: MISSING NON-TERMINALS FOR CONTROL FLOW ----

#   "slide_st": [
#     { "rule": ["slide", "(", "ID", "=", "exp", ";", "exp", ";", "ID", "++", ")", "{", "MST", "}"], "first": ["slide"] },
#     { "rule": ["slide", "(", "ID", "=", "exp", ";", "exp", ";", "ID", "--", ")", "{", "MST", "}"], "first": ["slide"] }
#   ],

#   "if_else": [
#     { "rule": ["if", "(", "exp", ")", "{", "MST", "}"], "first": ["if"] },
#     { "rule": ["if", "(", "exp", ")", "{", "MST", "}", "else", "{", "MST", "}"], "first": ["if"] }
#   ],

#   "return_st": [
#     { "rule": ["return", "exp", ";"], "first": ["return"] },
#     { "rule": ["give", "exp", ";"], "first": ["give"] }
#   ],

#   # ---- Placeholders for grammar completeness ----
#   "header": [{ "rule": [], "first": ["ε"] }],
#   "name_space": [{ "rule": [], "first": ["ε"] }],
#   "dec_stmt": [{ "rule": ["DT", "ID", ";"], "first": ["DT"] }],
#   "class_declaration": [{ "rule": [], "first": ["ε"] }],
#   "func_st": [{ "rule": [], "first": ["ε"] }],
#   "RT": [{ "rule": [], "first": ["ε"] }],
#   "OP": [{ "rule": [], "first": ["ε"] }],
#   "switch_st": [{ "rule": [], "first": ["ε"] }],
#   "Const": [{ "rule": [], "first": ["ε"] }],
#   "array_declaration": [{ "rule": [], "first": ["ε"] }],
#   "func_call_expr": [{ "rule": [], "first": ["ε"] }],
#   "args": [{ "rule": [], "first": ["ε"] }],
#   "array_suffix": [{ "rule": [], "first": ["ε"] }]
# }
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
    { "rule": ["ID", "SST_ID_rest"], "first": ["ID"] },
    { "rule": ["DT", "ID", ";"], "first": ["DT"] }  # <-- THIS LINE ADDED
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
  ],

  "E": [
    { "rule": ["T", "E_"], "first": ["int_const", "ID", "("] }
  ],

  "E_": [
    { "rule": ["+", "T", "E_"], "first": ["+"] },
    { "rule": ["-", "T", "E_"], "first": ["-"] },
    { "rule": [], "first": ["Ro1", "Ro2", "&&", "||", ";", "]", ",", ")", "ε"] }
  ],

  "T": [
    { "rule": ["F", "T_"], "first": ["int_const", "ID", "("] }
  ],

  "T_": [
    { "rule": ["", "F", "T_"], "first": ["", "/", "%"] },
    { "rule": [], "first": ["+", "-", "Ro1", "Ro2", "&&", "||", ";", "]", ",", ")", "ε"] }
  ],

  "F": [
    { "rule": ["func_call_expr"], "first": ["ID", "*", "::", "->"] },
    { "rule": ["Const"], "first": ["int_const", "float_const", "string_const", "char_const", "bool_const"] },
    { "rule": ["(", "exp", ")"], "first": ["("] },
    { "rule": ["!", "F"], "first": ["!"] },
    { "rule": ["this"], "first": ["this"] }
  ],

  "slide_st": [
    { "rule": ["slide", "(", "ID", "=", "exp", ";", "exp", ";", "ID", "++", ")", "{", "MST", "}"], "first": ["slide"] },
    { "rule": ["slide", "(", "ID", "=", "exp", ";", "exp", ";", "ID", "--", ")", "{", "MST", "}"], "first": ["slide"] }
  ],

  "if_else": [
    { "rule": ["if", "(", "exp", ")", "{", "MST", "}"], "first": ["if"] },
    { "rule": ["if", "(", "exp", ")", "{", "MST", "}", "else", "{", "MST", "}"], "first": ["if"] }
  ],

  "return_st": [
    { "rule": ["return", "exp", ";"], "first": ["return"] },
    { "rule": ["give", "exp", ";"], "first": ["give"] }
  ],

  "header": [{ "rule": [], "first": ["ε"] }],
  "name_space": [{ "rule": [], "first": ["ε"] }],
  "dec_stmt": [{ "rule": ["DT", "ID", ";"], "first": ["DT"] }],
  "class_declaration": [{ "rule": [], "first": ["ε"] }],
  "func_st": [{ "rule": [], "first": ["ε"] }],
  "RT": [{ "rule": [], "first": ["ε"] }],
  "OP": [{ "rule": [], "first": ["ε"] }],
  "switch_st": [{ "rule": [], "first": ["ε"] }],
  "Const": [{ "rule": [], "first": ["ε"] }],
  "array_declaration": [{ "rule": [], "first": ["ε"] }],
  "func_call_expr": [{ "rule": [], "first": ["ε"] }],
  "args": [{ "rule": [], "first": ["ε"] }],
  "array_suffix": [{ "rule": [], "first": ["ε"] }]
}

# ---- Parser ----

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.errors = []

    def current(self):
        return self.tokens[self.pos][0] if self.pos < len(self.tokens) else '$'

    def match(self, expected):
        if self.current() == expected:
            self.pos += 1
            return True
        else:
            return False

    def parse(self, symbol="program"):
        if symbol not in productions:
            # Terminal
            return self.match(symbol)
        for prod in productions[symbol]:
            saved_pos = self.pos
            matched = True
            if prod["rule"] == []:
                # epsilon
                return True
            for sym in prod["rule"]:
                if not self.parse(sym):
                    matched = False
                    break
            if matched:
                return True
            self.pos = saved_pos
        # Error
        if symbol != "program":
            got = self.tokens[self.pos][1] if self.pos < len(self.tokens) else "EOF"
            self.errors.append(f"Syntax error at '{got}' (expected {symbol})")
        return False

    def syntax_check(self):
        success = self.parse("program")
        if not success or self.current() != '$':
            if not self.errors:
                self.errors.append("Input not completely parsed or unexpected end")
            return False, self.errors
        return True, []

# ---- Main ----

def main():
    print("Enter your code (end with an empty line):")
    lines = []
    while True:
        line = sys.stdin.readline()
        if not line or line.strip() == "":
            break
        lines.append(line)
    code = "".join(lines)
    tokens = tokenize(code)
    parser = Parser(tokens)
    ok, errors = parser.syntax_check()
    if ok:
        print("Input completely parsed")
    else:
        print("Errors found:")
        for err in errors:
            print(err)

if __name__ == "__main__":
    main()