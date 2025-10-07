import pandas as pd
import numpy as np
import os
from datetime import datetime

class EnergyDataTools:
    """
    Tools dedicated to handling raw energy data ingestion, cleaning, and transformation.
    Used by the EnergyIngestAgent to process multimodal inputs (CSV, Excel, JSON).
    """

    def read_file(self, file_path: str) -> pd.DataFrame:
        """Read CSV, XLSX, or JSON file depending on the extension."""
        ext = os.path.splitext(file_path)[1].lower()
        if ext == ".csv":
            df = pd.read_csv(file_path)
        elif ext in [".xls", ".xlsx"]:
            df = pd.read_excel(file_path)
        elif ext == ".json":
            df = pd.read_json(file_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}")
        return df

    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and normalize numeric columns."""
        df = df.dropna(how="all")
        df = df.fillna(method="ffill").fillna(method="bfill")
        df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

        # Normalize measurement units if found
        if "power" in df.columns:
            df["power"] = df["power"].apply(lambda x: x * 1000 if x < 10 else x)  # Convert kW to W if small
        if "temperature" in df.columns:
            df["temperature"] = df["temperature"].apply(lambda x: (x - 32) * 5/9 if x > 80 else x)  # °F to °C
        return df

    def validate_timestamps(self, df: pd.DataFrame) -> pd.DataFrame:
        """Ensure timestamps are consistent and ordered."""
        if "timestamp" not in df.columns:
            raise ValueError("Missing timestamp column in dataset.")
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        df = df.dropna(subset=["timestamp"])
        df = df.sort_values("timestamp")
        return df

    def compute_basic_stats(self, df: pd.DataFrame) -> dict:
        """Compute key descriptive statistics."""
        stats = {}
        for col in df.select_dtypes(include=[np.number]).columns:
            stats[col] = {
                "mean": round(df[col].mean(), 2),
                "min": round(df[col].min(), 2),
                "max": round(df[col].max(), 2),
                "std": round(df[col].std(), 2),
            }
        return stats

    def prepare_payload(self, df: pd.DataFrame) -> dict:
        """Prepare dataset for insertion into PostgreSQL."""
        data = df.to_dict(orient="records")
        return {
            "rows_ingested": len(data),
            "columns": list(df.columns),
            "data": data,
            "ingested_at": datetime.utcnow().isoformat(),
        }
