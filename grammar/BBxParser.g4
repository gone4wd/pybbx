parser grammar BBxParser;

options { tokenVocab = BBxLexer; }

program : line* EOF ;

line    : lineNumber? label? statementList? NEWLINE ;

lineNumber : NUMBER ;
label      : IDENT COLON ;

// BBx separates statements with ';'. ':' is not a separator: it introduces an output mask (PRINT x:"##0").
statementList : statement (SEMI statement)* SEMI? ;

statement
    : LET? lvalue EQ expr                                        # assignStmt
    | op=(PRINT | WRITE) printList?                              # printStmt
    | op=(PRINT | WRITE) ioOpts printList?                       # printFileStmt
    | op=(PRINT | WRITE) RECORD ioOpts expr                      # writeRecordStmt
    | INPUT inputList                                            # inputStmt
    | INPUT ioOpts inputList                                     # inputFileStmt
    | IOLIST printList                                           # iolistStmt
    | IF expr THEN statementList (ELSE statementList)? FI?        # ifInlineStmt
    | IF expr THEN                                               # ifBlockStmt
    | ELSE                                                       # elseStmt
    | (ENDIF | FI)                                               # endifStmt
    | FOR IDENT EQ expr TO expr (STEP expr)?                     # forStmt
    | NEXT IDENT?                                                # nextStmt
    | WHILE expr                                                 # whileStmt
    | WEND                                                       # wendStmt
    | REPEAT                                                     # repeatStmt
    | UNTIL expr                                                 # untilStmt
    | SWITCH expr                                                # switchStmt
    | CASE DEFAULT                                               # defaultStmt
    | CASE expr                                                  # caseStmt
    | DEFAULT                                                    # defaultStmt   // extension: bare DEFAULT
    | BREAK                                                      # breakStmt
    | SWEND                                                      # swendStmt
    | GOTO target                                                # gotoStmt
    | GOSUB target                                               # gosubStmt
    | RETURN expr?                                               # returnStmt
    | ON expr (GOTO | GOSUB) target (COMMA target)*              # onStmt
    | DIM dimItem (COMMA dimItem)*                               # dimStmt
    | (READ | DREAD) inputList                                  # readDataStmt   // READ is an extension; DREAD is the BBx verb
    | EXITTO target                                              # exittoStmt
    | READ ioOpts inputList?                                    # readFileStmt
    | READ RECORD ioOpts lvalue                                  # readRecordStmt
    | DATA dataItem (COMMA dataItem)*                            # dataStmt
    | RESTORE target?                                            # restoreStmt
    | OPEN ioOpts expr                                           # openStmt
    | SERIAL createArgs                                          # serialStmt
    | MKEYED createArgs                                          # mkeyedStmt
    | CLOSE ioOpts                                               # closeStmt
    | REMOVE ioOpts                                              # removeStmt
    | SETERR target                                              # seterrStmt
    | RETRY                                                      # retryStmt
    | PRECISION expr                                             # precisionStmt
    | DEF FNNAME (LPAREN paramList? RPAREN)? EQ expr             # defInlineStmt
    | DEF FNNAME (LPAREN paramList? RPAREN)?                     # defBlockStmt
    | FNEND                                                      # fnendStmt
    | FNERR expr                                                 # fnerrStmt
    | END                                                        # endStmt
    | STOP                                                       # stopStmt
    | CALL expr (COMMA callArg)*                                 # callStmt
    | ENTER (enterArg (COMMA enterArg)*)?                        # enterStmt
    | EXIT expr?                                                 # exitStmt
    | RUN (expr (COMMA ioOpt)?)?                                 # runStmt
    | RELEASE                                                    # releaseStmt
    | RESET                                                      # resetStmt
    | WAIT expr                                                  # waitStmt
    ;

callArg    : IDENT LBRACK ALL RBRACK  # callAll
           | ioOpt                    # callOpt
           | expr                     # callVal
           ;
enterArg   : IDENT LBRACK ALL RBRACK  # enterAll
           | ioOpt                    # enterOpt
           | IDENT                    # enterVar
           ;

