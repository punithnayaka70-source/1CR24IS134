<<<<<<< HEAD
# CrewAI Researcher-Writer-Reviewer Workflow

**Name:** Punith
**USN:** 1CR24IS134
**Course / Level:1 CO4, L4

A Python application that uses **CrewAI** to run a sequential three-agent workflow (Researcher, Writer, Reviewer) powered by a **local Ollama model**, with a **Streamlit** interface.

---

## Problem Statement

Producing a reliable report involves several distinct activities: gathering information, organizing it into a readable document, and reviewing the result for quality. When a single AI assistant does all of this at once, responsibilities are unclear and errors can pass directly into the final answer.

This project splits the work across three specialised agents so each one has a clear role and the output is checked before it is returned.

---

## How It Works

```
User Topic
    |
    v
[Researcher Agent] --> Evidence Brief
    |
    v
[Writer Agent] ------> Structured Report (uses the brief)
    |
    v
[Reviewer Agent] ----> Refined Final Report (uses the brief + the report)
    |
    v
Markdown output + Download button
```

| Agent | Role | Task Output |
|---|---|---|
| Researcher | Senior Research Analyst | Evidence brief (Key Concepts, Facts, Examples, Limitations, Uncertainties) |
| Writer | Technical Report Writer | Structured Markdown report (Title, Introduction, Sections, Conclusion) |
| Reviewer | Quality Reviewer and Editor | Final refined report plus a "Reviewer Notes" section |

The crew runs with `Process.sequential`. The Researcher's output is passed to the Writer, and both earlier outputs are passed to the Reviewer through the task `context`.

---

## Features

- Accepts a research topic from the user
- Three separate agents with clear roles, goals and backstories
- A dedicated task and expected output for each agent
- Sequential execution using CrewAI
- Runs on a local Ollama model (no API key needed)
- Displays the final reviewed report in Markdown
- Streamlit interface with a report download button (`.md`)
- Graceful handling of empty topics and Ollama connection or model errors

---

## Tech Stack

- Python 3.10 to 3.12
- CrewAI
- Ollama (model: `llama3.2`)
- Streamlit
- Requests

---

## Prerequisites

1. **Python 3.10 to 3.12**
2. **Ollama** installed from [ollama.com](https://ollama.com)
3. A pulled model:
   ```bash
   ollama pull llama3.2
   ```

---

## Setup

```bash
# 1. Clone the repository
git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
cd YOUR-REPO-NAME

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Run the Application

Make sure Ollama is running (open the Ollama app, or run `ollama serve`), then:

```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

1. Enter a research topic, for example *"Applications of AI in Healthcare"*.
2. Click **Generate Report**.
3. Wait a few minutes while the three agents work.
4. Read the final report and click **Download report (.md)** to save it.

---

## Error Handling

| Situation | Behaviour |
|---|---|
| Empty topic | A warning asks the user to enter a topic |
| Ollama not running | An error says it cannot connect and how to start it |
| Model not installed | An error shows the `ollama pull` command to run |
| Failure while the crew runs | The error is shown in the UI instead of crashing the app |

---

## Project Structure

```
.
├── app.py              # CrewAI agents, tasks, crew and Streamlit UI
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── screenshots/        # Output screenshots
```

---

## Screenshots

### 1. Home page
![Home](screenshots/home.png)

### 2. Generated report with download button
![Report](screenshots/report.png)

### 3. Empty topic warning
![Warning](screenshots/empty_topic.png)

### 4. Ollama connection error
![Error](screenshots/connection_error.png)

### 5. Terminal showing the agents working
![Terminal](screenshots/terminal.png)

---

## Troubleshooting

- **Very slow output:** use a smaller model such as `llama3.2:1b` and update `MODEL_NAME` in `app.py`.
- **Asks for an OpenAI API key:** make sure every agent is created with `llm=llm`.
- **Install fails:** check that `python --version` shows 3.10 to 3.12.
- **Cannot connect to Ollama:** start the Ollama app or run `ollama serve`.

---

## Author

Punith (1CR24IS134)
=======

>>>>>>> a8b7437779a5f26c4398eb3a3afc1ad7245302df
