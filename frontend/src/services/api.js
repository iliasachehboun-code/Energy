import axios from "axios";

// === 🧠 BASE CONFIGURATION ===
const api = axios.create({
  baseURL: "http://127.0.0.1:8000", // must match backend
});

// === 🟢 ENERGY INGESTION ===
export const ingestEnergyFile = async (file, source = "kemiwatt_microgrid") => {
  const formData = new FormData();
  formData.append("upload", file);   // ✅ matches FastAPI param
  formData.append("source", source);

  const response = await api.post("/ingest/file", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return response.data;
};

// === 🟣 ANOMALY DETECTION ===
export const runAnomalyDetection = async (lookback_minutes = 1440) => {
  const response = await api.post("/anomalies/run", { lookback_minutes });
  return response.data;
};

// === 🔵 OPTIMIZATION ===
export const runOptimization = async (
  strategies = ["Battery Priority", "PV Dominant", "Hybrid Load"]
) => {
  const response = await api.post("/optimize/run", { strategies });
  return response.data;
};

// === 🟠 REPORT GENERATION ===
export const generateReport = async () => {
  const response = await api.post("/report/generate");
  return response.data;
};

// === 🧩 PIPELINE RUN ===
export const runFullPipeline = async (
  strategies = ["Battery Priority", "PV Dominant", "Hybrid Load"]
) => {
  const formData = new FormData();
  formData.append("strategies", strategies.join(","));
  const response = await api.post("/pipeline/run", formData);
  return response.data;
};

// === ⚡ FETCH ENERGY DATA (used on Dashboard) ===
// Works even if /energy-data endpoint is not yet implemented
export const fetchEnergyData = async () => {
  try {
    // Try to hit backend (if implemented later)
    const response = await api.get("/energy-data");
    return response.data;
  } catch (error) {
    console.warn("⚠️ Using fallback mock energy data:", error.message);
    // Temporary dummy data for dashboard testing
    return {
      voltage_avg: 230.4,
      current_avg: 15.2,
      power_avg: 3.4,
      frequency_avg: 50.0,
      last_updated: new Date().toISOString(),
    };
  }
};

// === 🧠 FETCH AGENTS ===
export const fetchAgents = async () => {
  const response = await api.get("/agents");
  return response.data;
};

// === 🩺 HEALTH CHECK ===
export const fetchHealth = async () => {
  const response = await api.get("/health");
  return response.data;
};

export default api;
