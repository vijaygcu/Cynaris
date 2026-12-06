"""
tasks.py — Task definitions for the CrewAI Market Research system.

Tasks form a sequential pipeline:
  research_task → analysis_task → writing_task → editing_task

Each task receives the full output of all prior tasks via `context`.
"""

from crewai import Task

from agents import create_analyst, create_editor, create_researcher, create_writer


REPORT_STRUCTURE = """
The final report MUST contain the following sections in order:

1. **Executive Summary** (250–300 words)
   - Key findings, market outlook, top 3 strategic recommendations

2. **Market Overview**
   - Definition and scope of the market
   - Current market size (with year and currency)
   - Historical growth rate (last 3–5 years)
   - Projected CAGR and forecast horizon

3. **Market Segmentation**
   - By product/service type
   - By geography (at least 3 regions)
   - By end-user / customer segment

4. **Competitive Landscape**
   - Top 5 players with brief profile (market share, strengths, weaknesses)
   - Competitive intensity summary

5. **SWOT Analysis**
   - Presented as a 2×2 table in Markdown

6. **Key Trends & Drivers**
   - At least 5 significant trends shaping the market

7. **Risks & Challenges**
   - Regulatory, technological, economic, and competitive risks

8. **Strategic Opportunities**
   - Whitespace areas, underserved segments, emerging geographies

9. **Strategic Recommendations**
   - 5 concrete, prioritised recommendations for market entrants or incumbents

10. **Conclusion**

11. **References / Sources** (URL or publication name where applicable)
"""


def build_tasks(topic: str) -> tuple[Task, Task, Task, Task]:
    """
    Create and wire all four tasks for the given market *topic*.
    Returns (research_task, analysis_task, writing_task, editing_task).
    """
    researcher = create_researcher()
    analyst    = create_analyst()
    writer     = create_writer()
    editor     = create_editor()

    # ── Task 1: Research ──────────────────────────────────────────────────────
    research_task = Task(
        description=f"""
Conduct thorough market research on the following topic:

**Topic**: {topic}

Your deliverable is a structured research brief containing:

- **Market Definition**: What exactly this market covers and what it excludes.
- **Market Size & Growth**: Current size (TAM), growth rates, and forecasts.
  Include specific numbers with years and sources where possible.
- **Key Players**: Top 5–10 companies by market share or prominence.
  For each: name, estimated share, main products/services, and recent news.
- **Consumer / Customer Profile**: Who buys in this market, their pain points,
  and purchase decision factors.
- **Trends**: At least 5 major trends (technological, social, regulatory, etc.)
- **Regulatory Environment**: Any key regulations, compliance requirements, or
  upcoming legislative changes that affect this market.
- **Recent Developments**: Notable news, M&A, funding rounds, or disruptions
  from the past 12 months.
- **Data Sources**: List every source you used (name + URL if applicable).

Format your output as a detailed structured brief with clear headings and
bullet points. Be specific — include numbers and dates wherever possible.
""",
        expected_output=(
            "A comprehensive, well-structured research brief with clear sections "
            "covering market size, key players, trends, consumer profile, "
            "regulatory environment, and recent developments. All claims should "
            "be attributed to sources."
        ),
        agent=researcher,
    )

    # ── Task 2: Analysis ──────────────────────────────────────────────────────
    analysis_task = Task(
        description=f"""
Using the research brief provided, perform a deep strategic analysis of the
**{topic}** market.

Produce a structured analytical document containing:

1. **SWOT Analysis**
   Provide a thorough SWOT (Strengths, Weaknesses, Opportunities, Threats).
   Each quadrant should have at least 4 specific, evidence-backed points.

2. **Competitive Landscape Assessment**
   - Rank the top 5 competitors and explain their positioning.
   - Identify the dominant competitive strategy (cost leadership, differentiation,
     niche focus, etc.)
   - Highlight any whitespace not currently served by major players.

3. **Market Attractiveness Scoring**
   Score the market across these dimensions (1–10 with justification):
   - Market size, Growth rate, Competitive intensity, Barrier to entry,
     Regulatory risk, Technological disruption risk

4. **Key Opportunity Areas**
   Identify the top 3 strategic opportunities with:
   - Description of the opportunity
   - Estimated addressable value
   - What capabilities are needed to capture it
   - Risk level (Low / Medium / High)

5. **Critical Success Factors**
   What does a company *need* to win in this market?

6. **Strategic Recommendations Draft**
   5 initial strategic recommendations (the Writer will refine these).
""",
        expected_output=(
            "A structured analytical document with SWOT table, competitive "
            "landscape, market attractiveness scores, top 3 opportunities, "
            "critical success factors, and 5 draft strategic recommendations."
        ),
        agent=analyst,
        context=[research_task],
    )

    # ── Task 3: Writing ───────────────────────────────────────────────────────
    writing_task = Task(
        description=f"""
Using the research brief and strategic analysis provided, write a complete,
professional market research report on **{topic}**.

{REPORT_STRUCTURE}

Additional writing guidelines:
- Tone: Professional, authoritative, yet accessible to a senior business audience.
- Use **bold** for key terms on first use.
- Use tables where comparisons are helpful (especially for SWOT and competitive
  landscape).
- Avoid buzzwords and marketing speak — prioritise clarity and specificity.
- Every quantitative claim must reference its source (inline citation is fine).
- Target length: 1,800–2,500 words (excluding the SWOT table and references).
- Begin the document with:
  ```
  # Market Research Report: {topic}
  *Generated by CrewAI Multi-Agent System*
  *Date: {{today's date}}*
  ```
""",
        expected_output=(
            "A complete, polished market research report in Markdown format with "
            "all 11 required sections, professional tone, accurate data, and "
            "clear structure. Minimum 1,800 words."
        ),
        agent=writer,
        context=[research_task, analysis_task],
    )

    # ── Task 4: Editing & Final Output ────────────────────────────────────────
    editing_task = Task(
        description=f"""
Review the market research report on **{topic}** and produce the final,
publication-ready version.

Your editing checklist:
- [ ] All 11 required sections are present and correctly ordered
- [ ] Executive Summary accurately reflects the full report's key points
- [ ] SWOT is formatted as a Markdown table
- [ ] All quantitative claims have a source attribution
- [ ] No logical inconsistencies between sections
- [ ] Grammar, spelling, and punctuation are correct throughout
- [ ] Headings follow a consistent hierarchy (H1 → H2 → H3)
- [ ] The report reads as a cohesive whole, not disconnected sections
- [ ] Strategic recommendations are concrete and actionable (not generic)
- [ ] References section is present and complete

After editing:
1. Output the **complete, final report** in Markdown — do not truncate or
   summarise. This is the verbatim content that will be saved to disk.
2. Add an editorial note at the very end:
   ```
   ---
   *Report reviewed and approved by the Editorial team.*
   *Quality checks passed: ✅ Structure | ✅ Data Integrity | ✅ Style*
   ```
""",
        expected_output=(
            "The complete, final, publication-ready market research report in "
            "Markdown format. Must be the full text — not a summary. "
            "Includes all 11 sections plus the editorial sign-off."
        ),
        agent=editor,
        context=[research_task, analysis_task, writing_task],
        output_file=str(config.OUTPUT_PATH),
    )

    return research_task, analysis_task, writing_task, editing_task


# ── Late import to avoid circular import ─────────────────────────────────────
import config  # noqa: E402
