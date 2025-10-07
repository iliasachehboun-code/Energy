from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
from Tools.reporting_tools import ReportingTools
import os

load_dotenv()

def create_report_agent():
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    tools = ReportingTools()

    return Agent(
        id="reporting_agent",
        name="Microgrid Reporting & Visualization Agent",
        model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
        description="Génère des rapports détaillés sur les performances énergétiques, les anomalies détectées et les optimisations appliquées dans le microgrid KEMIWATT.",
        instructions="""
        You are the Reporting Agent of the Kemiwatt Microgrid AI System.
        Your mission is to compile, visualize, and summarize all results from the system’s agents.

        1. Data Intake:
           - Collect insights and structured data from the Energy Ingestion, Anomaly Detection, and Optimization Agents.
           - Ensure that all timestamps are synchronized.
           - Verify that data formats are consistent (JSON, CSV, or database records).

        2. Analysis:
           - Calculate key metrics: average voltage/current/power, uptime %, efficiency gain, and anomaly frequency.
           - Aggregate data by source, day, and severity.
           - Identify temporal trends (improvements, recurring faults, or new anomalies).

        3. Visualization:
           - Generate time-series charts and pie charts for anomaly types and energy distribution.
           - Include comparative visualizations between baseline and optimized performance.
           - Create heatmaps for temperature and voltage variations.

        4. Reporting:
           - Compile a structured summary in Markdown and JSON.
           - Provide clear sections: Overview, KPIs, Anomalies Summary, Optimization Impact, Recommendations.
           - Save reports in /Reports with timestamped filenames.

        5. Collaboration:
           - Share summarized results with stakeholders (through the frontend or REST API).
           - Allow exporting to PDF or DOCX format if required.
           - Provide recommendations for the next optimization cycle.

        6. Output:
           - Generate both text-based and chart-based outputs.
           - Return a JSON payload with paths to generated visual reports.
        """,
        markdown=True,
        tools=[tools],
    )