createArgs : expr (COMMA createArg)* ;
createArg  : ioOpt | expr ;

target     : IDENT | NUMBER ;
paramList  : IDENT (COMMA IDENT)* ;
dataItem   : MINUS? NUMBER | STRING ;
exprList   : expr (COMMA expr)* ;
fnEnd      : END EQ expr ;                 // function-level END=label

// Items are separated by ','. A trailing ',' suppresses the newline (unverified against BBx).
printList  : printItem (COMMA printItem?)* ;
printItem  : expr (COLON expr)?               // expr:mask applies a STR() mask
           | mnemonic
           | atPos
           | IDENT LBRACK ALL RBRACK              // array[ALL]: every element, one field each
           | STAR                                 // null field
           | IOL EQ target                        // items of the IOLIST at that line
           ;
mnemonic   : MNEMONIC (LPAREN exprList RPAREN)? ;   // 'CS' or 'BOX'(10,12,4,4)
atPos      : AT LPAREN expr (COMMA expr)? RPAREN ;  // @(col) or @(col,row)
// Input lists (READ / INPUT / DREAD): variables are read, everything else is output.
inputList  : inputItem (COMMA inputItem)* ;
inputItem
    : lvalue (COLON LPAREN verifyItem (COMMA verifyItem)* RPAREN)?   # inVar
    | IDENT LBRACK ALL RBRACK                                       # inAll
    | STAR                                                          # inSkip
    | IOL EQ target                                                 # inIol
    | mnemonic                                                      # inMnemonic
    | atPos                                                         # inAt
    | STRING                                                        # inText
    ;
verifyItem
    : (STRING | HEXSTRING) EQ target              # verifyMatch   // "FRED"=2100: branch when the input equals it
    | IDENT EQ expr COMMA expr                    # verifyLen     // LEN=min,max
    | expr                                        # verifyRange   // numeric range / decimals
    ;

// (channel [, OPTION=value]*)
ioOpts     : LPAREN expr (COMMA ioOpt)* RPAREN ;
ioOpt      : (IDENT | END) EQ expr ;

lvalue
    : IDENT LBRACK exprList RBRACK                # arrayLvalue
    | IDENT LPAREN expr (COMMA expr)? RPAREN      # substrLvalue
    | FIELDREF                                    # fieldLvalue
    | IDENT                                       # varLvalue
    ;
lvalueList : lvalue (COMMA lvalue)* ;

dimRange   : expr (COLON expr)? ;

dimItem
    : IDENT LBRACK dimRange (COMMA dimRange)* RBRACK
        (LPAREN expr (COMMA expr)? RPAREN)?       # dimArray      // A[5], B[-5:20,100], S$[10:20](10,"*")
    | IDENT LPAREN expr (COMMA expr)? RPAREN      # dimString     // A$(9) or A$(9,"*")
    | IDENT COLON expr                            # dimTemplate   // template string, literal or expression
    ;

expr
    : op=(PLUS | MINUS | BANG) expr               # unaryExpr
    | expr POW expr                               # powExpr
    | expr op=(STAR | SLASH) expr                 # mulExpr
    | expr op=(PLUS | MINUS) expr                 # addExpr
    | expr op=(LT | LE | GT | GE | EQ | NE) expr  # cmpExpr
    | expr op=(AND | OR) expr                     # logicExpr
    | primary                                     # primaryExpr
    ;

primary
    : NUMBER                                                  # numberLit
    | STRING                                                  # stringLit
    | HEXSTRING                                               # hexLit
    | IDENT LPAREN expr (COMMA expr)? COLON expr RPAREN        # maskCall   // STR(n:mask), DATE(julian{,time}:format)
    | FNNAME (LPAREN exprList? RPAREN)?                       # userFnCall
    | (IDENT | AND) LPAREN exprList? (COMMA fnEnd)? RPAREN    # callOrSubstr   // AND( is the bitwise function
    | IDENT LBRACK exprList RBRACK                            # arrayElem
    | FIELDREF                                                # fieldRef
    | IDENT                                                   # variable
    | LPAREN expr RPAREN                                      # parens
    ;
