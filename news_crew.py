import os
from datetime import datetime
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool


# Load API keys and model settings from .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
MODEL = os.getenv("MODEL", "gpt-4o-mini")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing from your .env file.")

if not SERPER_API_KEY:
    raise ValueError("SERPER_API_KEY is missing from your .env file.")

# Use the current date in India for date-aware news research.
TODAY = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%B %d, %Y")


# TOOL: Only the Researcher receives this web-search tool.
search_tool = SerperDevTool()


# AGENT 1: RESEARCHER
researcher = Agent(
    role="Technology News Researcher",
    goal=(
        f"Find the 3 most important and genuinely recent technology "
        f"news stories available as of {TODAY}. Verify publication dates "
        "and avoid outdated or historical articles."
    ),
    backstory=(
        "You are an experienced technology news researcher who follows "
        "Artificial Intelligence, Generative AI, technology companies, "
        "cybersecurity, software and emerging innovations. You check "
        "publication dates carefully, distinguish new reporting from "
        "old articles that have recently appeared in search results, "
        "and provide factual summaries with sources."
    ),
    tools=[search_tool],
    llm=MODEL,
    verbose=True
)


# AGENT 2: WRITER
# The Writer intentionally has no tools and cannot search the web.
writer = Agent(
    role="Technology Newsletter Writer",
    goal=(
        "Turn the Researcher's verified findings into a clear, engaging "
        "technology newsletter containing exactly 5 lines."
    ),
    backstory=(
        "You are a professional technology newsletter writer. You make "
        "complex technology developments easy to understand. You use "
        "only the research supplied to you and never conduct independent "
        "web searches or invent missing facts."
    ),
    llm=MODEL,
    verbose=True
)


# TASK 1: RESEARCH
find = Task(
    description=(
        f"Today is {TODAY} in the Asia/Kolkata time zone. "
        "Search the web for the top 3 latest technology news stories "
        "available as of today. Prioritize stories published today or "
        "within the last 24 hours. If there are not 3 sufficiently "
        "reliable stories in that period, expand the search to the last "
        "7 days and clearly report each story's actual publication date. "
        "Focus on AI, Generative AI, technology companies, cybersecurity "
        "and innovation. For each story, verify the publication date "
        "shown by the source, provide the headline, publisher/source, "
        "publication date, article URL and a concise factual summary. "
        "Do not present an old article as new just because it appears "
        "in search results. Exclude articles from previous years and "
        "exclude results whose publication date cannot be verified. "
        "If fewer than 3 recent stories can be verified, say so rather "
        "than filling the list with outdated news."
    ),
    expected_output=(
        "A research brief containing up to 3 distinct, recent technology "
        "news stories. Each story must include its headline, publisher, "
        "verified publication date, article URL and a short factual "
        "summary. Clearly state if fewer than 3 qualifying stories "
        "were found. Do not include outdated or historical articles."
    ),
    agent=researcher
)


# TASK 2: NEWSLETTER
write = Task(
    description=(
        "Use only the Researcher's task output provided as context. "
        "Do not search the web or add facts that are not in the research. "
        "Create a concise and engaging technology newsletter. "
        "Use the three strongest verified stories where available. "
        "If fewer than three qualifying stories were found, do not "
        "invent stories; use the available findings and explain the "
        "limitation within the five-line format."
    ),
    expected_output=(
        "A newsletter with EXACTLY 5 non-empty lines and no extra "
        "introduction or conclusion. Line 1: a catchy newsletter title. "
        "Lines 2, 3 and 4: three numbered news items, one per line, "
        "based only on the research. Line 5: one concise overall "
        "takeaway explaining why the developments matter. Do not add "
        "blank lines, bullets beyond the numbering, or extra text."
    ),
    agent=writer,
    context=[find]
)


# CREATE THE CREW
crew = Crew(
    agents=[researcher, writer],
    tasks=[find, write],
    process=Process.sequential,
    verbose=True
)


# EXECUTE THE CREW
if __name__ == "__main__":
    print(f"Starting Tech Newsletter Crew | Date: {TODAY}\n")
    result = crew.kickoff()

    print("\n========== FINAL TECH NEWSLETTER ==========\n")
    print(result)
