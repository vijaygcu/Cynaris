"""
tools.py — Tool factory for the CrewAI Market Research system.

Builds a list of tools available to the Researcher agent.
Web-search tools are only included when SERPER_API_KEY is present.
"""

from __future__ import annotations

from typing import List

import config


def build_researcher_tools() -> List:
    """Return the tool set for the Researcher agent."""
    tools: List = []

    if config.USE_WEB_SEARCH:
        try:
            from crewai_tools import SerperDevTool, ScrapeWebsiteTool
            tools.append(SerperDevTool())
            tools.append(ScrapeWebsiteTool())
            print("[Tools] ✅ Web search enabled (Serper + ScrapeWebsite)")
        except ImportError as exc:
            print(f"[Tools] ⚠️  Could not load web-search tools: {exc}")
    else:
        print(
            "[Tools] ℹ️  SERPER_API_KEY not set — Researcher will use "
            "LLM knowledge only (no live web data)."
        )

    return tools
