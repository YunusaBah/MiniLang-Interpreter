# MiniLang Grammar (EBNF)

The grammar below describes the syntax accepted by the current parser. Terminals are written in quotes; braces mean repetition and square brackets mean optional syntax.

```ebnf
program           = { declaration } ;
declaration       = function-declaration | variable-declaration | statement ;

function-declaration
                  = "function", identifier, "(", [ parameters ], ")", block ;
parameters        = identifier, { ",", identifier } ;

variable-declaration
                  = "let", identifier, "=", expression, ";" ;

statement         = print-statement
                  | if-statement
                  | while-statement
                  | return-statement
                  | block
                  | assignment
                  | expression-statement ;

print-statement   = "print", expression, ";" ;
if-statement      = "if", "(", expression, ")", statement,
                    [ "else", statement ] ;
while-statement   = "while", "(", expression, ")", statement ;
return-statement  = "return", [ expression ], ";" ;
block             = "{", { declaration }, "}" ;
assignment        = identifier, "=", expression, ";" ;
expression-statement = expression, ";" ;

expression        = logical-or ;
logical-or        = logical-and, { "OR", logical-and } ;
logical-and       = equality, { "AND", equality } ;
equality          = comparison, { ( "==" | "!=" ), comparison } ;
comparison        = term, { ( ">" | ">=" | "<" | "<=" ), term } ;
term              = factor, { ( "+" | "-" ), factor } ;
factor            = unary, { ( "*" | "/" ), unary } ;
unary             = ( "NOT" | "-" ), unary | call ;
call              = primary, { "(", [ arguments ], ")" } ;
arguments         = expression, { ",", expression } ;
primary           = integer | string | "true" | "false"
                  | identifier | "(", expression, ")" ;

identifier        = letter-or-underscore, { letter | digit | "_" } ;
integer           = digit, { digit } ;
string            = '"', { string-character | escape-sequence }, '"' ;
```

## Notes

- Keywords are case-sensitive. The boolean literals and statement keywords are lowercase; logical operators are uppercase: `AND`, `OR`, and `NOT`.
- Strings use double quotes. Supported escapes are newline (\n), tab (\t), quote (\") and backslash (\\).
- A single-line comment begins with `//`.
- Every variable declaration, assignment, print statement, return statement, and expression statement ends with a semicolon.
- Function parameters and call arguments are positional. The parser limits each list to 255 items.
- Decimal numbers, arrays, and input statements are not part of the current grammar.
