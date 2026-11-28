#!/bin/sh
# Regenerate the Python lexer/parser/visitor from the grammars.
# Option A - standard ANTLR 4 (needs Java):
#   java -jar antlr-4.13.2-complete.jar -Dlanguage=Python3 -visitor -no-listener \
#        -o bbxgen grammar/BBxLexer.g4 grammar/BBxParser.g4
# Option B - antlr-ng (needs Node; this is what produced the checked-in bbxgen/):
set -e
npm install antlr-ng
npx antlr-ng -Dlanguage=Python3 -v -l false -o bbxgen grammar/BBxLexer.g4 grammar/BBxParser.g4
touch bbxgen/__init__.py
python3 tools/gen_ir_schema.py   # IR node classes for the runtime (bbxpy/ir_schema.py)
