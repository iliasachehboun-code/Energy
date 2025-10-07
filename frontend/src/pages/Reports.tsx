import { useEffect, useState } from "react";
import { FileText, Download, Calendar } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";

interface Report {
  id: string;
  title: string;
  type: "daily" | "weekly" | "monthly";
  generatedAt: string;
  summary: {
    totalProduction: number;
    totalConsumption: number;
    efficiency: number;
    savings: number;
  };
}

const Reports = () => {
  const [reports, setReports] = useState<Report[]>([]);

  useEffect(() => {
    // Simulate API call
    const fetchReports = async () => {
      // Replace with: const response = await fetch('/api/report');
      const mockReports: Report[] = [
        {
          id: "1",
          title: "Daily Energy Report",
          type: "daily",
          generatedAt: new Date().toISOString(),
          summary: {
            totalProduction: 1125.4,
            totalConsumption: 892.6,
            efficiency: 94.2,
            savings: 45.80,
          },
        },
        {
          id: "2",
          title: "Weekly Performance Report",
          type: "weekly",
          generatedAt: new Date(Date.now() - 86400000).toISOString(),
          summary: {
            totalProduction: 7856.2,
            totalConsumption: 6234.8,
            efficiency: 92.8,
            savings: 312.50,
          },
        },
        {
          id: "3",
          title: "Monthly Analysis Report",
          type: "monthly",
          generatedAt: new Date(Date.now() - 172800000).toISOString(),
          summary: {
            totalProduction: 33650.5,
            totalConsumption: 26840.2,
            efficiency: 91.5,
            savings: 1248.90,
          },
        },
      ];
      setReports(mockReports);
    };

    fetchReports();
  }, []);

  const getTypeBadgeVariant = (type: Report["type"]) => {
    switch (type) {
      case "daily":
        return "default";
      case "weekly":
        return "secondary";
      case "monthly":
        return "outline";
    }
  };

  return (
    <div className="space-y-6 animate-fade-in">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <FileText className="h-8 w-8 text-primary" />
          <div>
            <h2 className="text-2xl font-bold text-foreground">Reports</h2>
            <p className="text-sm text-muted-foreground">Generated analytics and performance summaries</p>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-6">
        {reports.map((report) => (
          <Card key={report.id} className="border-border hover:shadow-lg transition-all duration-200">
            <CardHeader>
              <div className="flex items-start justify-between mb-2">
                <CardTitle className="text-lg flex items-center gap-2">
                  <FileText className="h-5 w-5 text-primary" />
                  {report.title}
                </CardTitle>
                <Badge variant={getTypeBadgeVariant(report.type)}>
                  {report.type}
                </Badge>
              </div>
              <CardDescription className="flex items-center gap-1 text-xs">
                <Calendar className="h-3 w-3" />
                {new Date(report.generatedAt).toLocaleDateString()} at{" "}
                {new Date(report.generatedAt).toLocaleTimeString()}
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              {/* Summary Stats */}
              <div className="grid grid-cols-2 gap-3">
                <div className="space-y-1">
                  <p className="text-xs text-muted-foreground">Production</p>
                  <p className="text-lg font-bold text-accent">
                    {report.summary.totalProduction.toFixed(1)} kWh
                  </p>
                </div>
                <div className="space-y-1">
                  <p className="text-xs text-muted-foreground">Consumption</p>
                  <p className="text-lg font-bold text-primary">
                    {report.summary.totalConsumption.toFixed(1)} kWh
                  </p>
                </div>
                <div className="space-y-1">
                  <p className="text-xs text-muted-foreground">Efficiency</p>
                  <p className="text-lg font-bold text-foreground">
                    {report.summary.efficiency}%
                  </p>
                </div>
                <div className="space-y-1">
                  <p className="text-xs text-muted-foreground">Savings</p>
                  <p className="text-lg font-bold text-accent">
                    ${report.summary.savings.toFixed(2)}
                  </p>
                </div>
              </div>

              {/* Download Button */}
              <Button className="w-full" variant="outline">
                <Download className="h-4 w-4 mr-2" />
                Download PDF
              </Button>
            </CardContent>
          </Card>
        ))}
      </div>

      {/* Additional Info */}
      <Card className="border-primary/20 bg-gradient-to-r from-primary/5 to-accent/5">
        <CardContent className="p-6">
          <div className="flex items-start gap-4">
            <div className="rounded-lg bg-primary/10 p-3">
              <FileText className="h-6 w-6 text-primary" />
            </div>
            <div className="flex-1">
              <h3 className="font-semibold text-foreground mb-1">Automated Report Generation</h3>
              <p className="text-sm text-muted-foreground">
                Reports are automatically generated daily at 00:00, weekly on Sundays, and monthly on the 1st.
                All reports include detailed analytics, AI predictions, and optimization recommendations.
              </p>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
};

export default Reports;
