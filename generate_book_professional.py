#!/usr/bin/env python3
"""
Generate Professional CBME Book - book_professional.html
Sidebar TOC, sequential chapters, Bootstrap styling, responsive tables.
"""

import json
from pathlib import Path
import markdown
import re

def natural_sort_key(code):
    """Natural sort for CM codes."""
    parts = re.split(r'(\d+(?:\.\d+)?)', code)
    return [int(c)
