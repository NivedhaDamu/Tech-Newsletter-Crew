# 📰 AI-Powered Tech Newsletter Generator using CrewAI

An AI-powered tech newsletter generator built using **CrewAI**, featuring a collaborative two-agent architecture. The system uses a Researcher Agent to discover the latest technology news and a Writer Agent to transform the research into a concise, five-line newsletter.

This project demonstrates how multiple AI agents can collaborate through a sequential workflow to automate information gathering and content generation.

## 🚀 Project Overview

The application consists of two specialized AI agents:

- **Researcher Agent:** Searches the web for the latest technology news using SerperDevTool and gathers relevant headlines, sources, publication dates, and summaries.
- **Writer Agent:** Uses the researcher's findings to create a concise and structured tech newsletter.

Both agents work sequentially, with the Writer receiving the Researcher's output as task context.

## 🏗️ Architecture

```text
                 START
                   |
                   ▼
          ┌─────────────────┐
          │ Researcher Agent│
          │                 │
          │ SerperDevTool   │
          │ Web Search      │
          └────────┬────────┘
                   |
                   ▼
          ┌─────────────────┐
          │ Research Task   │
          │                 │
          │ Latest 3 Tech   │
          │ News Stories    │
          └────────┬────────┘
                   |
                   ▼
          ┌─────────────────┐
          │  Writer Agent   │
          │                 │
          │ Research Context│
          │ Newsletter Draft│
          └────────┬────────┘
                   |
                   ▼
          ┌─────────────────┐
          │ Final Newsletter│
          │                 │
          │ Exactly 5 Lines │
          └────────┬────────┘
                   |
                   ▼
                  END
```

## 🧠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CrewAI | Multi-agent orchestration |
| OpenAI | Language model for agent reasoning and writing |
| SerperDevTool | Real-time web search |
| python-dotenv | Environment variable management |

## ⚙️ Key Features

- Two specialized AI agents with clearly defined roles.
- Web-based technology news research.
- Date-aware search instructions for recent news.
- Sequential agent execution using `Process.sequential`.
- Context sharing between Researcher and Writer.
- Automated newsletter generation in exactly five lines.
- Environment-based API key management.
- Verbose execution logs for tracking agent activity.

## 📂 Project Structure

```text
Tech-Newsletter-Crew/
│
├── news_crew.py       # Main CrewAI application
└── crewai/            # Automatically generated runtime data
    └── last_run       # Latest CrewAI run reference/data
```

**Note about the `crewai/` folder:**

CrewAI may automatically generate this folder during execution. The `last_run` file is associated with the latest crew execution and helps CrewAI track run-related information.

It is generated runtime data, not application source code. Therefore, the folder is excluded from GitHub using `.gitignore`.

## 🔑 Environment Configuration

Create a `.env` file in the project directory and configure the following variables:

```env
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
MODEL=gpt-4o-mini
```

**API requirements:**

- OpenAI API key: [OpenAI Platform](https://platform.openai.com/)
- Serper API key: [Serper](https://serper.dev/)

Never upload your actual API keys to GitHub.

## 📦 Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd Tech-Newsletter-Crew
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Configure environment variables

Create the `.env` file and add your OpenAI API key, Serper API key, and model configuration.

### 4. Run the application

```bash
python news_crew.py
```

## 🔄 Execution Workflow

1. The application loads API credentials from the `.env` file.
2. The Researcher Agent searches for recent technology news using SerperDevTool.
3. The research task gathers up to three relevant news stories.
4. The Writer Agent receives the research output through task context.
5. The Writer generates the final five-line newsletter.
6. CrewAI completes the sequential workflow and displays the result.

## 🎯 Learning Outcomes

Through this project, I explored:

- Building multi-agent systems using CrewAI.
- Defining agent roles, goals, and backstories.
- Integrating external search tools with AI agents.
- Creating tasks and passing context between agents.
- Implementing sequential agent orchestration.
- Managing API credentials securely.
- Understanding generated runtime artifacts and execution tracking.
---
