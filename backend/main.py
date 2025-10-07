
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
    DateTime, Boolean, JSON, Text, text
)
from sqlalchemy.orm import declarative_base, sessionmaker, Session
app = FastAPI(title="Kemiwatt Microgrid Intelligence API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/ingest/file")
async def ingest_file(upload: UploadFile, source: str = Form("Manual Upload")):
    """
    Endpoint pour importer un fichier CSV/Excel et renvoyer un résumé.
    """
    try:
       
        content = await upload.read()

        if upload.filename.endswith(".csv"):
            df = pd.read_csv(io.BytesIO(content))
        elif upload.filename.endswith((".xlsx", ".xls")):
            df = pd.read_excel(io.BytesIO(content))
        else:
            return {"error": "Unsupported file format"}

        stats = df.describe(include="all").fillna("").to_dict()

        return {
            "source": source,
            "filename": upload.filename,
            "rows_ingested": len(df),
            "columns": list(df.columns),
            "preview_rows": min(5, len(df)),
            "stats": stats,
        }

    except Exception as e:
        return {"error": f"Failed to process file: {str(e)}"}


@app.get("/")
def root():
    return {"status": "Backend running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://ai:ai@kemiwatt_postgres:5432/kemiwatt")
SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()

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

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Kemiwatt Microgrid Intelligence API",
    description="AI-powered energy monitoring and analytics backend.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    """Check API and DB connection"""
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT NOW()")).fetchone()
        return {"status": "ok", "db": "connected", "time": str(result[0])}
    except Exception as e:
        return {"status": "error", "db_error": str(e)}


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
            "last_update": df["timestamp"].max().isoformat(),
        }

        return {"status": "ok", "stats": stats, "records": df.to_dict(orient="records")}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load energy data: {str(e)}")


@app.get("/api/data")
def mock_dashboard_data():
    """Mock endpoint used by frontend dashboard.tsx"""
    return {
        "production": 45.2,
        "consumption": 32.8,
        "batteryLevel": 78,
        "batteryStatus": "charging"
    }


@app.get("/")
def root():
    """Root route with overview"""
    return {
        "name": "Kemiwatt Microgrid Intelligence API",
        "version": "1.0.0",
        "routes": [
            "GET /health",
            "GET /energy-data",
            "GET /api/data"
        ],
        "docs": "/docs"
    }
if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Kemiwatt API on http://0.0.0.0:8000 ...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
