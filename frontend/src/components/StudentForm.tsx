import { useState, type FormEvent } from "react";
import { validateStudentInput } from "../lib/validators";
import { Button, Field, inputClass } from "./ui";

export function StudentForm({
  initial,
  submitLabel,
  onSubmit,
}: {
  initial?: { name: string; age: number; grade: number };
  submitLabel: string;
  onSubmit: (payload: { name: string; age: number; grade: number }) => Promise<void>;
}) {
  const [name, setName] = useState(initial?.name ?? "");
  const [age, setAge] = useState(initial ? String(initial.age) : "");
  const [grade, setGrade] = useState(initial ? String(initial.grade) : "");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    const problem = validateStudentInput({ name, age, grade });
    if (problem) {
      setError(problem);
      return;
    }
    setBusy(true);
    setError(null);
    try {
      await onSubmit({ name: name.trim(), age: Number(age), grade: Number(grade) });
    } catch (err) {
      setError(err instanceof Error ? err.message : "The student could not be saved.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <form className="space-y-4" onSubmit={handleSubmit}>
      <Field label="Full name">
        <input className={inputClass} style={{ borderColor: "var(--line)" }} value={name} onChange={(event) => setName(event.target.value)} />
      </Field>
      <div className="grid gap-4 sm:grid-cols-2">
        <Field label="Age" hint="Whole number from 0 to 100.">
          <input className={inputClass} style={{ borderColor: "var(--line)" }} inputMode="numeric" value={age} onChange={(event) => setAge(event.target.value)} />
        </Field>
        <Field label="Grade" hint="A single grade from 0 to 100.">
          <input className={inputClass} style={{ borderColor: "var(--line)" }} inputMode="decimal" value={grade} onChange={(event) => setGrade(event.target.value)} />
        </Field>
      </div>
      {error ? (
        <p className="text-sm" role="alert" style={{ color: "var(--bad)" }}>
          {error}
        </p>
      ) : null}
      <Button type="submit" disabled={busy}>
        {busy ? "Saving…" : submitLabel}
      </Button>
    </form>
  );
}
