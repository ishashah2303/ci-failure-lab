"""Module with intentional lint violations.

Ruff flags several distinct rules here so the lint-failure workflow produces
multi-error output rather than a single line — closer to what a real lint
failure looks like, and a better test of the Phase 2 parser.
"""
import os
import sys
from typing import List


def   badly_formatted( x,y ):
    unused_variable = 42
    result=x+y
    return result


def duplicate_keys():
    return {"a": 1, "a": 2}


class lowercase_class_name:
    pass
