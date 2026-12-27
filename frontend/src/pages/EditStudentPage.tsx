import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { api } from "../api/client";
import { StudentForm } from "../components/StudentForm";
import { Card, PageHeader, Skeleton, useToast } from "../components/ui";
import type { Student } from "../types";

export function EditStudentPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const toast = useToast();
  const [student, setStudent] = useState<Student | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api<Student>(`/api/students/${id}`)
      .then(setStudent)
      .catch((err: Error) => setError(err.message));
  }, [id]);

  if (error) return <p role="alert">{error}</p>;
  if (!student) return <Skeleton className="h-64" />;

  return (
    <div className="max-w-xl">
      <PageHeader title="Edit student" description={`Update the record for student ${student.id}. The ID stays the same.`} />
      <Card>
        <StudentForm
          initial={student}
          submitLabel="Save changes"
          onSubmit={async (payload) => {
            const updated = await api<Student>(`/api/students/${student.id}`, { method: "PUT", body: JSON.stringify(payload) });
            toast(`Updated ${updated.name}.`);
            navigate(`/students/${updated.id}`);
          }}
        />
      </Card>
    </div>
  );
}
