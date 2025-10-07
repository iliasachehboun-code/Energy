import React, { useEffect, useState } from "react";
import { fetchEnergyData } from "../services/api";
import { motion } from "framer-motion";
import { Zap } from "lucide-react";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer,
  Legend,
} from "recharts";

function Dashboard() {
  const [energyData, setEnergyData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadData = async () => {
      try {
        const response = await fetchEnergyData();
        if (response && response.records) {
          setEnergyData(response.records);
        }
      } catch (error) {
        console.error("Error fetching energy data:", error);
      } finally {
        setLoading(false);
      }
    };
    loadData();
  }, []);

  return (
    <div className="p-8 min-h-screen bg-gray-50">
      <h1 className="text-3xl font-bold mb-6 text-blue-700 flex items-center gap-2">
        ⚡ KEMIWATT Microgrid Dashboard
      </h1>

      {loading ? (
        // === 🔄 Animation de chargement ===
        <div className="flex flex-col items-center justify-center h-64">
          <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-blue-500 border-opacity-70 mb-4"></div>
          <p className="text-gray-500 font-medium">
            Loading real-time energy data...
          </p>
        </div>
      ) : energyData.length === 0 ? (
        // === ⚙️ Aucune donnée disponible ===
        <motion.div
          className="flex flex-col items-center justify-center h-64 text-gray-600"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.6 }}
        >
          <Zap size={48} className="text-yellow-500 mb-3" />
          <p className="text-xl font-semibold">
            No energy data available yet ⚙️
          </p>
          <p className="text-gray-500 mt-1">
            Try uploading new data from the Energy Ingestion page.
          </p>
        </motion.div>
      ) : (
        <>
          {/* === 🧾 Cartes de mesures === */}
          <div className="grid grid-cols-4 gap-4 mb-8">
            {["voltage", "current", "power", "temperature"].map((metric, i) => (
              <motion.div
                key={metric}
                className="bg-white p-6 rounded-2xl shadow-md hover:shadow-lg transition-all"
                whileHover={{ scale: 1.05 }}
                initial={{ opacity: 0, y: 30 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.4, delay: i * 0.1 }}
              >
                <p className="text-gray-500 uppercase text-sm font-semibold mb-1">
                  {metric}
                </p>
                <p className="text-3xl font-bold text-blue-600">
                  {(
                    energyData.reduce((acc, e) => acc + (e[metric] || 0), 0) /
                    energyData.length
                  ).toFixed(2)}
                </p>
                <p className="text-xs text-gray-400">average value</p>
              </motion.div>
            ))}
          </div>

          {/* === 📊 Graphique principal === */}
          <motion.div
            className="bg-white p-6 rounded-2xl shadow-md mb-6"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.6 }}
          >
            <h2 className="text-lg font-semibold mb-4 text-gray-700">
              Power & Voltage Trends
            </h2>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={energyData.slice(-20)}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="timestamp" tick={{ fontSize: 10 }} />
                <YAxis />
                <Tooltip />
                <Legend />
                <Line
                  type="monotone"
                  dataKey="power"
                  stroke="#3B82F6"
                  strokeWidth={2}
                  name="Power (kW)"
                />
                <Line
                  type="monotone"
                  dataKey="voltage"
                  stroke="#FACC15"
                  strokeWidth={2}
                  name="Voltage (V)"
                />
              </LineChart>
            </ResponsiveContainer>
          </motion.div>

          {/* === 🌡️ Température & courant === */}
          <motion.div
            className="bg-white p-6 rounded-2xl shadow-md"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.8 }}
          >
            <h2 className="text-lg font-semibold mb-4 text-gray-700">
              Current & Temperature Evolution
            </h2>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={energyData.slice(-20)}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="timestamp" tick={{ fontSize: 10 }} />
                <YAxis />
                <Tooltip />
                <Legend />
                <Line
                  type="monotone"
                  dataKey="current"
                  stroke="#10B981"
                  strokeWidth={2}
                  name="Current (A)"
                />
                <Line
                  type="monotone"
                  dataKey="temperature"
                  stroke="#EF4444"
                  strokeWidth={2}
                  name="Temperature (°C)"
                />
              </LineChart>
            </ResponsiveContainer>
          </motion.div>
        </>
      )}
    </div>
  );
}

export default Dashboard;
