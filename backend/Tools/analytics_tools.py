import pandas as pd
import numpy as np
from datetime import datetime

class AnomalyDetectionTools:
    """
    Tools dedicated to anomaly detection in energy data streams.
    Includes statistical, rolling, and threshold-based methods.
    """

    def detect_anomalies(self, df: pd.DataFrame) -> pd.DataFrame:
        """Detect outliers and anomalies across voltage, current, and power."""
        anomalies = []

        for metric in ["voltage", "current", "power", "temperature"]:
            if metric not in df.columns:
                continue

            mean = df[metric].mean()
            std = df[metric].std()
            threshold = 3 * std  # z-score threshold

            outliers = df[np.abs(df[metric] - mean) > threshold]
            for _, row in outliers.iterrows():
                anomalies.append({
                    "timestamp": row.get("timestamp", datetime.utcnow()),
                    "metric": metric,
                    "value": row[metric],
                    "severity": self.classify_severity(abs(row[metric] - mean), std),
                    "description": f"Anomaly detected in {metric} — deviation of {round(abs(row[metric] - mean),2)} from mean."
                })
        return pd.DataFrame(anomalies)

    def classify_severity(self, deviation, std):
        """Classify severity level based on standard deviation distance."""
        if deviation > 4 * std:
            return "critical"
        elif deviation > 2 * std:
            return "medium"
        else:
            return "low"

    def summarize_anomalies(self, anomalies_df: pd.DataFrame) -> dict:
        """Summarize anomaly counts and distribution."""
        if anomalies_df.empty:
            return {"total": 0, "summary": "No anomalies detected."}
        summary = anomalies_df["severity"].value_counts().to_dict()
        return {
            "total": len(anomalies_df),
            "by_severity": summary,
            "by_metric": anomalies_df["metric"].value_counts().to_dict()
        }

    def export_to_json(self, anomalies_df: pd.DataFrame, output_dir="Reports"):
        """Save anomalies to JSON report."""
        os.makedirs(output_dir, exist_ok=True)
        filepath = f"{output_dir}/anomalies_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
        anomalies_df.to_json(filepath, orient="records", indent=2)
        return filepath
