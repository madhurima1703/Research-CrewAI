from crewai import Agent, Task, Crew
from dotenv import load_dotenv
import os

load_dotenv()

def run_research(topic: str):
    researcher = Agent(
        role="Research Analyst",
        goal=f"Research and summarize the topic: {topic}",
        backstory="You are an expert researcher who explains topics clearly.",
        verbose=True
    )

    task = Task(
        description=f"Research the topic '{topic}' and provide a concise summary.",
        agent=researcher,
        expected_output="A clear and well-structured summary."
    )

    crew = Crew(
        agents=[researcher],
        tasks=[task]
    )

    result = crew.kickoff()
    return result
