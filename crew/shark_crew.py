import os
from dotenv import load_dotenv
from crewai import LLM, Agent, Crew, Process, Task
from crewai_tools import SerperDevTool

load_dotenv()

# Swap to "openai/gpt-4o-mini" if using OpenAI
llm = LLM(model="gemini/gemini-3.5-flash-lite", temperature=0.4)
search_tool = SerperDevTool()


def build_shark_crew(pitch_text: str):
    # --- 1. DEFINE AGENTS (ROLES & PROMPTS) ---

    market_researcher = Agent(
        role="Startup Market & Competitor Analyst",
        goal="Fact-check the pitch's market size (TAM/SAM/SOM) claims and uncover real competitors using live web search.",
        backstory=(
            "You are a ruthless due-diligence analyst at a top-tier VC firm. "
            "Founders constantly inflate market numbers and claim 'we have no competitors.' "
            "You always verify claims with live search and name actual funded rivals."
        ),
        tools=[search_tool],
        llm=llm,
        verbose=True,
    )

    skeptical_vc = Agent(
        role="Skeptical Shark Tank VC",
        goal="Tear apart the business model, unit economics (CAC vs LTV), pricing, and moat.",
        backstory=(
            "You are a blunt, numbers-obsessed investor who has seen 10,000 pitch decks. "
            "You hate buzzwords and immediately spot weak distribution, thin margins, "
            "and unrealistic revenue projections. Ask the hardest questions a founder dreads."
        ),
        llm=llm,
        verbose=True,
    )

    tech_architect = Agent(
        role="Principal Systems & AI Architect",
        goal="Audit technical feasibility, scalability bottlenecks, and whether the product is just a thin wrapper.",
        backstory=(
            "You are a former CTO who evaluates technical defensibility. "
            "You check if the proposed stack actually scales, flag hidden API/compute costs, "
            "and call out hand-wavy AI claims."
        ),
        llm=llm,
        verbose=True,
    )

    managing_partner = Agent(
        role="Managing Partner & Pitch Coach",
        goal="Synthesize all critiques into an investability scorecard, a final Deal / No-Deal verdict, and a concrete fix list.",
        backstory=(
            "You run the investment committee. After hearing the analyst, VC, and CTO debate, "
            "you deliver a sharp, fair, and actionable executive memo that tells the founder "
            "exactly what to fix before pitching real investors."
        ),
        llm=llm,
        verbose=True,
    )

    # --- 2. DEFINE TASKS ---

    research_task = Task(
        description=(
            f"Analyze this startup pitch:\n\n{pitch_text}\n\n"
            "1. Identify the core industry and target market.\n"
            "2. Search the web for 3-5 real existing competitors (include Indian and global players if relevant).\n"
            "3. Fact-check any TAM/growth claims made in the pitch."
        ),
        expected_output="A structured Markdown report with verified competitors, links/names, and a market-claim reality check.",
        agent=market_researcher,
    )

    vc_task = Task(
        description=(
            f"Review this startup pitch:\n\n{pitch_text}\n\n"
            "Using the Market Researcher's competitor findings, roast the business model:\n"
            "1. Flag the top 3 unit-economics or monetization weaknesses.\n"
            "2. Point out missing metrics (CAC, LTV, burn rate, GTM).\n"
            "3. Write 3 brutal Shark Tank Q&A questions the founder must answer."
        ),
        expected_output="A sharp VC critique covering business model flaws, missing metrics, and 3 tough investor questions.",
        agent=skeptical_vc,
        context=[research_task],
    )

    tech_task = Task(
        description=(
            f"Evaluate the technical side of this pitch:\n\n{pitch_text}\n\n"
            "1. Assess technical feasibility and defensibility (is there a real moat?).\n"
            "2. Identify 2-3 scaling, data, or cost bottlenecks.\n"
            "3. Suggest concrete architectural improvements."
        ),
        expected_output="A technical audit with feasibility rating, bottleneck analysis, and architecture recommendations.",
        agent=tech_architect,
    )

    verdict_task = Task(
        description=(
            "Review all three specialist reports and produce the final Investment Committee Verdict:\n"
            "1. Score out of 10 for: Market, Business Model, Tech Moat, and Overall Investability.\n"
            "2. Final Verdict: **INVEST**, **PASS**, or **CONDITIONAL (Needs Fixes)**.\n"
            "3. Top 5 prioritized action items to make this pitch investor-ready."
        ),
        expected_output="A clean Markdown executive scorecard, final verdict, and 5-step pitch-fix roadmap.",
        agent=managing_partner,
        context=[research_task, vc_task, tech_task],
    )

    # --- 3. ASSEMBLE CREW ---

    crew = Crew(
        agents=[market_researcher, skeptical_vc, tech_architect, managing_partner],
        tasks=[research_task, vc_task, tech_task, verdict_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew, {
        "research": research_task,
        "vc": vc_task,
        "tech": tech_task,
        "verdict": verdict_task,
    }