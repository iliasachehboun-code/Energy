import React, { useState } from "react";
import { runOptimization } from "../services/api";

const Optimization = () => {
  const [loading, setLoading] = useState(false);
  const [output, setOutput] = useState(null);

  const handleOptimize = async () => {
    setLoading(true);
    try {
      const result = await runOptimization();
      setOutput(result);
    } catch (err) {
      console.error(err);
      alert("Optimization failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Optimization</h2>
      <button
        onClick={handleOptimize}
        disabled={loading}
        className="bg-purple-600 text-white px-4 py-2 rounded"
      >
        {loading ? "Optimizing..." : "Run Optimization"}
      </button>

      {output && (
        <pre className="mt-4 bg-gray-100 p-4 rounded text-sm overflow-auto">
          {JSON.stringify(output, null, 2)}
        </pre>
      )}
    </div>
  );
};

export default Optimization;
