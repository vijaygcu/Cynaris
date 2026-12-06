"""
config.py — Centralised configuration for the CrewAI Market Research system.

Reads environment variables from a .env file (or the shell environment).
Provides sensible defaults so the system can run with minimal setup.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# ── Load .env if present ────────────────────────────────────────────────────
load_dotenv()

# ── LLM ─────────────────────────────────────────────────────────────────────
OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL:   str = os.getenv("OPENAI_MODEL_NAME", "gpt-4o")

# ── Tools ────────────────────────────────────────────────────────────────────
SERPER_API_KEY: str = os.getenv("SERPER_API_KEY", "")
USE_WEB_SEARCH: bool = bool(SERPER_API_KEY)

# ── Output ───────────────────────────────────────────────────────────────────
OUTPUT_PATH: Path = Path(os.getenv("OUTPUT_PATH", "output/report.md"))
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# ── Validation ───────────────────────────────────────────────────────────────
def validate() -> None:
    """Raise a clear error if critical credentials are missing."""
    if not OPENAI_API_KEY or OPENAI_API_KEY.startswith("sk-..."):
        raise EnvironmentError(
            "\n[ERROR] OPENAI_API_KEY is not set.\n"
            "Copy .env.example → .env and fill in your key.\n"
            "Get one at: https://platform.openai.com/api-keys\n"
        )
