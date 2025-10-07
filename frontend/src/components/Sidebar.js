import React from "react";
import { Link } from "react-router-dom";

const Sidebar = () => {
  const links = [
    { name: "Dashboard", path: "/" },
    { name: "Energy Ingestion", path: "/energy-ingestion" },
    { name: "Anomaly Detection", path: "/anomalies" },
    { name: "Optimization", path: "/optimization" },
    { name: "Reports", path: "/reports" },
    { name: "Settings", path: "/settings" },
  ];

  return (
    <div className="w-64 bg-gray-900 text-white h-screen p-6">
      <h1 className="text-2xl font-bold mb-8 text-green-400">⚡ KEMIWATT</h1>
      <nav>
        <ul className="space-y-4">
          {links.map((link) => (
            <li key={link.path}>
              <Link
                to={link.path}
                className="block hover:text-green-400 transition"
              >
                {link.name}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
    </div>
  );
};

export default Sidebar;
