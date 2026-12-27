import { useEffect, useState } from "react";
import { Bar, BarChart, CartesianGrid, Cell, Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { api } from "../api/client";
import { Card, PageHeader, Skeleton } from "../components/ui";
import type { Analytics } from "../types";

export function AnalyticsPage() {
  const [report, setReport] = useState<Analytics | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api<Analytics>("/api/analytics").then(setReport).catch((err: Error) => setError(err.message));
  }, []);

  if (error) return <p role="alert">{error}</p>;
  if (!report) return <Skeleton className="h-80" />;

  const pie = [
    { name: "Passed", value: report.passed, color: "#1f6b4a" },
    { name: "Failed", value: report.failed, color: "#8f3030" },
  ];

  return (
    <div>
      <PageHeader title="Analytics" description="Every figure on this page is calculated from the student records in the database." />
      <div className="grid gap-4 md:grid-cols-3">
        <Card><p className="text-sm" style={{ color: "var(--muted)" }}>Highest grade</p><p className="mt-2 font-display text-4xl">{report.highest_grade ?? "—"}</p></Card>
        <Card><p className="text-sm" style={{ color: "var(--muted)" }}>Lowest grade</p><p className="mt-2 font-display text-4xl">{report.lowest_grade ?? "—"}</p></Card>
        <Card><p className="text-sm" style={{ color: "var(--muted)" }}>Average</p><p className="mt-2 font-display text-4xl">{report.average_grade.toFixed(2)}</p></Card>
      </div>
      <div className="mt-4 grid gap-4 xl:grid-cols-2">
        <Card>
          <h2 className="font-display text-2xl">Grade distribution</h2>
          <div className="mt-4 h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={report.distribution}>
                <CartesianGrid stroke="var(--line)" vertical={false} />
                <XAxis dataKey="label" stroke="var(--muted)" />
                <YAxis allowDecimals={false} stroke="var(--muted)" />
                <Tooltip />
                <Bar dataKey="count" name="Students" fill="#b85c38" radius={[6, 6, 0, 0]} isAnimationActive={false} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </Card>
        <Card>
          <h2 className="font-display text-2xl">Pass and fail</h2>
          <div className="mt-4 h-72">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={pie} dataKey="value" nameKey="name" innerRadius={60} outerRadius={90} isAnimationActive={false}>
                  {pie.map((entry) => <Cell key={entry.name} fill={entry.color} />)}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
          <p className="text-sm" style={{ color: "var(--muted)" }}>Passed {report.pass_rate.toFixed(1)}%. Failed {report.fail_rate.toFixed(1)}%.</p>
        </Card>
      </div>
      <Card className="mt-4">
        <h2 className="font-display text-2xl">Insights</h2>
        <ul className="mt-3 space-y-2 text-sm">
          {report.insights.map((insight) => <li key={insight}>{insight}</li>)}
        </ul>
        {report.highest_grade_students.length > 1 ? (
          <p className="mt-4 text-sm">Highest grade shared by {report.highest_grade_students.map((student) => student.name).join(", ")}.</p>
        ) : null}
      </Card>
    </div>
  );
}
