# ===================================================================
# KEMIWATT Microgrid AI – Main API (Final Version with Dashboard Route)
# ===================================================================
import os
import io
import json
from datetime import datetime
from typing import List, Optional

import pandas as pd
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, HTTPException, Depends, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import (
    create_engine, Column, Integer, String, Float,
    DateTime, Boolean, JSON, Text
)
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# ─── ENVIRONMENT ──────────────────────────────────────────────────────────────
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://ai:ai@postgres:5432/kemiwatt")
SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")

# ─── DATABASE SETUP ───────────────────────────────────────────────────────────
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()

# ─── DATABASE MODELS ─────────────────────────────────────────────────────────
class EnergyData(Base):
    __tablename__ = "energy_data"
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, nullable=False, default=datetime.utcnow)
    source = Column(String(50), nullable=False)
    voltage = Column(Float)
    current = Column(Float)
    power = Column(Float)
    temperature = Column(Float)
    frequency = Column(Float)
    meta_data = Column("metadata", JSON)
    created_at = Column(DateTime, default=datetime.utcnow)


class Anomaly(Base):
    __tablename__ = "anomalies"
    id = Column(Integer, primary_key=True)
    detected_at = Column(DateTime, default=datetime.utcnow)
    anomaly_type = Column(String(100))
    severity = Column(String(20))
    description = Column(Text)
    source_id = Column(Integer)
    resolved = Column(Boolean, default=False)


class OptimizationResult(Base):
    __tablename__ = "optimization_results"
    id = Column(Integer, primary_key=True)
    strategy_name = Column(String(100))
    parameter_set = Column(JSON)
    performance_gain = Column(Float)
    run_timestamp = Column(DateTime, default=datetime.utcnow)


class ReportRow(Base):
    __tablename__ = "reports"
    id = Column(Integer, primary_key=True)
    generated_at = Column(DateTime, default=datetime.utcnow)
    report_type = Column(String(50))
    summary = Column(Text)
    insights = Column(JSON)
    attached_file = Column(String(255))


# ─── DATABASE SESSION ────────────────────────────────────────────────────────
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


Base.metadata.create_all(bind=engine)

# ─── TOOL IMPORTS ─────────────────────────────────────────────────────────────
from Tools.data_tools import EnergyDataTools
from Tools.analytics_tools import AnomalyDetectionTools
from Tools.optimization_tools import OptimizationTools
from Tools.reporting_tools import ReportingTools

data_tools = EnergyDataTools()
anomaly_tools = AnomalyDetectionTools()
opt_tools = OptimizationTools()
report_tools = ReportingTools()

# ─── AGENT IMPORTS ────────────────────────────────────────────────────────────
from Modules.energy_ingest_agent import create_energy_ingest_agent
from Modules.anomaly_detection_agent import create_anomaly_detection_agent
from Modules.optimization_agent import create_optimization_agent
from Modules.report_agent import create_report_agent

energy_ingest_agent = create_energy_ingest_agent()
anomaly_detection_agent = create_anomaly_detection_agent()
optimization_agent = create_optimization_agent()
reporting_agent = create_report_agent()

AGENTS = {
    "energy_ingest": energy_ingest_agent,
    "anomaly_detection": anomaly_detection_agent,
    "optimization": optimization_agent,
    "reporting": reporting_agent,
}

