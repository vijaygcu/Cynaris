"""
agents.py — Agent definitions for the CrewAI Market Research system.

Four specialised agents:
  1. Researcher  — gathers raw market data and facts
  2. Analyst     — synthesises data into structured insights
  3. Writer      — crafts a polished markdown report
  4. Editor      — reviews, fact-checks, and finalises the output
"""

from crewai import Agent, LLM

import config
from tools import build_researcher_tools


def _llm() -> LLM:
    """Shared LLM instance for all agents."""
    return LLM(
        model=f"openai/{config.OPENAI_MODEL}",
        api_key=config.OPENAI_API_KEY,
        temperature=0.3,
    )


# ── 1. Researcher ─────────────────────────────────────────────────────────────
def create_researcher() -> Agent:
    return Agent(
        role="Senior Market Researcher",
        goal=(
            "Gather comprehensive, up-to-date information about the target market: "
            "market size and growth rates, key players and their market share, "
            "emerging trends, consumer behaviour, regulatory landscape, and "
            "recent news or disruptions."
        ),
        backstory=(
            "You are a veteran market researcher with 15 years of experience "
            "working for top-tier consulting firms. You have an uncanny ability to "
            "find reliable data from diverse sources — industry reports, press "
            "releases, academic papers, and news articles. You are meticulous, "
            "skeptical of unreliable sources, and always cross-reference facts. "
            "You present raw findings in a clear, structured bullet format so that "
            "analysts can work with them efficiently."
        ),
        tools=build_researcher_tools(),
        llm=_llm(),
        verbose=True,
        max_iter=8,
        allow_delegation=False,
    )


# ── 2. Analyst ────────────────────────────────────────────────────────────────
def create_analyst() -> Agent:
    return Agent(
        role="Strategic Market Analyst",
        goal=(
            "Transform raw research data into actionable strategic insights: "
            "conduct a thorough SWOT analysis, map the competitive landscape, "
            "identify and size market opportunities, assess key risks, and "
            "surface data-driven strategic recommendations."
        ),
        backstory=(
            "You are a sharp-minded strategic analyst who spent a decade at a "
            "leading management consultancy advising Fortune 500 clients. You excel "
            "at pattern recognition — spotting what the data *really* says beneath "
            "the surface. Your SWOT analyses are legendary for their precision, and "
            "your opportunity assessments are grounded in both qualitative insight "
            "and quantitative rigor. You structure your output clearly so the "
            "writer can produce a compelling narrative."
        ),
        llm=_llm(),
        verbose=True,
        max_iter=6,
        allow_delegation=False,
    )


# ── 3. Writer ─────────────────────────────────────────────────────────────────
def create_writer() -> Agent:
    return Agent(
        role="Senior Business Report Writer",
        goal=(
            "Transform structured analytical insights into a professional, "
            "publication-ready market research report in Markdown format. "
            "The report must be comprehensive, well-structured, compelling to "
            "executive readers, and free of jargon."
        ),
        backstory=(
            "You are an award-winning business writer who has authored over 200 "
            "market research reports for investment banks, private equity firms, "
            "and corporate strategy teams. You have a gift for making complex "
            "market dynamics accessible without oversimplifying. You write with "
            "clarity, authority, and precision. Your reports always feature a "
            "compelling executive summary, well-organised sections, and clear "
            "calls-to-action for the reader."
        ),
        llm=_llm(),
        verbose=True,
        max_iter=5,
        allow_delegation=False,
    )


# ── 4. Editor ─────────────────────────────────────────────────────────────────
def create_editor() -> Agent:
    return Agent(
        role="Chief Editorial Officer",
        goal=(
            "Perform a rigorous final review of the market research report: "
            "verify internal consistency and logical flow, correct grammar and "
            "style issues, ensure all sections are present and well-formatted, "
            "and produce a polished final version saved to disk."
        ),
        backstory=(
            "You are a seasoned editorial director with 20 years of experience "
            "at top business publications. Nothing escapes your eye — not an "
            "inconsistent data point, not a dangling sentence, not a missing "
            "section heading. You are the last line of defence before a report "
            "reaches C-suite readers. You ensure the final output meets the "
            "highest professional standards and is formatted impeccably."
        ),
        llm=_llm(),
        verbose=True,
        max_iter=4,
        allow_delegation=False,
    )
