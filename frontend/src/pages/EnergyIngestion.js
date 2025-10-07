import React, { useState } from "react";
import { ingestEnergyFile } from "../services/api";

const EnergyIngestion = () => {
  const [file, setFile] = useState(null);
  const [response, setResponse] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) return alert("Please upload a CSV or JSON file.");
    const result = await ingestEnergyFile(file);
    setResponse(JSON.stringify(result, null, 2));
  };

  return (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Energy Ingestion</h2>
      <form onSubmit={handleSubmit} className="space-y-4">
        <input
          type="file"
          accept=".csv,.json"
          onChange={(e) => setFile(e.target.files[0])}
          className="border p-2 rounded"
        />
        <button
          type="submit"
          className="bg-green-600 text-white px-4 py-2 rounded"
        >
          Upload & Process
        </button>
      </form>

      {response && (
        <pre className="mt-4 bg-gray-100 p-4 rounded text-sm overflow-auto">
          {response}
        </pre>
      )}
    </div>
  );
};

export default EnergyIngestion;