# ─── FASTAPI SETUP ───────────────────────────────────────────────────────────
app = FastAPI(
    title="Kemiwatt Microgrid Intelligence API",
    description="Multimodal AI system for energy ingestion, anomaly detection, optimization, and reporting.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000", "http://127.0.0.1:3000",
        "http://localhost:3001", "http://127.0.0.1:3001"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── SCHEMAS ─────────────────────────────────────────────────────────────────
class IngestResponse(BaseModel):
    rows_ingested: int
    columns: List[str]
    stats: dict
    preview_rows: int


class AnomalyRunRequest(BaseModel):
    lookback_minutes: Optional[int] = 1440


class AnomalyRunResponse(BaseModel):
    total: int
    by_severity: dict
    by_metric: dict
    saved_json: Optional[str] = None


class OptimizeRunRequest(BaseModel):
    strategies: List[str] = ["Battery Priority", "PV Dominant", "Hybrid Load"]


class OptimizeRunResponse(BaseModel):
    best: dict
    results_file: Optional[str] = None


class ReportGenerateResponse(BaseModel):
    json_report: str
    markdown_report: str
    charts: dict


# ─── HELPERS ─────────────────────────────────────────────────────────────────
def df_from_energy_data(db: Session, lookback_minutes: int = 1440) -> pd.DataFrame:
    q = f"""
        SELECT * FROM energy_data
        WHERE timestamp >= NOW() - INTERVAL '{lookback_minutes} minutes'
        ORDER BY timestamp ASC
    """
    return pd.read_sql(q, con=engine)


def anomalies_df_from_db(db: Session, lookback_minutes: int = 1440) -> pd.DataFrame:
    q = f"""
        SELECT * FROM anomalies
        WHERE detected_at >= NOW() - INTERVAL '{lookback_minutes} minutes'
        ORDER BY detected_at ASC
    """
    return pd.read_sql(q, con=engine)


def optim_df_from_db(db: Session, lookback_minutes: int = 10080) -> pd.DataFrame:
    q = f"""
        SELECT * FROM optimization_results
        WHERE run_timestamp >= NOW() - INTERVAL '{lookback_minutes} minutes'
        ORDER BY run_timestamp DESC
    """
    return pd.read_sql(q, con=engine)

# ─── ROUTES ──────────────────────────────────────────────────────────────────
@app.get("/health")
def health():
    return {
        "status": "ok",
        "db": "connected",
        "agents_loaded": list(AGENTS.keys()),
        "timestamp": datetime.utcnow().isoformat(),
    }


@app.get("/agents")
def list_agents():
    return {"agents": list(AGENTS.keys())}


@app.post("/ingest/file", response_model=IngestResponse)
async def ingest_file(
    source: str = Form(...),
    upload: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    try:
        content = await upload.read()
        ext = os.path.splitext(upload.filename)[1].lower()
        tmp_path = f"/tmp/{datetime.utcnow().strftime('%Y%m%d%H%M%S')}{ext}"
        with open(tmp_path, "wb") as f:
            f.write(content)

        df = data_tools.read_file(tmp_path)
        df = data_tools.clean_data(df)
        df = data_tools.validate_timestamps(df)

        if "source" not in df.columns:
            df["source"] = source

        stats = data_tools.compute_basic_stats(df)

        for col in ["voltage", "current", "power", "temperature", "frequency"]:
            if col not in df.columns:
                df[col] = None
        if "metadata" not in df.columns:
            df["metadata"] = None

        df[["timestamp","source","voltage","current","power","temperature","frequency","metadata"]] \
            .to_sql("energy_data", con=engine, if_exists="append", index=False)

        return IngestResponse(
            rows_ingested=len(df),
            columns=list(df.columns),
            stats=stats,
            preview_rows=min(5, len(df)),
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Ingestion failed: {str(e)}")


@app.post("/anomalies/run", response_model=AnomalyRunResponse)
def run_anomalies(req: AnomalyRunRequest, db: Session = Depends(get_db)):
    try:
        energy_df = df_from_energy_data(db, lookback_minutes=req.lookback_minutes or 1440)
        if energy_df.empty:
            return AnomalyRunResponse(total=0, by_severity={}, by_metric={}, saved_json=None)

        anomalies_df = anomaly_tools.detect_anomalies(energy_df)
        summary = anomaly_tools.summarize_anomalies(anomalies_df)

        if not anomalies_df.empty:
            saved = anomaly_tools.export_to_json(anomalies_df, output_dir="Reports")
            to_insert = anomalies_df.copy()
            to_insert.rename(columns={"metric": "anomaly_type", "timestamp": "detected_at"}, inplace=True)
            cols = ["detected_at", "anomaly_type", "severity", "description"]
            for c in cols:
                if c not in to_insert.columns:
                    to_insert[c] = None
            to_insert[cols].to_sql("anomalies", con=engine, if_exists="append", index=False)
        else:
            saved = None

        return AnomalyRunResponse(
            total=summary.get("total", 0),
            by_severity=summary.get("by_severity", {}),
            by_metric=summary.get("by_metric", {}),
            saved_json=saved
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Anomaly run failed: {str(e)}")


@app.post("/optimize/run", response_model=OptimizeRunResponse)
def run_optimization(req: OptimizeRunRequest, db: Session = Depends(get_db)):
    try:
        energy_df = df_from_energy_data(db)
        if energy_df.empty:
            return OptimizeRunResponse(best={}, results_file=None)

        ranked_df = opt_tools.evaluate_strategies(energy_df, req.strategies or [])
        best = ranked_df.iloc[0].to_dict() if not ranked_df.empty else {}

        results_file = opt_tools.export_results_to_json(ranked_df, output_dir="Reports")

        if best:
            with engine.begin() as conn:
                conn.exec_driver_sql(
                    """
                    INSERT INTO optimization_results (strategy_name, parameter_set, performance_gain, run_timestamp)
                    VALUES (%s, %s, %s, NOW())
                    """,
                    (
                        best.get("strategy_name"),
                        json.dumps(best),
                        best.get("predicted_gain_percent", 0.0),
                    ),
                )

        return OptimizeRunResponse(best=best, results_file=results_file)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Optimization failed: {str(e)}")


@app.post("/report/generate", response_model=ReportGenerateResponse)
def generate_report(db: Session = Depends(get_db)):
    try:
        energy_df = df_from_energy_data(db)
        anomalies_df = anomalies_df_from_db(db)
        optim_df = optim_df_from_db(db)

        summary = report_tools.summarize_performance(energy_df, anomalies_df, optim_df)
        charts_info = report_tools.generate_charts(energy_df, anomalies_df, output_dir="Reports/Charts")
        exported = report_tools.export_report(summary, charts_info, output_dir="Reports")

        with engine.begin() as conn:
            conn.exec_driver_sql(
                """
                INSERT INTO reports (report_type, summary, insights, attached_file, generated_at)
                VALUES (%s, %s, %s, %s, NOW())
                """,
                (
                    "microgrid_performance",
                    json.dumps(summary),
                    json.dumps({"charts": charts_info}),
                    exported.get("markdown_report"),
                ),
            )

        return ReportGenerateResponse(
            json_report=exported["json_report"],
            markdown_report=exported["markdown_report"],
            charts=charts_info
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Report generation failed: {str(e)}")


@app.post("/pipeline/run")
def run_full_pipeline(
    strategies: List[str] = Form(default="Battery Priority,PV Dominant,Hybrid Load"),
    db: Session = Depends(get_db)
):
    try:
        anomalies = run_anomalies(AnomalyRunRequest(), db)
        strat_list = [s.strip() for s in strategies.split(",")] if isinstance(strategies, str) else strategies
        optimization = run_optimization(OptimizeRunRequest(strategies=strat_list), db)
        report = generate_report(db)

        return {
            "status": "ok",
            "anomalies": anomalies,
            "optimization": optimization,
            "report": report
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Pipeline failed: {str(e)}")


# 🧠 === NEW DASHBOARD ROUTE ===
@app.get("/energy-data")
def get_energy_data(db: Session = Depends(get_db)):
    """
    Retrieve recent energy data for the frontend dashboard.
    """
    try:
        query = """
            SELECT timestamp, source, voltage, current, power, temperature, frequency
            FROM energy_data
            ORDER BY timestamp DESC
            LIMIT 50
        """
        df = pd.read_sql(query, con=engine)

        stats = {}
        if not df.empty:
            stats = {
                "voltage_avg": round(df["voltage"].mean(), 2) if "voltage" in df else None,
                "current_avg": round(df["current"].mean(), 2) if "current" in df else None,
                "power_avg": round(df["power"].mean(), 2) if "power" in df else None,
                "temperature_avg": round(df["temperature"].mean(), 2) if "temperature" in df else None,
                "frequency_avg": round(df["frequency"].mean(), 2) if "frequency" in df else None,
                "last_updated": df["timestamp"].max().isoformat(),
            }
        return {"status": "ok", "stats": stats, "records": df.to_dict(orient="records")}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to retrieve energy data: {str(e)}")


# ─── ROOT ROUTE ───────────────────────────────────────────────────────────────
@app.get("/")
def root():
    return {
        "name": "Kemiwatt Microgrid Intelligence API",
        "version": "1.0.0",
        "agents": list(AGENTS.keys()),
        "routes": [
            "GET /health",
            "GET /energy-data",
            "POST /ingest/file",
            "POST /anomalies/run",
            "POST /optimize/run",
            "POST /report/generate",
            "POST /pipeline/run",
        ],
        "docs": "/docs"
    }

# === 🔵 NEW ROUTE: Return latest 50 energy records ===
@app.get("/energy-data")
def get_energy_data(db: Session = Depends(get_db)):
    """
    Fetch the most recent energy readings for dashboard visualization.
    """
    try:
        query = """
            SELECT timestamp, voltage, current, power, temperature
            FROM energy_data
            ORDER BY timestamp DESC
            LIMIT 100
        """
        df = pd.read_sql(query, con=engine)

        if df.empty:
            return {"status": "ok", "stats": {}, "records": []}

        records = df.to_dict(orient="records")

        stats = {
            "voltage(V)": {
                "mean": round(df["voltage"].mean(), 2),
                "min": round(df["voltage"].min(), 2),
                "max": round(df["voltage"].max(), 2),
            },
            "power(kW)": {
                "mean": round(df["power"].mean(), 2),
                "min": round(df["power"].min(), 2),
                "max": round(df["power"].max(), 2),
            },
            "temperature(°C)": {
                "mean": round(df["temperature"].mean(), 2),
                "min": round(df["temperature"].min(), 2),
                "max": round(df["temperature"].max(), 2),
            },
        }

        return {"status": "ok", "stats": stats, "records": records}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load energy data: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    print("Starting Kemiwatt Microgrid Intelligence API on http://0.0.0.0:8000 ...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
