import { useNavigate } from "react-router-dom";
import { api } from "../api/client";
import { StudentForm } from "../components/StudentForm";
import { Card, PageHeader, useToast } from "../components/ui";
import type { Student } from "../types";

export function RegisterPage() {
  const navigate = useNavigate();
  const toast = useToast();

  return (
    <div className="max-w-xl">
      <PageHeader title="Register student" description="The student ID is assigned automatically from the highest existing ID." />
      <Card>
        <StudentForm
          submitLabel="Register student"
          onSubmit={async (payload) => {
            const student = await api<Student>("/api/students", { method: "POST", body: JSON.stringify(payload) });
            toast(`Registered ${student.name} as student ${student.id}.`);
            navigate(`/students/${student.id}`);
          }}
        />
      </Card>
    </div>
  );
}
