grammar MyGrammar;

productions = {
    "program": [
        {
            "rule": ["definition", "DT", "main", "(", ")", "{", "MST", "}", "definition"],
            "first": ["header", "name_space", "DT", "struct", "class", "func", "operator", "enum", "const"],
        }
    ],
    "definition": [
    { "rule": [], "first": ["DT"] },
    { "rule": ["header", "definition"], "first": ["header"] },
    { "rule": ["name_space", "definition"], "first": ["name_space"] },
    { "rule": ["dec_stmt", "definition"], "first": ["DT"] },
    { "rule": ["struct_def", "definition"], "first": ["struct"] },
    { "rule": ["class_declaration", "definition"], "first": ["class"] },
    { "rule": ["func_st", "definition"], "first": ["func"] },
    { "rule": ["operator_overload", "definition"], "first": ["DT", "ID"] },
    { "rule": ["enum_def", "definition"], "first": ["enum"] },
    { "rule": ["const_def", "definition"], "first": ["const", "constexpr"] }
    ],
    "struct_def": [
        {"rule": ["struct", "ID", "{", "struct_body", "}", ";"], "first": ["struct"]},
    ],
    "struct_body": [
        {"rule": [], "first": ["}"]},
        {"rule": ["struct_member", "struct_body"], "first": ["DT", "method", "public", "private", "protected"]},
    ],
    "struct_member": [
        {"rule": ["dec_stmt", ";"], "first": ["DT"]},
        {"rule": ["method_def"], "first": ["method"]},
        {"rule": ["AM", ":"], "first": ["public", "private","protected"]},
    ],
    "method_def": [ 
        {"rule": ["func_def"], "first": ["func"]},
    ],
    "enum_def": [
        {"rule": ["enum", "ID"], "first": ["enum"]},
    ],
    "operator_overload": [
        {"rule": ["RT", "operator", "OP", "(", "para", ")", "{", "MST", "}"], "first": ["DT", "ID"]},
    ],
    "const_def": [
        {"rule": ["const_qualifier", "DT", "ID", "=", "exp", ";"], "first": ["const", "constexp"]},
    ],
    "const_qualifier": [
        {"rule": ["const"], "first": ["const"]},
        {"rule": ["constexp"], "first": ["constexp"]},
    ],
    "AM": [
    	{"rule": ["public"], "first": ["public"]},
    	{"rule": ["private"], "first": ["private"]},
    	{"rule": ["protected"], "first": ["protected"]},
    ],
    "body": [
        {"rule": [";"], "first": [";"]},
        {"rule": ["SST"], "first": ["slide", "DT", "switch", "if", "const", "array", "class", "return", "ID"]},
        {"rule": ["{", "MST", "}"], "first": ["{"]},
    ],
    "MST": [
        {"rule": [], "first": ["}"]},
        {"rule": ["SST", "MST"], "first": ["slide", "DT", "switch", "if", "const", "array", "class", "return", "ID"]},
    ],
    "SST": [
        {"rule": ["slide_st"], "first": ["slide"]},
        {"rule": ["dec_stmt"], "first": ["DT"]},
        {"rule": ["switch_st"], "first": ["switch"]},
        {"rule": ["if_else"], "first": ["if"]},
        {"rule": ["const"], "first": ["const"]},
        {"rule": ["array_declaration"], "first": ["array"]},
        {"rule": ["class_declaration"], "first": ["class"]},
        {"rule": ["return_st"], "first": ["return"]},
        {"rule": ["ID", "rest"], "first": ["ID"]},
    ],
    "rest": [
        {"rule": ["=", "Assign_st"], "first": ["="]},
        {"rule": ["exp", ";"], "first": ["int_const", "ID", "("]},
    ],
    "Assign_st": [
        {"rule": ["ID", "RO", "Assign_op", "exp", ";"], "first": ["ID"]},
    ],
    "Assign_op": [
        {"rule": ["C", "Assign"], "first": ["C","Assign"]},
        {"rule": ["="], "first": ["="]},
    ],
    "para": [
        {"rule": [], "first": [")"]},
        {"rule": ["para1", "para_lst"], "first": ["DT"]},
    ],
    "para1": [
        {"rule": ["DT", "ID"], "first": ["DT"]},
    ],
    "para_lst": [
        {"rule": [",", "para1", "para_lst"], "first": [","]},
        {"rule": [], "first": [")"]},
    ],
    "exp": [
        {"rule": ["OE"], "first": ["int_const", "ID", "("]},
    ],
    "OE": [
        {"rule": ["AE", "OE_"], "first": ["int_const", "ID", "("]},
    ],
    "OE_": [
        {"rule": ["||", "AE", "OE_"], "first": ["||"]},
        {"rule": [], "first": [";", "]", ",", ")"]},
    ],
    "AE": [
        {"rule": ["RE2", "AE_"], "first": ["int_const", "ID", "("]},
    ],
    "AE_": [
        {"rule": ["&&", "RE2", "AE_"], "first": ["&&"]},
        {"rule": [], "first": [";", "]", ",", ")"]},
    ],
    "RE2": [
        {"rule": ["RE1", "RE2_"], "first": ["int_const", "ID", "("]},
    ],
    "RE2_": [
        {"rule": ["Ro2", "RE1", "RE2_"], "first": ["Ro2"]},
        {"rule": [], "first": ["&&", "||", ";", "]", ",", ")"]},
    ],
    "RE1": [
        {"rule": ["E", "RE1_"], "first": ["int_const", "ID", "("]},
    ],
    "RE1_": [
        {"rule": ["Ro1", "E", "RE1_"], "first": ["Ro1"]},
        {"rule": [], "first": ["Ro2", "&&", "||", ";", "]", ",", ")"]},
    ],
    "E": [
        {"rule": ["T", "E_"], "first": ["int_const", "ID", "("]},
    ],
    "E_": [
        {"rule": ["PM", "T", "E_"], "first": ["+", "-"]},
        {"rule": [], "first": ["Ro1", "Ro2", "&&", "||", ";", "]", ",", ")"]},
    ],
    "T": [
        {"rule": ["F", "T_"], "first": ["int_const", "ID", "("]},
    ],
    "T_": [
        {"rule": ["MDM", "F", "T_"], "first": ["*", "/", "%"]},
        {"rule": [], "first": ["PM", "Ro1", "Ro2", "&&", "||", ";", "]", ",", ")"]},
    ],
    "F": [
    { "rule": ["ID"], "first": ["ID"] },
    { "rule": ["Const"], "first": ["int_const", "string_const", "char_const", "bool_const", "float_const"] },
    { "rule": ["(", "exp", ")"], "first": ["("] },
    { "rule": ["func_call_expr"], "first": ["ID", "*", "::", "->"] },
    { "rule": ["array_access"], "first": ["ID"] },
    { "rule": ["object_access"], "first": ["ID"] },
    { "rule": ["this"], "first": ["this"] },
    { "rule": ["*", "this"], "first": ["*"] },
    { "rule": ["this", "->", "ID"], "first": ["this"] },
    { "rule": ["!", "F"], "first": ["!"] }
    ],
    "dec_stmt": [
        {"rule": ["DT", "ID", "init", "list"], "first": ["DT"]},
    ],
    "list": [
        {"rule": [",", "ID", "init", "list"], "first": [","]},
        {"rule": [";"], "first": [";"]},
    ],
    "init": [
        {"rule": ["=", "exp"], "first": ["="]},
        {"rule": [], "first": [",", ";"]},
    ],
    "Const": [
        {"rule": ["int_const"], "first": ["int_const"]},
        {"rule": ["float_const"], "first": ["float_const"]},
        {"rule": ["string_const"], "first": ["string_const"]},
        {"rule": ["char_const"], "first": ["char_const"]},
        {"rule": ["bool_const"], "first": ["bool_const"]},
    ],
        "func_call": [
        {"rule": ["func_target", "(", "args", ")"], "first": ["ID", "*", "::", "->"]},
    ],
    "func_target": [
        {"rule": ["ID"], "first": ["ID"]},
        {"rule": ["*", "ID"], "first": ["*"]},
        {"rule": ["ID", "::", "ID"], "first": ["ID"]},
        {"rule": ["ID", "->", "ID"], "first": ["ID"]},
    ],
    "func_call_expr": [
        {"rule": ["func_target", "(", "args", ")"], "first": ["ID", "*", "::", "->"]},
    ],
    "args": [
        {"rule": [], "first": [")"]},
        {"rule": ["exp", "args_tail"], "first": ["int_const", "ID", "("]},
    ],
    "args_tail": [
        {"rule": [",", "exp", "args_tail"], "first": [","]},
        {"rule": [], "first": [")"]},
    ],
    "switch_st": [
        {"rule": ["switch", "(", "cond", ")", "{", "Case_list", "default_case", "}"], "first": ["switch"]},
    ],
    "Case_list": [
        {"rule": ["Case_list_tail"], "first": ["case", "}"]},
    ],
    "Case_list_tail": [
        {"rule": ["Case", "Case_list_tail"], "first": ["case"]},
        {"rule": [], "first": ["}"]},
    ],
    "Case": [
        {"rule": ["case", "Const", ":", "stmt_list"], "first": ["case"]},
    ],
    "default_case": [
        {"rule": ["default", ":", "stmt_list"], "first": ["default"]},
        {"rule": [], "first": ["}"]},
    ],
    "slide_st": [
        {"rule": ["for", "(", "f1", ";", "f2", ";", "f3", ")", "f4"], "first": ["for"]},
    ],
    "f1": [
        {"rule": ["dec_stmt_or_Assign"], "first": ["DT", "ID"]},
        {"rule": [";"], "first": [";"]},
    ],
    "dec_stmt_or_Assign": [
        {"rule": ["dec_stmt"], "first": ["DT"]},
        {"rule": ["Assign"], "first": ["ID"]},
    ],
    "f2": [
        {"rule": ["cond"], "first": ["ID", "int_const"]},
    ],
    "f3": [
        {"rule": ["inc_dec_stmt", "ID", "f3_tail"], "first": ["++", "--"]},
        {"rule": ["ID", "f3_tail"], "first": ["ID"]},
        {"rule": [], "first": [")"]},
    ],
    "f3_tail": [
        {"rule": ["inc_dec_stmt"], "first": ["++", "--"]},
        {"rule": ["Assign_op", "exp"], "first": ["C","Assign", "="]},
        {"rule": [], "first": [")"]},
    ],
    "if_else": [
        {"rule": ["if", "(", "cond", ")", "body", "o_else"], "first": ["if"]},
    ],
    "o_else": [
        {"rule": ["else", "body"], "first": ["else"]},
        {"rule": [], "first": ["slide", "DT", "switch", "if", "const", "array", "class", "return", "ID", "}"]},
    ],
    "cond": [
        {"rule": ["ID_const", "RO", "ID_const"], "first": ["ID", "int_const"]},
    ],
    "RO": [
        {"rule": ["Ro1"], "first": ["Ro1"]},
        {"rule": ["Ro2"], "first": ["Ro2"]},
    ],
    "ID_const": [
        {"rule": ["ID"], "first": ["ID"]},
        {"rule": ["Const"], "first": ["int_const", "string_const", "char_const", "bool_const", "float_const"]},
    ],
    "array_declaration": [
        {"rule": ["flex", "BaseType", "ID", "array_suffix", "array_init", ";"], "first": ["flex"]},
    ],
    "array_suffix": [
        {"rule": ["[", "array_size", "]", "array_suffix_tail"], "first": ["["]},
    ],
    "array_suffix_tail": [
        {"rule": ["[", "array_size", "]", "array_suffix_tail"], "first": ["["]},
        {"rule": [], "first": ["=", ";"]},
    ],
    "class_declaration": [
        {"rule": ["class", "ID", "inheritance", "{", "class_body", "}"], "first": ["class"]},
    ],
    "inheritance": [
        {"rule": [":", "base_list"], "first": [":"]},
        {"rule": [], "first": ["{"]},
    ],
    "class_body": [
        {"rule": ["access_section", "class_body_tail"], "first": ["public","private", "protected"]},
    ],
    "access_section": [
        {"rule": ["AM", ":", "members"], "first": ["public","private", "protected"]},
    ],
    "object_declaration": [
        {"rule": ["DT", "ID", "object_dec_tail"], "first": ["DT"]},
    ],
    "object_dec_tail": [
        {"rule": ["(", "para", ")"], "first": ["("]},
        {"rule": [], "first": [";", ","]},
    ],
    "static_member": [
        {"rule": ["static", "DT", "ID"], "first": ["static"]},
    ],
    "name_space": [
        {"rule": ["name_space_def"], "first": ["name_space"]},
        {"rule": ["name_space_usage"], "first": ["using"]},
        {"rule": ["scope_resolution"], "first": ["ID"]},
    ],
    "name_space_def": [
        {"rule": ["name_space", "ID", "{", "name_space_body", "}"], "first": ["name_space"]},
    ],
    "name_space_body": [
        {"rule": ["name_space_member", "name_space_body_tail"], "first": ["DT", "class", "struct", "enum", "func"]},
        {"rule": [], "first": ["}"]},
    ],
    "RT": [
        {"rule": ["BaseType", "array_suffix", "PointerTail"], "first": ["BaseType"]},
        {"rule": ["BaseType", "PointerTail"], "first": ["BaseType"]},
    ],
    "PointerTail": [
        {"rule": ["*", "PointerTail"], "first": ["*"]},
        {"rule": [], "first": [")", ";", ","]},
    ]
}

