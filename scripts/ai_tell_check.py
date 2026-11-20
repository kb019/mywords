#!/usr/bin/env python3
"""Scan a draft for AI tells.

Usage:
    python3 scripts/ai_tell_check.py draft.txt
    cat draft.txt | python3 scripts/ai_tell_check.py -
    python3 scripts/ai_tell_check.py draft.txt --profile path/to/voice.md
    python3 scripts/ai_tell_check.py draft.txt --json

Words listed under "Words they use" in the voice profile are never flagged.
"""

import argparse
import json
import os
import re
import statistics
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
WORDS_FILE = SKILL_DIR / "ai-tells" / "words.md"
PROFILE_REL = Path(".claude") / "humanify" / "voice.md"
