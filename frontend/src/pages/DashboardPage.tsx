import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { api } from "../api/client";
import { Card, EmptyState, PageHeader, Skeleton, StatusBadge } from "../components/ui";
import type { Analytics } from "../types";

export function DashboardPage() {
  const [report, setReport] = useState<Analytics | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api<Analytics>("/api/analytics")
      .then(setReport)
      .catch((err: Error) => setError(err.message));
  }, []);

  if (error) return <p role="alert">{error}</p>;
  if (!report) {
    return (
      <div className="grid gap-4 md:grid-cols-4">
        {Array.from({ length: 4 }).map((_, index) => (
          <Skeleton key={index} className="h-28" />
        ))}
      </div>
    );
  }

  const stats = [
    ["Students", String(report.total)],
    ["Passed", String(report.passed)],
    ["Failed", String(report.failed)],
    ["Average", report.average_grade.toFixed(2)],
  ];

  return (
    <div>
      <PageHeader title="Dashboard" description="Counts and grades are calculated from the current student records." />
      {report.total === 0 ? (
        <EmptyState title="No students yet" body="Register the first student to populate the dashboard." action={<Link to="/students/new">Register a student</Link>} />
      ) : (
        <div className="space-y-5">
          <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
            {stats.map(([label, value]) => (
              <Card key={label}>
                <p className="text-sm" style={{ color: "var(--muted)" }}>{label}</p>
                <p className="mt-2 font-display text-4xl">{value}</p>
              </Card>
            ))}
          </div>
          <div className="grid gap-4 xl:grid-cols-[1.4fr_0.8fr]">
            <Card>
              <h2 className="font-display text-2xl">Grade distribution</h2>
              <p className="mb-4 text-sm" style={{ color: "var(--muted)" }}>Number of students in each grade band.</p>
              <div className="h-72">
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
              <h2 className="font-display text-2xl">Pass rate</h2>
              <p className="mt-4 font-display text-5xl">{report.pass_rate.toFixed(1)}%</p>
              <p className="mt-2 text-sm" style={{ color: "var(--muted)" }}>
                Failure rate {report.fail_rate.toFixed(1)}%. Pass mark {report.passing_grade}.
              </p>
              <div className="mt-6 space-y-4">
                {report.top_student ? (
                  <div>
                    <p className="text-xs uppercase tracking-wide" style={{ color: "var(--muted)" }}>Top student</p>
                    <Link to={`/students/${report.top_student.id}`} className="mt-1 block font-medium">{report.top_student.name}</Link>
                    <StatusBadge passed={report.top_student.passed} />
                  </div>
                ) : null}
                {report.bottom_student ? (
                  <div>
                    <p className="text-xs uppercase tracking-wide" style={{ color: "var(--muted)" }}>Lowest student</p>
                    <Link to={`/students/${report.bottom_student.id}`} className="mt-1 block font-medium">{report.bottom_student.name}</Link>
                    <p className="text-sm">Grade {report.bottom_student.grade.toFixed(2)}</p>
                  </div>
                ) : null}
              </div>
            </Card>
          </div>
        </div>
      )}
    </div>
  );
}
