"""
crew.py — Crew assembly for the CrewAI Market Research system.

Wires agents + tasks into a sequential Crew and kicks it off.
"""

from crewai import Crew, Process

from tasks import build_tasks


def run_market_research(topic: str) -> str:
    """
    Assemble and run the market research crew for the given *topic*.

    Returns the final report as a string (also written to OUTPUT_PATH).
    """
    research_task, analysis_task, writing_task, editing_task = build_tasks(topic)

    crew = Crew(
        agents=[
            research_task.agent,
            analysis_task.agent,
            writing_task.agent,
            editing_task.agent,
        ],
        tasks=[research_task, analysis_task, writing_task, editing_task],
        process=Process.sequential,   # Each task receives prior context
        verbose=True,
        memory=False,                 # Stateless — each run is independent
        max_rpm=10,                   # Stay within OpenAI rate limits
    )

    result = crew.kickoff()
    return str(result)
