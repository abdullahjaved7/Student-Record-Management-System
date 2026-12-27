import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { api, downloadFile } from "../api/client";
import { useAuth } from "../auth/AuthProvider";
import { Button, Card, ConfirmDialog, PageHeader, Skeleton, StatusBadge, useToast } from "../components/ui";
import type { Student } from "../types";

export function StudentProfilePage() {
  const { id } = useParams();
  const { user } = useAuth();
  const navigate = useNavigate();
  const toast = useToast();
  const [student, setStudent] = useState<Student | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [confirm, setConfirm] = useState(false);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    api<Student>(`/api/students/${id}`)
      .then(setStudent)
      .catch((err: Error) => setError(err.message));
  }, [id]);

  async function remove() {
    if (!student) return;
    setBusy(true);
    try {
      await api<void>(`/api/students/${student.id}`, { method: "DELETE" });
      toast(`Deleted ${student.name}.`);
      navigate("/students");
    } catch (err) {
      toast(err instanceof Error ? err.message : "Delete failed.", "error");
    } finally {
      setBusy(false);
      setConfirm(false);
    }
  }

  if (error) return <p role="alert">{error}</p>;
  if (!student) return <Skeleton className="h-64" />;

  return (
    <div className="max-w-3xl">
      <PageHeader
        title={student.name}
        description={`Student ${student.id}`}
        actions={
          <>
            <Button type="button" variant="secondary" onClick={() => window.print()}>Print</Button>
            <Button type="button" variant="secondary" onClick={() => downloadFile(`/api/reports/students/${student.id}.pdf`, `student-${student.id}.pdf`).catch((err: Error) => toast(err.message, "error"))}>
              PDF
            </Button>
            <Link to={`/students/${student.id}/edit`}><Button type="button">Edit</Button></Link>
            {user?.role === "admin" ? (
              <Button type="button" variant="danger" onClick={() => setConfirm(true)}>Delete</Button>
            ) : null}
          </>
        }
      />
      <Card>
        <dl className="grid gap-4 sm:grid-cols-2">
          <div><dt className="text-sm" style={{ color: "var(--muted)" }}>Age</dt><dd className="mt-1 text-lg">{student.age}</dd></div>
          <div><dt className="text-sm" style={{ color: "var(--muted)" }}>Grade</dt><dd className="mt-1 text-lg">{student.grade.toFixed(2)}</dd></div>
          <div><dt className="text-sm" style={{ color: "var(--muted)" }}>Status</dt><dd className="mt-2"><StatusBadge passed={student.passed} /></dd></div>
          <div><dt className="text-sm" style={{ color: "var(--muted)" }}>Updated</dt><dd className="mt-1">{new Date(student.updated_at).toLocaleString()}</dd></div>
        </dl>
      </Card>
      {confirm ? (
        <ConfirmDialog
          title="Delete this student?"
          body={`${student.name} will be removed from the records. This cannot be undone.`}
          confirmLabel="Delete student"
          busy={busy}
          onClose={() => setConfirm(false)}
          onConfirm={() => void remove()}
        />
      ) : null}
    </div>
  );
}
