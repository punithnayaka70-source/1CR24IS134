import os
import requests
import streamlit as st
from crewai import Agent, Task, Crew, Process, LLM

os.environ["OTEL_SDK_DISABLED"] = "true"

OLLAMA_URL = "http://localhost:11434"
MODEL_NAME = "llama3.2"


def check_ollama():
    """Check that Ollama is running and the model is installed."""
    try:
        r = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5)
        r.raise_for_status()
        models = [m["name"] for m in r.json().get("models", [])]
        if not any(MODEL_NAME in m for m in models):
            return False, f"Model '{MODEL_NAME}' not found. Run: ollama pull {MODEL_NAME}"
        return True, "OK"
    except requests.exceptions.ConnectionError:
        return False, "Cannot connect to Ollama. Start it with: ollama serve"
    except Exception as e:
        return False, f"Ollama check failed: {e}"


def build_crew(topic: str) -> Crew:
    llm = LLM(model=f"ollama/{MODEL_NAME}", base_url=OLLAMA_URL, temperature=0.3)

    researcher = Agent(
        role="Senior Research Analyst",
        goal=f"Prepare an accurate, well-organised evidence brief on: {topic}",
        backstory=("You are a meticulous analyst who gathers key facts, definitions, "
                   "examples and context, and clearly separates established facts "
                   "from uncertain claims."),
        llm=llm, verbose=True, allow_delegation=False,
    )

    writer = Agent(
        role="Technical Report Writer",
        goal="Turn the research brief into a clear, structured report",
        backstory=("You are an experienced writer who converts raw research into "
                   "readable reports with logical flow, using only the evidence provided."),
        llm=llm, verbose=True, allow_delegation=False,
    )

    reviewer = Agent(
        role="Quality Reviewer and Editor",
        goal=("Check the report for clarity, completeness, evidence usage and "
              "unsupported claims, then deliver a refined final version"),
        backstory=("You are a strict editor and fact-checker. You flag or remove claims "
                   "not supported by the research brief and improve clarity."),
        llm=llm, verbose=True, allow_delegation=False,
    )

    research_task = Task(
        description=(f"Research the topic: '{topic}'. Produce an evidence brief with: "
                     "key concepts, important facts, examples, advantages/limitations, "
                     "and open questions. Mark anything uncertain."),
        expected_output=("A bullet-point evidence brief with headings: Key Concepts, "
                         "Facts, Examples, Limitations, Uncertainties."),
        agent=researcher,
    )

    writing_task = Task(
        description=(f"Using the research brief, write a structured report on '{topic}'. "
                     "Include: Title, Introduction, Main Sections, Conclusion. "
                     "Do not add facts that are not in the brief."),
        expected_output="A structured Markdown report (Title, Introduction, body sections, Conclusion).",
        agent=writer,
        context=[research_task],
    )

    review_task = Task(
        description=("Review the report against the research brief for clarity, "
                     "completeness, evidence usage and unsupported claims. Fix issues "
                     "and return the refined final report."),
        expected_output=("The final refined report in Markdown, followed by a short "
                         "'## Reviewer Notes' section listing the changes made."),
        agent=reviewer,
        context=[research_task, writing_task],
    )

    return Crew(
        agents=[researcher, writer, reviewer],
        tasks=[research_task, writing_task, review_task],
        process=Process.sequential,
        verbose=True,
    )


# ---------------- Streamlit UI ----------------
st.set_page_config(page_title="CrewAI Report Generator", page_icon="📝")
st.title("📝 Researcher → Writer → Reviewer")
st.caption("Sequential multi-agent workflow using CrewAI + local Ollama")

topic = st.text_input("Enter a research topic:")

if st.button("Generate Report"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        ok, msg = check_ollama()
        if not ok:
            st.error(msg)
        else:
            try:
                with st.spinner("Agents are working... this can take a few minutes."):
                    result = build_crew(topic.strip()).kickoff()
                st.session_state["report"] = str(result)
                st.session_state["topic"] = topic.strip()
            except Exception as e:
                st.error(f"Something went wrong while running the crew: {e}")

if "report" in st.session_state:
    st.success("Report ready!")
    st.markdown(st.session_state["report"])
    st.download_button(
        "⬇️ Download report (.md)",
        data=st.session_state["report"],
        file_name=f"{st.session_state['topic'].replace(' ', '_')}_report.md",
        mime="text/markdown",
    )