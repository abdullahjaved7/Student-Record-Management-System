import { useState, type FormEvent } from "react";
import { Navigate, useNavigate } from "react-router-dom";
import { useAuth } from "../auth/AuthProvider";
import { Button, Field, inputClass } from "../components/ui";

export function LoginPage() {
  const { user, login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  if (user) return <Navigate to="/" replace />;

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await login(email, password);
      navigate("/");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Sign in failed.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="grid min-h-screen lg:grid-cols-[1.1fr_0.9fr]">
      <section className="hidden flex-col justify-between p-10 lg:flex" style={{ background: "var(--sidebar)", color: "var(--sidebar-text)" }}>
        <p className="font-display text-2xl">SRMS</p>
        <div>
          <h1 className="max-w-md font-display text-5xl leading-tight">A quiet record of every student and grade.</h1>
          <p className="mt-4 max-w-md text-sm" style={{ color: "var(--sidebar-muted)" }}>
            Register students, follow pass and fail results, and export reports from the same records the dashboard counts.
          </p>
        </div>
        <p className="text-xs" style={{ color: "var(--sidebar-muted)" }}>
          The default pass mark is 40. An administrator can change it in Settings.
        </p>
      </section>
      <section className="flex items-center justify-center px-6 py-12">
        <form className="w-full max-w-sm space-y-4" onSubmit={handleSubmit}>
          <h2 className="font-display text-4xl">Sign in</h2>
          <p className="text-sm" style={{ color: "var(--muted)" }}>
            Use the administrator or teacher account issued for this system.
          </p>
          <Field label="Email">
            <input className={inputClass} style={{ borderColor: "var(--line)" }} type="email" autoComplete="username" value={email} onChange={(event) => setEmail(event.target.value)} required />
          </Field>
          <Field label="Password">
            <input className={inputClass} style={{ borderColor: "var(--line)" }} type="password" autoComplete="current-password" value={password} onChange={(event) => setPassword(event.target.value)} required />
          </Field>
          {error ? (
            <p className="text-sm" role="alert" style={{ color: "var(--bad)" }}>
              {error}
            </p>
          ) : null}
          <Button type="submit" className="w-full" disabled={busy}>
            {busy ? "Signing in…" : "Sign in"}
          </Button>
        </form>
      </section>
    </div>
  );
}
