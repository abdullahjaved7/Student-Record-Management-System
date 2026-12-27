import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api/client";
import { Card, EmptyState, PageHeader, Skeleton, StatusBadge } from "../components/ui";
import type { StudentPage } from "../types";

export function AcademicsPage() {
  const [status, setStatus] = useState("all");
  const [data, setData] = useState<StudentPage | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function load() {
      const params = new URLSearchParams({ sort: "grade", direction: "desc", page: "1", page_size: "100" });
      if (status !== "all") params.set("status", status);
      const first = await api<StudentPage>(`/api/students?${params}`);
      const items = [...first.items];
      for (let page = 2; page <= first.pages; page += 1) {
        params.set("page", String(page));
        const next = await api<StudentPage>(`/api/students?${params}`);
        items.push(...next.items);
      }
      setData({ ...first, items });
    }
    load().catch((err: Error) => setError(err.message));
  }, [status]);

  return (
    <div>
      <PageHeader title="Academics" description="Each student has one grade. Pass or fail uses the current pass mark." />
      <div className="mb-4 flex gap-2">
        {["all", "passed", "failed"].map((value) => (
          <button
            key={value}
            type="button"
            className="rounded-full border px-3 py-1.5 text-sm capitalize"
            style={{
              borderColor: status === value ? "var(--accent)" : "var(--line)",
              background: status === value ? "var(--accent)" : "transparent",
              color: status === value ? "var(--accent-ink)" : "var(--ink)",
            }}
            onClick={() => setStatus(value)}
          >
            {value}
          </button>
        ))}
      </div>
      {error ? <p role="alert">{error}</p> : null}
      {!data ? <Skeleton className="h-64" /> : null}
      {data && data.total === 0 ? <EmptyState title="No academic records" body="Grades appear here after students are registered." /> : null}
      {data && data.total > 0 ? (
        <Card className="overflow-x-auto p-0">
          <table className="min-w-full text-left text-sm">
            <thead>
              <tr style={{ color: "var(--muted)" }}>
                <th className="px-4 py-3 font-medium">Student</th>
                <th className="px-4 py-3 font-medium">Grade</th>
                <th className="px-4 py-3 font-medium">Margin</th>
                <th className="px-4 py-3 font-medium">Status</th>
              </tr>
            </thead>
            <tbody>
              {data.items.map((student) => {
                const margin = student.grade - data.passing_grade;
                return (
                  <tr key={student.id} className="border-t" style={{ borderColor: "var(--line)" }}>
                    <td className="px-4 py-3"><Link to={`/students/${student.id}`}>{student.name}</Link></td>
                    <td className="px-4 py-3">{student.grade.toFixed(2)}</td>
                    <td className="px-4 py-3">{margin >= 0 ? "+" : ""}{margin.toFixed(2)}</td>
                    <td className="px-4 py-3"><StatusBadge passed={student.passed} /></td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </Card>
      ) : null}
    </div>
  );
}
