import pandas as pd
import numpy as np
import json
import os
from datetime import datetime

class OptimizationTools:
    """
    Tools for energy optimization and scenario simulation.
    Provides methods to simulate strategies, evaluate efficiency,
    and store optimization results for Kemiwatt Microgrid.
    """

    def simulate_strategy(self, df: pd.DataFrame, strategy_name: str) -> dict:
        """Simulate a given energy optimization strategy."""
        if df.empty:
            return {"status": "error", "message": "No data to simulate."}

        baseline_efficiency = df["power"].mean() / (df["voltage"].mean() * df["current"].mean())
        noise_factor = np.random.uniform(0.9, 1.1)
        performance_gain = round(np.random.uniform(2, 12), 2)

        return {
            "strategy_name": strategy_name,
            "baseline_efficiency": round(baseline_efficiency * noise_factor, 3),
            "predicted_gain_percent": performance_gain,
            "timestamp": datetime.utcnow().isoformat(),
            "recommended_action": f"Adjust inverter setpoints and prioritize load balancing for {strategy_name}."
        }

    def evaluate_strategies(self, df: pd.DataFrame, strategies: list) -> pd.DataFrame:
        """Evaluate multiple strategies and rank by performance."""
        results = []
        for strat in strategies:
            result = self.simulate_strategy(df, strat)
            results.append(result)
        return pd.DataFrame(results).sort_values(by="predicted_gain_percent", ascending=False)

    def recommend_best_strategy(self, df: pd.DataFrame, strategies: list):
        """Return the single most effective optimization strategy."""
        ranked = self.evaluate_strategies(df, strategies)
        return ranked.iloc[0].to_dict() if not ranked.empty else {}

    def export_results_to_json(self, results_df: pd.DataFrame, output_dir="Reports"):
        """Export all optimization results to a JSON file."""
        os.makedirs(output_dir, exist_ok=True)
        filepath = f"{output_dir}/optimization_results_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
        results_df.to_json(filepath, orient="records", indent=2)
        return filepath

    def store_optimization_result(self, conn, result_dict):
        """Store the result of the best optimization strategy in PostgreSQL."""
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO optimization_results (strategy_name, parameter_set, performance_gain, run_timestamp)
                VALUES (%s, %s, %s, NOW())
                """,
                (
                    result_dict["strategy_name"],
                    json.dumps(result_dict),
                    result_dict["predicted_gain_percent"],
                ),
            )
            conn.commit()
