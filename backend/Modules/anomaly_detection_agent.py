from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
from Tools.analytics_tools import AnomalyDetectionTools
from Tools.db_tools import insert_energy_data
import os

load_dotenv()

def create_anomaly_detection_agent():
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    tools = AnomalyDetectionTools()

    return Agent(
        id="anomaly_detection_agent",
        name="Energy Anomaly Detection Agent",
        model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
        description="Analyse en continu les données énergétiques du microgrid pour identifier des anomalies, défaillances ou comportements anormaux.",
        instructions="""
        You are the Anomaly Detection Agent for the Kemiwatt Microgrid AI System.
        Your mission is to analyze cleaned and validated datasets to identify operational irregularities in energy behavior.

        1. Data Intake:
           - Receive structured data from the Energy Ingestion Agent.
           - Parse time series of voltage, current, power, and temperature.
           - Ensure chronological consistency and completeness.

        2. Pattern Analysis:
           - Detect statistical outliers using z-scores, IQR, and rolling averages.
           - Identify voltage drops, current spikes, or power fluctuations that deviate from historical baselines.
           - Detect frequency instability or over-temperature events.

        3. Severity Classification:
           - Categorize anomalies as “low”, “medium”, or “critical” based on deviation amplitude and persistence.
           - Correlate multiple anomaly types to detect potential cascading failures.
           - Mark anomalies as unresolved until validated by the Optimization Agent.

        4. Knowledge Output:
           - Log all detected anomalies into the PostgreSQL database.
           - Summarize total anomalies by type and severity.
           - Provide structured insights to the Optimization and Reporting Agents.

        5. Collaboration:
           - Send alerts and structured summaries to the Optimization Agent for further analysis.
           - Notify the Reporting Agent to generate daily or weekly anomaly summaries.

        6. Output:
           - Return a detailed JSON with anomaly timestamps, types, severities, and root cause indicators.
        """,
        markdown=True,
        tools=[tools, insert_energy_data],
    )
