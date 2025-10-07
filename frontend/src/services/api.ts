const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export const fetchEnergyData = async () => {
  const response = await fetch(`${API_URL}/api/data`);
  if (!response.ok) throw new Error("Failed to fetch energy data");
  return await response.json();
};
