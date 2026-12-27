import { useEffect, useState, type FormEvent } from "react";
import { api } from "../api/client";
import { useAuth } from "../auth/AuthProvider";
import { useTheme } from "../theme/ThemeProvider";
import { Button, Card, Field, PageHeader, inputClass, useToast } from "../components/ui";

export function SettingsPage() {
  const { user, refresh } = useAuth();
  const { theme, setTheme } = useTheme();
  const toast = useToast();
  const [fullName, setFullName] = useState(user?.full_name ?? "");
  const [currentPassword, setCurrentPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [passingGrade, setPassingGrade] = useState("40");

  useEffect(() => {
    api<{ passing_grade: number }>("/api/settings")
      .then((settings) => setPassingGrade(String(settings.passing_grade)))
      .catch((err: Error) => toast(err.message, "error"));
  }, []);

  async function saveProfile(event: FormEvent) {
    event.preventDefault();
    try {
      await api("/api/auth/me", { method: "PATCH", body: JSON.stringify({ full_name: fullName }) });
      await refresh();
      toast("Profile updated.");
    } catch (err) {
      toast(err instanceof Error ? err.message : "Profile could not be saved.", "error");
    }
  }

  async function savePassword(event: FormEvent) {
    event.preventDefault();
    try {
      await api("/api/auth/me/password", {
        method: "POST",
        body: JSON.stringify({ current_password: currentPassword, new_password: newPassword }),
      });
      setCurrentPassword("");
      setNewPassword("");
      toast("Password updated.");
    } catch (err) {
      toast(err instanceof Error ? err.message : "Password could not be changed.", "error");
    }
  }

  async function savePassMark(event: FormEvent) {
    event.preventDefault();
    const value = Number(passingGrade);
    if (Number.isNaN(value) || value < 0 || value > 100) {
      toast("Passing grade must be between 0 - 100", "error");
      return;
    }
    try {
      await api("/api/settings", { method: "PUT", body: JSON.stringify({ passing_grade: value }) });
      toast("Pass mark updated.");
    } catch (err) {
      toast(err instanceof Error ? err.message : "Pass mark could not be saved.", "error");
    }
  }

  return (
    <div className="grid max-w-4xl gap-4">
      <PageHeader title="Settings" description="Profile, appearance, and the pass mark used by academic results." />
      <Card>
        <h2 className="font-display text-2xl">Profile</h2>
        <form className="mt-4 space-y-3" onSubmit={saveProfile}>
          <Field label="Full name"><input className={inputClass} style={{ borderColor: "var(--line)" }} value={fullName} onChange={(event) => setFullName(event.target.value)} /></Field>
          <Button type="submit">Save profile</Button>
        </form>
      </Card>
      <Card>
        <h2 className="font-display text-2xl">Password</h2>
        <form className="mt-4 space-y-3" onSubmit={savePassword}>
          <Field label="Current password"><input className={inputClass} style={{ borderColor: "var(--line)" }} type="password" value={currentPassword} onChange={(event) => setCurrentPassword(event.target.value)} /></Field>
          <Field label="New password" hint="At least 8 characters."><input className={inputClass} style={{ borderColor: "var(--line)" }} type="password" value={newPassword} onChange={(event) => setNewPassword(event.target.value)} minLength={8} /></Field>
          <Button type="submit">Change password</Button>
        </form>
      </Card>
      <Card>
        <h2 className="font-display text-2xl">Appearance</h2>
        <div className="mt-4 flex gap-2">
          <Button type="button" variant={theme === "light" ? "primary" : "secondary"} onClick={() => setTheme("light")}>Light</Button>
          <Button type="button" variant={theme === "dark" ? "primary" : "secondary"} onClick={() => setTheme("dark")}>Dark</Button>
        </div>
      </Card>
      <Card>
        <h2 className="font-display text-2xl">Pass mark</h2>
        <p className="mt-2 text-sm" style={{ color: "var(--muted)" }}>A grade equal to the pass mark is a pass. The original default is 40.</p>
        {user?.role === "admin" ? (
          <form className="mt-4 space-y-3" onSubmit={savePassMark}>
            <Field label="Passing grade"><input className={inputClass} style={{ borderColor: "var(--line)" }} value={passingGrade} onChange={(event) => setPassingGrade(event.target.value)} /></Field>
            <Button type="submit">Save pass mark</Button>
          </form>
        ) : (
          <p className="mt-4 text-lg">Current pass mark: {passingGrade}</p>
        )}
      </Card>
    </div>
  );
}