# Define token types
keywords = {
    "num": "DT", "float": "DT", "double": "DT", "char": "DT", "bool": "DT",
    "true": "bool_const", "false": "bool_const",
    "public": "AM", "protected": "AM", "private": "AM",
    "new": "new", "flex": "array", "this": "this", "abstract": "abstract",
    "final": "final", "slide": "for", "if": "if", "else": "else", "switch": "switch",
    "default": "default", "break": "break", "case": "case", "continue": "continue",
    "static": "static", "give": "return", "void": "void"
}

operators = {
    "+": "PM", "-": "PM", "*": "MDM", "/": "MDM", "%": "MDM",
    "&&": "AND", "||": "OR", "!": "uninary",
    "<": "RO1", ">": "RO1", "<=": "RO1", ">=": "RO1",
    "!=": "RO2", "==": "RO2", "=": "=",
    "+=": "CA", "-=": "CA", "*=": "CA", "/=": "CA", "%=": "CA",
    "++": "Inc_dec", "--": "Inc_dec"
}

puntuators = {",": ",", ";": ";", ":": ":", "(": "(", ")": ")", ".": "."}

identifier_pattern = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")
int_pattern = re.compile(r"^[+-]?[0-9]+$")
float_pattern = re.compile(r"^[+-]?[0-9]*\.[0-9]+$")
char_pattern = re.compile(r"^'(\\.|[^\\'])'$")