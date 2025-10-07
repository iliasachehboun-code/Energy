import { useEffect, useState } from "react";
import { Battery, Zap, TrendingUp, TrendingDown } from "lucide-react";
import { MetricCard } from "@/components/MetricCard";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import {
  LineChart,
  Line,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";

// Function to generate fallback mock data
const generateMockData = () => {
  const now = new Date();
  return Array.from({ length: 24 }, (_, i) => ({
    time: `${(now.getHours() - 23 + i + 24) % 24}:00`,
    production: Math.random() * 50 + 30,
    consumption: Math.random() * 40 + 20,
    battery: Math.random() * 30 + 40,
  }));
};

const Dashboard = () => {
  const [data, setData] = useState<any>(null);
  const [chartData, setChartData] = useState(generateMockData());

  // Fetch data from FastAPI backend
  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await fetch("http://localhost:8000/api/data");
        if (!response.ok) throw new Error("Failed to fetch backend data");
        const result = await response.json();
        setData(result);
      } catch (error) {
        console.error("Error fetching data:", error);
        // fallback mock data
        setData({
          production: 45.2,
          consumption: 32.8,
          batteryLevel: 78,
          batteryStatus: "charging",
        });
      }
    };

    fetchData();
    const interval = setInterval(() => {
      fetchData();
      setChartData(generateMockData());
    }, 10000); // refresh every 10 seconds

    return () => clearInterval(interval);
  }, []);

  if (!data) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-muted-foreground">Loading dashboard...</div>
      </div>
    );
  }

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Metrics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <MetricCard
          title="Energy Production"
          value={data.production}
          unit="kW"
          icon={Zap}
          variant="success"
          trend={{ value: 12.5, isPositive: true }}
        />
        <MetricCard
          title="Energy Consumption"
          value={data.consumption}
          unit="kW"
          icon={TrendingDown}
          variant="default"
          trend={{ value: -3.2, isPositive: false }}
        />
        <MetricCard
          title="Battery Level"
          value={data.batteryLevel}
          unit="%"
          icon={Battery}
          variant={data.batteryLevel > 60 ? "success" : "warning"}
        />
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card className="border-border bg-card">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <TrendingUp className="h-5 w-5 text-primary" />
              Energy Flow (24h)
            </CardTitle>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border))" />
                <XAxis
                  dataKey="time"
                  stroke="hsl(var(--muted-foreground))"
                  fontSize={12}
                />
                <YAxis stroke="hsl(var(--muted-foreground))" fontSize={12} />
                <Tooltip
                  contentStyle={{
                    backgroundColor: "hsl(var(--card))",
                    border: "1px solid hsl(var(--border))",
                    borderRadius: "8px",
                  }}
                />
                <Legend />
                <Line
                  type="monotone"
                  dataKey="production"
                  stroke="hsl(var(--accent))"
                  strokeWidth={2}
                  dot={false}
                  name="Production (kW)"
                />
                <Line
                  type="monotone"
                  dataKey="consumption"
                  stroke="hsl(var(--primary))"
                  strokeWidth={2}
                  dot={false}
                  name="Consumption (kW)"
                />
              </LineChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        <Card className="border-border bg-card">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Battery className="h-5 w-5 text-accent" />
              Battery Status (24h)
            </CardTitle>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border))" />
                <XAxis
                  dataKey="time"
                  stroke="hsl(var(--muted-foreground))"
                  fontSize={12}
                />
                <YAxis stroke="hsl(var(--muted-foreground))" fontSize={12} />
                <Tooltip
                  contentStyle={{
                    backgroundColor: "hsl(var(--card))",
                    border: "1px solid hsl(var(--border))",
                    borderRadius: "8px",
                  }}
                />
                <Legend />
                <Bar
                  dataKey="battery"
                  fill="hsl(var(--accent))"
                  radius={[4, 4, 0, 0]}
                  name="Battery Level (%)"
                />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

export default Dashboard;
