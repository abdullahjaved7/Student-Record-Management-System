import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api, downloadFile } from "../api/client";
import { Button, Card, EmptyState, Field, PageHeader, Skeleton, StatusBadge, inputClass, useToast } from "../components/ui";
import type { ImportResult, StudentPage } from "../types";

export function StudentsPage() {
  const toast = useToast();
  const [search, setSearch] = useState("");
  const [nameContains, setNameContains] = useState("");
  const [status, setStatus] = useState("all");
  const [sort, setSort] = useState("id");
  const [direction, setDirection] = useState("asc");
  const [page, setPage] = useState(1);
  const [data, setData] = useState<StudentPage | null>(null);
  const [error, setError] = useState<string | null>(null);

  function query(currentPage = page) {
    const params = new URLSearchParams({
      sort,
      direction,
      page: String(currentPage),
      page_size: "10",
    });
    if (search.trim()) params.set("search", search.trim());
    if (nameContains.trim()) params.set("name_contains", nameContains.trim());
    if (status !== "all") params.set("status", status);
    return params.toString();
  }

  async function load(currentPage = page) {
    setError(null);
    try {
      setData(await api<StudentPage>(`/api/students?${query(currentPage)}`));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Students could not be loaded.");
    }
  }

  useEffect(() => {
    void load(page);
  }, [page, sort, direction, status]);

  async function handleImport(file: File) {
    const body = new FormData();
    body.append("file", file);
    try {
      const result = await api<ImportResult>("/api/students/import", { method: "POST", body });
      toast(`Imported ${result.created} students. Skipped ${result.skipped.length}.`);
      setPage(1);
      await load(1);
    } catch (err) {
      toast(err instanceof Error ? err.message : "Import failed.", "error");
    }
  }

  return (
    <div>
      <PageHeader
        title="Students"
        description="Search by exact ID or full name. Use contains when you only remember part of a name."
        actions={
          <>
            <Button type="button" variant="secondary" onClick={() => downloadFile(`/api/students/export?${query(1)}`, "students.csv").catch((err: Error) => toast(err.message, "error"))}>
              Export CSV
            </Button>
            <label className="inline-flex cursor-pointer items-center rounded-lg border px-3.5 py-2 text-sm" style={{ borderColor: "var(--line)" }}>
              Import CSV
              <input
                className="sr-only"
                type="file"
                accept=".csv,text/csv"
                onChange={(event) => {
                  const file = event.target.files?.[0];
                  if (file) void handleImport(file);
                  event.target.value = "";
                }}
              />
            </label>
            <Link to="/students/new"><Button type="button">Register</Button></Link>
          </>
        }
      />
      <Card className="mb-4">
        <form
          className="grid gap-3 md:grid-cols-2 xl:grid-cols-5"
          onSubmit={(event) => {
            event.preventDefault();
            setPage(1);
            void load(1);
          }}
        >
          <Field label="ID or exact name">
            <input className={inputClass} style={{ borderColor: "var(--line)" }} value={search} onChange={(event) => setSearch(event.target.value)} />
          </Field>
          <Field label="Name contains">
            <input className={inputClass} style={{ borderColor: "var(--line)" }} value={nameContains} onChange={(event) => setNameContains(event.target.value)} />
          </Field>
          <Field label="Status">
            <select className={inputClass} style={{ borderColor: "var(--line)" }} value={status} onChange={(event) => { setStatus(event.target.value); setPage(1); }}>
              <option value="all">All</option>
              <option value="passed">Passed</option>
              <option value="failed">Failed</option>
            </select>
          </Field>
          <Field label="Sort">
            <select className={inputClass} style={{ borderColor: "var(--line)" }} value={`${sort}:${direction}`} onChange={(event) => {
              const [nextSort, nextDirection] = event.target.value.split(":");
              setSort(nextSort);
              setDirection(nextDirection);
              setPage(1);
            }}>
              <option value="id:asc">ID, low to high</option>
              <option value="name:asc">Name, A to Z</option>
              <option value="grade:desc">Grade, high to low</option>
              <option value="grade:asc">Grade, low to high</option>
              <option value="age:asc">Age, low to high</option>
            </select>
          </Field>
          <div className="flex items-end">
            <Button type="submit" className="w-full">Apply search</Button>
          </div>
        </form>
      </Card>
      {error ? <p role="alert">{error}</p> : null}
      {!data ? <Skeleton className="h-64" /> : null}
      {data && data.total === 0 ? (
        <EmptyState title="No matching students" body="Change the search, or register a student if the record does not exist yet." action={<Link to="/students/new">Register a student</Link>} />
      ) : null}
      {data && data.total > 0 ? (
        <Card className="overflow-x-auto p-0">
          <table className="min-w-full text-left text-sm">
            <thead>
              <tr style={{ color: "var(--muted)" }}>
                <th className="px-4 py-3 font-medium">ID</th>
                <th className="px-4 py-3 font-medium">Name</th>
                <th className="px-4 py-3 font-medium">Age</th>
                <th className="px-4 py-3 font-medium">Grade</th>
                <th className="px-4 py-3 font-medium">Status</th>
              </tr>
            </thead>
            <tbody>
              {data.items.map((student) => (
                <tr key={student.id} className="border-t" style={{ borderColor: "var(--line)" }}>
                  <td className="px-4 py-3">{student.id}</td>
                  <td className="px-4 py-3">
                    <Link to={`/students/${student.id}`} className="font-medium underline-offset-2 hover:underline">{student.name}</Link>
                  </td>
                  <td className="px-4 py-3">{student.age}</td>
                  <td className="px-4 py-3">{student.grade.toFixed(2)}</td>
                  <td className="px-4 py-3"><StatusBadge passed={student.passed} /></td>
                </tr>
              ))}
            </tbody>
          </table>
          <div className="flex items-center justify-between px-4 py-3 text-sm">
            <span style={{ color: "var(--muted)" }}>{data.total} students</span>
            <div className="flex gap-2">
              <Button type="button" variant="secondary" disabled={page <= 1} onClick={() => setPage((current) => current - 1)}>Previous</Button>
              <span className="self-center">Page {data.page} of {data.pages}</span>
              <Button type="button" variant="secondary" disabled={page >= data.pages} onClick={() => setPage((current) => current + 1)}>Next</Button>
            </div>
          </div>
        </Card>
      ) : null}
    </div>
  );
}
