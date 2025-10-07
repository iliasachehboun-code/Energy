import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import json
import os
from datetime import datetime

class ReportingTools:
    """
    Tools for generating reports and visualizations for the Kemiwatt Microgrid module.
    Includes functions for analytics summaries, chart generation, and file exports.
    """

    def summarize_performance(self, energy_df: pd.DataFrame, anomalies_df: pd.DataFrame, optimization_df: pd.DataFrame) -> dict:
        """Aggregate key performance metrics across system data."""
        summary = {
            "total_records": len(energy_df),
            "avg_power": round(energy_df["power"].mean(), 2) if "power" in energy_df else 0,
            "avg_voltage": round(energy_df["voltage"].mean(), 2) if "voltage" in energy_df else 0,
            "avg_temperature": round(energy_df["temperature"].mean(), 2) if "temperature" in energy_df else 0,
            "total_anomalies": len(anomalies_df),
            "critical_anomalies": len(anomalies_df[anomalies_df["severity"] == "critical"]) if "severity" in anomalies_df else 0,
            "optimization_runs": len(optimization_df),
            "best_strategy": optimization_df.iloc[0]["strategy_name"] if not optimization_df.empty else "N/A",
            "best_gain_%": optimization_df.iloc[0]["predicted_gain_percent"] if not optimization_df.empty else 0,
        }
        return summary

    def generate_charts(self, energy_df: pd.DataFrame, anomalies_df: pd.DataFrame, output_dir="Reports/Charts"):
        """Create visualizations for energy and anomaly data."""
        os.makedirs(output_dir, exist_ok=True)

        # 1. Power Trend
        if "timestamp" in energy_df and "power" in energy_df:
            plt.figure(figsize=(10, 4))
            sns.lineplot(x="timestamp", y="power", data=energy_df)
            plt.title("Power Trend Over Time")
            plt.savefig(f"{output_dir}/power_trend.png")
            plt.close()

        # 2. Anomaly Severity Distribution
        if "severity" in anomalies_df:
            plt.figure(figsize=(6, 4))
            sns.countplot(x="severity", data=anomalies_df, palette="Reds")
            plt.title("Anomaly Severity Distribution")
            plt.savefig(f"{output_dir}/anomaly_severity.png")
            plt.close()

        # 3. Voltage vs. Temperature Correlation
        if "voltage" in energy_df and "temperature" in energy_df:
            plt.figure(figsize=(6, 4))
            sns.scatterplot(x="voltage", y="temperature", data=energy_df)
            plt.title("Voltage vs Temperature Correlation")
            plt.savefig(f"{output_dir}/voltage_temp_corr.png")
            plt.close()

        return {
            "charts": [
                "power_trend.png",
                "anomaly_severity.png",
                "voltage_temp_corr.png"
            ],
            "path": output_dir
        }

    def export_report(self, summary_dict: dict, charts_info: dict, output_dir="Reports"):
        """Save report summary to a JSON + Markdown file."""
        os.makedirs(output_dir, exist_ok=True)
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")

        json_path = f"{output_dir}/report_{timestamp}.json"
        md_path = f"{output_dir}/report_{timestamp}.md"

        with open(json_path, "w") as jf:
            json.dump(summary_dict, jf, indent=4)

        md_content = f"""
# 🔋 KEMIWATT Microgrid Performance Report
**Generated:** {timestamp}

## Key Metrics
- Average Power: {summary_dict.get("avg_power", 0)} W
- Average Voltage: {summary_dict.get("avg_voltage", 0)} V
- Average Temperature: {summary_dict.get("avg_temperature", 0)} °C
- Total Anomalies: {summary_dict.get("total_anomalies", 0)}
- Critical Anomalies: {summary_dict.get("critical_anomalies", 0)}
- Optimization Runs: {summary_dict.get("optimization_runs", 0)}
- Best Strategy: {summary_dict.get("best_strategy", "N/A")}
- Expected Gain: {summary_dict.get("best_gain_%", 0)}%

## Visuals
The following charts were generated:
{', '.join(charts_info['charts'])}

## Recommendations
Based on the last optimization run, consider adjusting inverter thresholds
and enabling battery balancing to improve autonomy and reduce losses.
"""
        with open(md_path, "w", encoding="utf-8") as mf:
            mf.write(md_content)

        return {"json_report": json_path, "markdown_report": md_path, "charts": charts_info}
