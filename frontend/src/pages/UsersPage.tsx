import { useEffect, useState, type FormEvent } from "react";
import { api } from "../api/client";
import { Button, Card, ConfirmDialog, Field, PageHeader, Skeleton, inputClass, useToast } from "../components/ui";
import type { User } from "../types";

export function UsersPage() {
  const toast = useToast();
  const [users, setUsers] = useState<User[] | null>(null);
  const [email, setEmail] = useState("");
  const [fullName, setFullName] = useState("");
  const [password, setPassword] = useState("");
  const [role, setRole] = useState("teacher");
  const [pending, setPending] = useState<User | null>(null);

  async function load() {
    setUsers(await api<User[]>("/api/users"));
  }

  useEffect(() => {
    load().catch((err: Error) => toast(err.message, "error"));
  }, []);

  async function createUser(event: FormEvent) {
    event.preventDefault();
    try {
      await api<User>("/api/users", {
        method: "POST",
        body: JSON.stringify({ email, full_name: fullName, password, role }),
      });
      setEmail("");
      setFullName("");
      setPassword("");
      toast("Account created.");
      await load();
    } catch (err) {
      toast(err instanceof Error ? err.message : "The account could not be created.", "error");
    }
  }

  async function setActive(user: User, isActive: boolean) {
    try {
      await api<User>(`/api/users/${user.id}`, { method: "PATCH", body: JSON.stringify({ is_active: isActive }) });
      toast(isActive ? `${user.full_name} can sign in again.` : `${user.full_name} can no longer sign in.`);
      setPending(null);
      await load();
    } catch (err) {
      toast(err instanceof Error ? err.message : "The account could not be updated.", "error");
    }
  }

  return (
    <div>
      <PageHeader title="Users" description="Administrators can create teacher and administrator accounts, and deactivate access." />
      <Card className="mb-4">
        <form className="grid gap-3 md:grid-cols-2" onSubmit={createUser}>
          <Field label="Full name"><input className={inputClass} style={{ borderColor: "var(--line)" }} value={fullName} onChange={(event) => setFullName(event.target.value)} required /></Field>
          <Field label="Email"><input className={inputClass} style={{ borderColor: "var(--line)" }} type="email" value={email} onChange={(event) => setEmail(event.target.value)} required /></Field>
          <Field label="Password" hint="At least 8 characters."><input className={inputClass} style={{ borderColor: "var(--line)" }} type="password" value={password} onChange={(event) => setPassword(event.target.value)} required minLength={8} /></Field>
          <Field label="Role">
            <select className={inputClass} style={{ borderColor: "var(--line)" }} value={role} onChange={(event) => setRole(event.target.value)}>
              <option value="teacher">Teacher</option>
              <option value="admin">Administrator</option>
            </select>
          </Field>
          <div><Button type="submit">Create account</Button></div>
        </form>
      </Card>
      {!users ? <Skeleton className="h-48" /> : (
        <Card className="overflow-x-auto p-0">
          <table className="min-w-full text-left text-sm">
            <thead>
              <tr style={{ color: "var(--muted)" }}>
                <th className="px-4 py-3 font-medium">Name</th>
                <th className="px-4 py-3 font-medium">Email</th>
                <th className="px-4 py-3 font-medium">Role</th>
                <th className="px-4 py-3 font-medium">Access</th>
              </tr>
            </thead>
            <tbody>
              {users.map((user) => (
                <tr key={user.id} className="border-t" style={{ borderColor: "var(--line)" }}>
                  <td className="px-4 py-3">{user.full_name}</td>
                  <td className="px-4 py-3">{user.email}</td>
                  <td className="px-4 py-3 capitalize">{user.role}</td>
                  <td className="px-4 py-3">
                    {user.is_active ? (
                      <Button type="button" variant="secondary" onClick={() => setPending(user)}>Deactivate</Button>
                    ) : (
                      <Button type="button" variant="secondary" onClick={() => void setActive(user, true)}>Reactivate</Button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </Card>
      )}
      {pending ? (
        <ConfirmDialog
          title="Deactivate this account?"
          body={`${pending.full_name} will not be able to sign in until the account is reactivated.`}
          confirmLabel="Deactivate"
          onClose={() => setPending(null)}
          onConfirm={() => void setActive(pending, false)}
        />
      ) : null}
    </div>
  );
}
