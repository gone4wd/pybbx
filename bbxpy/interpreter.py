"""The Interpreter class: state setup plus the mixins that implement it."""

import math
import os
import random
import sys
import time
from typing import Any, Dict, List, Optional
from bbxgen.BBxParserVisitor import BBxParserVisitor
from .values import BBxArray, Template
from .program import Stmt, Frame, Func
from .files import Channel
from .loader import LoaderMixin
from .runtime import RuntimeMixin
from .expressions import ExpressionMixin
from .templates import TemplateMixin
from .builtins import BuiltinsMixin
from .output import OutputMixin
from .fileio import FileMixin
from .control import ControlMixin
from .statements import StatementMixin
from .iolist import IoListMixin
from .calls import CallMixin


class Interpreter(LoaderMixin, RuntimeMixin, ExpressionMixin, TemplateMixin, BuiltinsMixin,
                  OutputMixin, FileMixin, ControlMixin, StatementMixin, IoListMixin, CallMixin, BBxParserVisitor):
    """Walks the ANTLR parse tree; the behaviour lives in the mixins."""

    def __init__(self, stdin=None, stdout=None, base_dir: Optional[str] = None):
        self.inp = stdin if stdin is not None else sys.stdin
        self.out = stdout if stdout is not None else sys.stdout
        self.base_dir = base_dir or os.getcwd()
        self.console_col = 0
        self.rng = random.Random()
        self.sleep = time.sleep
        self.argv = [os.path.abspath(sys.argv[0])]  # ARGV(0); user arguments follow
        self.released = False
        self.call_stack: List[str] = []
        self.default_prec = 16
        self._reset_state()

        self.builtins = {
            "LEN": (self.fn_len, 1, 1), "STR": (self.fn_str, 1, 1),
            "VAL": (self.fn_val, 1, 1), "NUM": (self.fn_num, 1, 1), "CHR": (self.fn_chr, 1, 1),
            "ASC": (self.fn_asc, 1, 1), "UCS": (self.fn_ucs, 1, 1),
            "LCS": (self.fn_lcs, 1, 1), "PAD": (self.fn_pad, 2, 4),
            "SUB": (self.fn_sub, 3, 3), "POS": (self._pos, 1, 3),
            "HTA": (self.fn_hta, 1, 1), "ATH": (self.fn_ath, 1, 1),
            "BIN": (self.fn_bin, 2, 2), "DEC": (self.fn_dec, 1, 1),
            "INT": (self.fn_int, 1, 1), "IPT": (self.fn_int, 1, 1),
            "FPT": (self.fn_fpt, 1, 1), "ABS": (self.fn_abs, 1, 1),
            "SGN": (self.fn_sgn, 1, 1), "SQR": (self.fn_sqr, 1, 1),
            "SIN": (self.fn_trig(math.sin), 1, 1),
            "COS": (self.fn_trig(math.cos), 1, 1),
            "TAN": (self.fn_trig(math.tan), 1, 1),
            "ATN": (self.fn_trig(math.atan), 1, 1),
            "LOG": (self.fn_log, 1, 1), "EXP": (self.fn_trig(math.exp), 1, 1),
            "RND": (self.fn_rnd, 1, 1), "ROUND": (self.fn_round, 2, 2),
            "MIN": (self.fn_min, 2, 99), "MAX": (self.fn_max, 2, 99),
            "MOD": (self.fn_mod, 2, 2), "TAB": (self.fn_tab, 1, 1),
            "AND": (self.fn_and, 2, 2), "IOR": (self.fn_ior, 2, 2),
            "XOR": (self.fn_xor, 2, 2), "NOT": (self.fn_not, 1, 1),
            "KEY": (self.fn_key, 1, 1), "KEYF": (self.fn_keyf, 1, 1),
            "KEYL": (self.fn_keyl, 1, 1), "KEYN": (self.fn_keyn, 1, 1),
            "KEYP": (self.fn_keyp, 1, 1),
            "FILL": (self.fn_fill, 1, 2), "SWAP": (self.fn_swap, 1, 2),
            "PCK": (self.fn_pck, 2, 2), "UPK": (self.fn_upk, 1, 1),
            "SSORT": (self.fn_ssort, 2, 4), "CRC": (self.fn_crc, 1, 2),
            "CVS": (self.fn_cvs, 2, 2), "ARGV": (self.fn_argv, 1, 1),
            "JUL": (self.fn_jul, 3, 3), "DATE": (self.fn_date, 1, 2),
            "ERRMES": (self.fn_errmes, 1, 1),
            "TRIM": (self.fn_trim, 1, 1),  # extension, not BBx
        }

    def _reset_state(self):
        self._rest: List[Any] = []  # statements left on the current inline-IF line
        self.stmts: List[Stmt] = []
        self.labels: Dict[str, int] = {}
        self.lines: Dict[int, int] = {}
        self.functions: Dict[str, Func] = {}
        self.break_target: Dict[int, int] = {}
        self.data: List[Any] = []
        self.data_marks: List[tuple] = []
        self.data_ptr = 0
        self.globals: Dict[str, Any] = {}
        self.arrays: Dict[str, BBxArray] = {}
        self.strlen: Dict[str, int] = {}
        self.templates: Dict[str, Template] = {}
        self.channels: Dict[int, Channel] = {}
        self.frames: List[Frame] = [Frame()]
        self.for_state: Dict[int, tuple] = {}
        self.prec = 2
        self._set_precision(16)
        self.err_code = 0
        self.err_target: Optional[int] = None
        self.err_pc: Optional[int] = None
        self.seterr_saved: Optional[int] = None  # SETERR value to restore on RETRY
        self.pc = 0
        self.next_pc = 0
        self.jumped = False
        self.running = False
        self.call_args = None  # CALL arguments waiting for ENTER (None: not called)
        self.call_caller = None
        self.entered = False
        self.linked: List[tuple] = []  # (caller variable, ENTER variable) by-reference pairs
        self.exit_code = 0
