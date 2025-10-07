import { useEffect, useState } from "react";
import { Brain, Database, AlertTriangle, Lightbulb, FileText } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

interface AgentOutput {
  id: string;
  agentType: "energy_ingest" | "anomaly_detection" | "optimization" | "report";
  title: string;
  content: string;
  timestamp: string;
  status?: "success" | "warning" | "error";
  metadata?: Record<string, any>;
}

const Agents = () => {
  const [agentOutputs, setAgentOutputs] = useState<AgentOutput[]>([]);

  useEffect(() => {
    const fetchAgentData = async () => {
      // Replace with actual API calls to your backend
      const mockOutputs: AgentOutput[] = [
        {
          id: "1",
          agentType: "energy_ingest",
          title: "Data Ingestion Complete",
          content: "Successfully collected and validated 1,440 sensor readings from CSV import. All data points standardized and ready for analysis.",
          timestamp: new Date().toISOString(),
          status: "success",
          metadata: { records: 1440, sources: ["sensors", "csv"] }
        },
        {
          id: "2",
          agentType: "energy_ingest",
          title: "API Data Stream Active",
          content: "Real-time data stream from microgrid sensors active. Receiving updates every 60 seconds.",
          timestamp: new Date(Date.now() - 300000).toISOString(),
          status: "success",
        },
        {
          id: "3",
          agentType: "anomaly_detection",
          title: "High Consumption Alert",
          content: "Consumption spike detected at 14:23 - 67.8 kW (45% above normal threshold). Possible equipment malfunction in sector C.",
          timestamp: new Date(Date.now() - 120000).toISOString(),
          status: "warning",
          metadata: { threshold: "45%", sector: "C" }
        },
        {
          id: "4",
          agentType: "anomaly_detection",
          title: "Sensor Error Detected",
          content: "Temperature sensor TS-04 reporting invalid readings. Data validation failed for 12 consecutive readings.",
          timestamp: new Date(Date.now() - 600000).toISOString(),
          status: "error",
        },
        {
          id: "5",
          agentType: "optimization",
          title: "Load Shifting Recommendation",
          content: "Shift 18 kW non-critical load to 13:00-15:00 window to maximize solar usage. Estimated savings: $15.60/day.",
          timestamp: new Date().toISOString(),
          status: "success",
          metadata: { savings: "$15.60/day" }
        },
        {
          id: "6",
          agentType: "optimization",
          title: "Battery Strategy Update",
          content: "Optimize battery cycles: charge during 11:30-14:30 (solar peak), discharge during 18:00-21:00 (demand peak). Expected efficiency gain: 12%.",
          timestamp: new Date(Date.now() - 180000).toISOString(),
          status: "success",
        },
        {
          id: "7",
          agentType: "report",
          title: "Daily Performance Report Generated",
          content: "24-hour performance summary completed. Overall efficiency: 87.3%. Energy cost savings vs. grid: $42.15.",
          timestamp: new Date(Date.now() - 3600000).toISOString(),
          status: "success",
          metadata: { efficiency: "87.3%", savings: "$42.15" }
        },
        {
          id: "8",
          agentType: "report",
          title: "Compliance Report Ready",
          content: "Monthly compliance report generated. All regulatory thresholds met. Carbon offset: 1,247 kg CO₂.",
          timestamp: new Date(Date.now() - 7200000).toISOString(),
          status: "success",
        },
      ];

      setAgentOutputs(mockOutputs);
    };

    fetchAgentData();
  }, []);

  const getAgentConfig = (agentType: AgentOutput["agentType"]) => {
    switch (agentType) {
      case "energy_ingest":
        return {
          icon: Database,
          color: "text-blue-500",
          bgColor: "bg-blue-500/10",
          borderColor: "border-blue-500/20",
          name: "Energy Ingest Agent"
        };
      case "anomaly_detection":
        return {
          icon: AlertTriangle,
          color: "text-amber-500",
          bgColor: "bg-amber-500/10",
          borderColor: "border-amber-500/20",
          name: "Anomaly Detection Agent"
        };
      case "optimization":
        return {
          icon: Lightbulb,
          color: "text-primary",
          bgColor: "bg-primary/10",
          borderColor: "border-primary/20",
          name: "Optimization Agent"
        };
      case "report":
        return {
          icon: FileText,
          color: "text-accent",
          bgColor: "bg-accent/10",
          borderColor: "border-accent/20",
          name: "Report Agent"
        };
    }
  };

  const getStatusBadge = (status?: string) => {
    switch (status) {
      case "success":
        return <Badge variant="secondary" className="bg-green-500/10 text-green-500 border-green-500/20">Success</Badge>;
      case "warning":
        return <Badge variant="secondary" className="bg-amber-500/10 text-amber-500 border-amber-500/20">Warning</Badge>;
      case "error":
        return <Badge variant="destructive">Error</Badge>;
      default:
        return null;
    }
  };

  const agentTypes: Array<AgentOutput["agentType"]> = ["energy_ingest", "anomaly_detection", "optimization", "report"];

  return (
    <div className="space-y-8 animate-fade-in">
      <div className="flex items-center gap-3 mb-6">
        <Brain className="h-8 w-8 text-primary" />
        <div>
          <h2 className="text-2xl font-bold text-foreground">AI Agents</h2>
          <p className="text-sm text-muted-foreground">Autonomous agents for data ingestion, anomaly detection, optimization, and reporting</p>
        </div>
      </div>

      {/* Agent Sections */}
      {agentTypes.map((agentType) => {
        const config = getAgentConfig(agentType);
        const AgentIcon = config.icon;
        const outputs = agentOutputs.filter(output => output.agentType === agentType);
        
        if (outputs.length === 0) return null;

        return (
          <div key={agentType} className="space-y-4">
            <div className="flex items-center gap-2">
              <AgentIcon className={`h-5 w-5 ${config.color}`} />
              <h3 className="text-lg font-semibold text-foreground">{config.name}</h3>
              <Badge variant="outline" className="ml-auto">{outputs.length} outputs</Badge>
            </div>
            
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
              {outputs.map((output) => (
                <Card 
                  key={output.id} 
                  className={`${config.borderColor} ${config.bgColor} hover:shadow-lg transition-all duration-200`}
                >
                  <CardHeader>
                    <div className="flex items-start justify-between">
                      <div className="flex items-center gap-2 flex-1">
                        <AgentIcon className={`h-4 w-4 ${config.color} flex-shrink-0`} />
                        <CardTitle className="text-base">{output.title}</CardTitle>
                      </div>
                      {getStatusBadge(output.status)}
                    </div>
                    <CardDescription className="text-xs">
                      {new Date(output.timestamp).toLocaleString()}
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <p className="text-sm text-foreground/90">{output.content}</p>
                    {output.metadata && (
                      <div className="mt-3 flex flex-wrap gap-2">
                        {Object.entries(output.metadata).map(([key, value]) => (
                          <Badge key={key} variant="outline" className="text-xs">
                            {key}: {value}
                          </Badge>
                        ))}
                      </div>
                    )}
                  </CardContent>
                </Card>
              ))}
            </div>
          </div>
        );
      })}
    </div>
  );
};

export default Agents;
