import { useState } from "react";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export default function AgentsControl() {
  const [logs, setLogs] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);

  const runAgent = async (endpoint: string, label: string) => {
    setLoading(true);
    setLogs((prev) => [...prev, `🚀 Running ${label}...`]);
    try {
      const res = await fetch(`${API_URL}/${endpoint}`, { method: "POST" });
      const data = await res.json();
      setLogs((prev) => [...prev, `✅ ${label} completed`, JSON.stringify(data, null, 2)]);
    } catch (e: any) {
      setLogs((prev) => [...prev, `❌ ${label} failed: ${e.message}`]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6 space-y-4">
      <h1 className="text-2xl font-semibold">🤖 Agents Control Center</h1>

      <div className="flex gap-3 flex-wrap">
        <button
          onClick={() => runAgent("anomalies/run", "Anomaly Detection Agent")}
          className="bg-blue-600 text-white px-4 py-2 rounded-md"
        >
          Run Anomaly Detection
        </button>

        <button
          onClick={() => runAgent("optimize/run", "Optimization Agent")}
          className="bg-green-600 text-white px-4 py-2 rounded-md"
        >
          Run Optimization
        </button>

        <button
          onClick={() => runAgent("report/generate", "Report Agent")}
          className="bg-purple-600 text-white px-4 py-2 rounded-md"
        >
          Generate Report
        </button>

        <button
          onClick={() => runAgent("pipeline/run", "Full AI Pipeline")}
          className="bg-orange-600 text-white px-4 py-2 rounded-md"
        >
          Run Full Pipeline
        </button>
      </div>

      <pre className="bg-muted p-4 rounded-lg text-sm overflow-auto max-h-96">
        {logs.join("\n")}
      </pre>
    </div>
  );
}
