"""Error types and the BBx error message table."""

from typing import List, Optional
from antlr4.error.ErrorListener import ErrorListener


ERROR_MESSAGES = {
    2: "End of file",
    11: "Record not found",
    12: "File does not exist",
    14: "Channel not open",
    15: "Channel already open",
    17: "I/O error or operation not allowed on this channel",
    20: "Label or line number not found",
    21: "Unknown function",
    24: "Function ended without RETURN",
    26: "STRING/NUMBER MISMATCH",   # text shown on the BASIS NUM() page
    40: "Division by zero",
    41: "Invalid integer",
    42: "Array not dimensioned",
    43: "Mask error",
    44: "Function not defined",
    45: "Invalid argument",
    46: "Out of DATA",
    47: "Substring or subscript out of range",
    49: "Statement not valid here",
    127: "Escape",
    152: "Unsupported MODE option",
    48: "Template or field not defined",
}


class BBxSyntaxError(Exception):
    """Raised when the program cannot be parsed or its blocks do not match."""


class BranchTaken(Exception):
    """An error branch (ERR=) was taken inside an expression: abandon the rest of the statement."""


class BBxError(Exception):
    """A runtime error that SETERR / ERR= can trap."""

    def __init__(self, code: int, detail: str = ""):
        self.code = code
        self.detail = detail
        super().__init__(self.message)

    @property
    def message(self) -> str:
        text = ERROR_MESSAGES.get(self.code, "Error")
        return f"{text}: {self.detail}" if self.detail else text


class BBxRuntimeError(Exception):
    """An untrapped runtime error, reported with its source line."""

    def __init__(self, code: int, message: str, line: Optional[int]):
        self.code = code
        self.line = line
        where = f" at line {line}" if line else ""
        super().__init__(f"!ERROR={code}{where} ({message})")


class _CollectingErrorListener(ErrorListener):
    def __init__(self):
        self.errors: List[str] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"line {line}:{column} {msg}")
