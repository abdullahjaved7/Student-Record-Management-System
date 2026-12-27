import { downloadFile } from "../api/client";
import { Button, Card, PageHeader, useToast } from "../components/ui";

const reports = [
  { title: "Student CSV", body: "Every student ID, name, age, grade, and pass status.", path: "/api/reports/students.csv", filename: "students.csv" },
  { title: "Student PDF", body: "A printable table of the current student records.", path: "/api/reports/students.pdf", filename: "students.pdf" },
  { title: "Statistics CSV", body: "Dashboard totals, rates, and grade distribution.", path: "/api/reports/analytics.csv", filename: "analytics.csv" },
  { title: "Statistics PDF", body: "A printable academic summary with the current insights.", path: "/api/reports/analytics.pdf", filename: "analytics.pdf" },
];

export function ReportsPage() {
  const toast = useToast();

  return (
    <div>
      <PageHeader title="Reports" description="Downloads are generated from the records stored now, not from a saved snapshot." />
      <div className="grid gap-4 md:grid-cols-2">
        {reports.map((report) => (
          <Card key={report.path}>
            <h2 className="font-display text-2xl">{report.title}</h2>
            <p className="mt-2 text-sm" style={{ color: "var(--muted)" }}>{report.body}</p>
            <Button
              type="button"
              className="mt-4"
              onClick={() => downloadFile(report.path, report.filename).then(() => toast(`Downloaded ${report.filename}.`)).catch((err: Error) => toast(err.message, "error"))}
            >
              Download
            </Button>
          </Card>
        ))}
      </div>
      <Card className="mt-4">
        <h2 className="font-display text-2xl">Student profile</h2>
        <p className="mt-2 text-sm" style={{ color: "var(--muted)" }}>
          Open a student profile to print it or download that student’s PDF.
        </p>
      </Card>
    </div>
  );
}
