import { Link } from "react-router-dom";
import { Button } from "../components/ui";

export function ErrorPage({ code, title, body }: { code: string; title: string; body: string }) {
  return (
    <div className="flex min-h-[70vh] flex-col items-start justify-center">
      <p className="text-sm" style={{ color: "var(--muted)" }}>{code}</p>
      <h1 className="mt-2 font-display text-5xl">{title}</h1>
      <p className="mt-3 max-w-lg text-sm" style={{ color: "var(--muted)" }}>{body}</p>
      <Link to="/" className="mt-6"><Button type="button">Back to dashboard</Button></Link>
    </div>
  );
}
