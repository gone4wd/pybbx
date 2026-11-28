#!/usr/bin/env python3
"""Command-line entry point and compatibility import: ``python bbx_interpreter.py prog.bbx``.

The implementation lives in the ``bbxpy`` package.
"""
import sys

from bbxpy import *  # noqa: F401,F403
from bbxpy import main

if __name__ == "__main__":
    sys.exit(main())
