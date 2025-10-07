import React, { useState } from "react";
import { runAnomalyDetection } from "../services/api";

const AnomalyDetection = () => {
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);

  const handleDetect = async () => {
    setLoading(true);
    try {
      const res = await runAnomalyDetection();
      setResults(res);
    } catch (err) {
      console.error(err);
      alert("Error detecting anomalies");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Anomaly Detection</h2>
      <button
        onClick={handleDetect}
        disabled={loading}
        className="bg-blue-600 text-white px-4 py-2 rounded"
      >
        {loading ? "Running..." : "Run Detection"}
      </button>

      {results && (
        <div className="mt-4 bg-gray-100 p-4 rounded text-sm overflow-auto">
          <pre>{JSON.stringify(results, null, 2)}</pre>
        </div>
      )}
    </div>
  );
};

export default AnomalyDetection;
