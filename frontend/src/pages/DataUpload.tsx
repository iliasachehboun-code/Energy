import React, { useState } from "react";
import { Upload, FileSpreadsheet, CheckCircle2, Loader2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { toast } from "sonner";

interface IngestResponse {
  rows_ingested: number;
  columns: string[];
  stats: Record<string, any>;
  preview_rows: number;
}

const DataUpload: React.FC = () => {
  const [file, setFile] = useState<File | null>(null);
  const [source, setSource] = useState<string>("Kemiwatt Sensor Data");
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState<IngestResponse | null>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      setFile(e.target.files[0]);
      setResponse(null);
    }
  };

  const handleUpload = async () => {
    if (!file) {
      toast.error("Please select a file before uploading.");
      return;
    }

    const formData = new FormData();
    formData.append("upload", file);
    formData.append("source", source);

    try {
      setLoading(true);
      const res = await fetch("http://localhost:8000/ingest/file", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) throw new Error(`Upload failed: ${res.statusText}`);

      const data: IngestResponse = await res.json();
      setResponse(data);
      toast.success(`✅ File processed successfully: ${data.rows_ingested} rows`);
    } catch (error: any) {
      console.error("Upload error:", error);
      toast.error("❌ Upload failed. Please check the backend connection.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6 space-y-6 animate-fade-in">
      <Card className="border-border bg-card shadow-md">
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-lg font-semibold">
            <Upload className="h-5 w-5 text-primary" />
            Upload Energy Data File
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex flex-col md:flex-row gap-4 items-center">
            <Input
              type="file"
              accept=".csv,.xlsx,.xls"
              onChange={handleFileChange}
              className="max-w-sm"
            />
            <Button
              onClick={handleUpload}
              disabled={loading || !file}
              className="flex items-center gap-2"
            >
              {loading ? (
                <>
                  <Loader2 className="h-4 w-4 animate-spin" /> Uploading...
                </>
              ) : (
                <>
                  <FileSpreadsheet className="h-4 w-4" /> Upload
                </>
              )}
            </Button>
          </div>

          {file && (
            <div className="text-sm text-muted-foreground">
              Selected file: <strong>{file.name}</strong>
            </div>
          )}
        </CardContent>
      </Card>

      {response && (
        <Card className="border-border bg-card shadow-md">
          <CardHeader>
            <CardTitle className="flex items-center gap-2 text-green-600">
              <CheckCircle2 className="h-5 w-5" />
              Upload Summary
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            <p>
              ✅ <strong>{response.rows_ingested}</strong> rows ingested successfully.
            </p>
            <p>
              🧩 Columns detected:{" "}
              <code className="text-primary">
                {response.columns.join(", ")}
              </code>
            </p>
            <p>
              📊 Preview rows: <strong>{response.preview_rows}</strong>
            </p>

            <div className="border rounded-md p-3 mt-2 bg-muted/20">
              <pre className="text-xs overflow-auto">
                {JSON.stringify(response.stats, null, 2)}
              </pre>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  );
};

export default DataUpload;
