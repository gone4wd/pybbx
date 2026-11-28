lexer grammar BBxLexer;

options { caseInsensitive = true; }

// ---- Statement keywords ----
LET     : 'LET';
PRINT   : 'PRINT' | '?';
INPUT   : 'INPUT';
IF      : 'IF';
THEN    : 'THEN';
ELSE    : 'ELSE';
ENDIF   : 'ENDIF';
FI      : 'FI';
FOR     : 'FOR';
TO      : 'TO';
STEP    : 'STEP';
NEXT    : 'NEXT';
WHILE   : 'WHILE';
WEND    : 'WEND';
REPEAT  : 'REPEAT';
UNTIL   : 'UNTIL';
SWITCH  : 'SWITCH';
CASE    : 'CASE';
DEFAULT : 'DEFAULT';
BREAK   : 'BREAK';
SWEND   : 'SWEND';
GOTO    : 'GOTO';
GOSUB   : 'GOSUB';
RETURN  : 'RETURN';
ON      : 'ON';
DIM     : 'DIM';
READ    : 'READ';
DATA    : 'DATA';
RESTORE : 'RESTORE';
EXITTO  : 'EXITTO';
IOLIST  : 'IOLIST';
IOL     : 'IOL';
ALL     : 'ALL';
DREAD   : 'DREAD';
OPEN    : 'OPEN';
CLOSE   : 'CLOSE';
WRITE   : 'WRITE';
REMOVE  : 'REMOVE';
RECORD  : 'RECORD';
SETERR  : 'SETERR';
RETRY   : 'RETRY';
PRECISION : 'PRECISION';
DEF     : 'DEF';
FNEND   : 'FNEND';
FNERR   : 'FNERR';
END     : 'END';
STOP    : 'STOP';
CALL    : 'CALL';
ENTER   : 'ENTER';
EXIT    : 'EXIT';
RUN     : 'RUN';
RELEASE : 'RELEASE';
RESET   : 'RESET';
WAIT    : 'WAIT';
SERIAL  : 'SERIAL';
MKEYED  : 'MKEYED';

// ---- Operators ----
AND     : 'AND';
OR      : 'OR';
POW     : '^';
BANG    : '!';
STAR    : '*';
SLASH   : '/';
PLUS    : '+';
MINUS   : '-';
LE      : '<=';
GE      : '>=';
NE      : '<>';
LT      : '<';
GT      : '>';
EQ      : '=';

// ---- Punctuation ----
LPAREN  : '(';
RPAREN  : ')';
LBRACK  : '[';
RBRACK  : ']';
COMMA   : ',';
SEMI    : ';';
COLON   : ':';

// ---- Literals / names ----
NUMBER   : (DIGIT+ ('.' DIGIT*)? | '.' DIGIT+) ([E] [+-]? DIGIT+)? ;
STRING   : '"' ( ~["\r\n] | '""' )* '"' ;
MNEMONIC : '\'' [A-Z0-9_]+ '\'' ;
HEXSTRING : '$' ([0-9A-F])* '$' ;       // $50524F2F35$ : two hex digits per character
AT       : '@' ;
FIELDREF : [A-Z] [A-Z0-9_]* '.' [A-Z] [A-Z0-9_]* [$%]? ;   // template field: REC.NAME$ or REC.AMOUNT
FNNAME   : 'FN' [A-Z0-9_]* [$%]? ;          // user-defined function name (FNxxx)
IDENT    : [A-Z] [A-Z0-9_]* [$%]? ;

fragment DIGIT : [0-9] ;

// ---- Whitespace, comments, continuation ----
CONTINUATION : '\\' [ \t]* '\r'? '\n' -> skip ;
REMARK   : 'REM' ([ \t] ~[\r\n]*)? -> skip ;
NEWLINE  : '\r'? '\n' ;
WS       : [ \t]+ -> skip ;
