import { createContext, useContext, useMemo, useState, type ButtonHTMLAttributes, type ReactNode } from "react";

type ToastTone = "success" | "error";

const ToastContext = createContext<(message: string, tone?: ToastTone) => void>(() => undefined);

export function ToastProvider({ children }: { children: ReactNode }) {
  const [toast, setToast] = useState<{ message: string; tone: ToastTone } | null>(null);

  const show = useMemo(
    () => (message: string, tone: ToastTone = "success") => {
      setToast({ message, tone });
      window.setTimeout(() => setToast(null), 3200);
    },
    [],
  );

  return (
    <ToastContext.Provider value={show}>
      {children}
      {toast ? (
        <div
          role="status"
          className="fixed bottom-5 right-5 z-50 max-w-sm rounded-xl border px-4 py-3 text-sm shadow-lg"
          style={{
            background: "var(--card)",
            borderColor: toast.tone === "error" ? "var(--bad)" : "var(--good)",
            color: "var(--ink)",
          }}
        >
          {toast.message}
        </div>
      ) : null}
    </ToastContext.Provider>
  );
}

export function useToast() {
  return useContext(ToastContext);
}

export function Button({
  children,
  variant = "primary",
  ...props
}: ButtonHTMLAttributes<HTMLButtonElement> & { variant?: "primary" | "secondary" | "danger" }) {
  const styles = {
    primary: { background: "var(--accent)", color: "var(--accent-ink)", borderColor: "var(--accent)" },
    secondary: { background: "transparent", color: "var(--ink)", borderColor: "var(--line)" },
    danger: { background: "var(--bad)", color: "white", borderColor: "var(--bad)" },
  }[variant];
  return (
    <button
      {...props}
      className={`inline-flex items-center justify-center rounded-lg border px-3.5 py-2 text-sm font-medium transition disabled:cursor-not-allowed disabled:opacity-50 ${props.className ?? ""}`}
      style={{ ...styles, ...(props.style ?? {}) }}
    >
      {children}
    </button>
  );
}

export function Field({
  label,
  children,
  hint,
}: {
  label: string;
  children: ReactNode;
  hint?: string;
}) {
  return (
    <label className="block space-y-1.5 text-sm">
      <span className="font-medium">{label}</span>
      {children}
      {hint ? <span className="block text-xs" style={{ color: "var(--muted)" }}>{hint}</span> : null}
    </label>
  );
}

export const inputClass =
  "w-full rounded-lg border bg-transparent px-3 py-2 text-sm outline-none";

export function PageHeader({ title, description, actions }: { title: string; description: string; actions?: ReactNode }) {
  return (
    <div className="mb-6 flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
      <div>
        <h1 className="font-display text-3xl tracking-tight sm:text-4xl">{title}</h1>
        <p className="mt-2 max-w-2xl text-sm" style={{ color: "var(--muted)" }}>
          {description}
        </p>
      </div>
      {actions ? <div className="flex flex-wrap gap-2">{actions}</div> : null}
    </div>
  );
}

export function Card({ children, className = "" }: { children: ReactNode; className?: string }) {
  return (
    <section
      className={`rounded-2xl border p-5 ${className}`}
      style={{ background: "var(--card)", borderColor: "var(--line)", boxShadow: "var(--shadow)" }}
    >
      {children}
    </section>
  );
}

export function StatusBadge({ passed }: { passed: boolean }) {
  return (
    <span
      className="inline-flex rounded-full px-2.5 py-1 text-xs font-medium"
      style={{
        color: passed ? "var(--good)" : "var(--bad)",
        background: passed ? "color-mix(in srgb, var(--good) 12%, transparent)" : "color-mix(in srgb, var(--bad) 12%, transparent)",
      }}
    >
      {passed ? "Passed" : "Failed"}
    </span>
  );
}

export function EmptyState({ title, body, action }: { title: string; body: string; action?: ReactNode }) {
  return (
    <div className="rounded-2xl border border-dashed px-6 py-12 text-center" style={{ borderColor: "var(--line)" }}>
      <h2 className="font-display text-2xl">{title}</h2>
      <p className="mx-auto mt-2 max-w-md text-sm" style={{ color: "var(--muted)" }}>
        {body}
      </p>
      {action ? <div className="mt-5 flex justify-center">{action}</div> : null}
    </div>
  );
}

export function Skeleton({ className = "" }: { className?: string }) {
  return <div className={`animate-pulse rounded-lg ${className}`} style={{ background: "var(--line)" }} />;
}

export function ConfirmDialog({
  title,
  body,
  confirmLabel,
  onConfirm,
  onClose,
  busy,
}: {
  title: string;
  body: string;
  confirmLabel: string;
  onConfirm: () => void;
  onClose: () => void;
  busy?: boolean;
}) {
  return (
    <div className="fixed inset-0 z-40 flex items-center justify-center bg-black/40 p-4" role="dialog" aria-modal="true" aria-labelledby="confirm-title">
      <div className="w-full max-w-md rounded-2xl border p-5" style={{ background: "var(--card)", borderColor: "var(--line)" }}>
        <h2 id="confirm-title" className="font-display text-2xl">
          {title}
        </h2>
        <p className="mt-2 text-sm" style={{ color: "var(--muted)" }}>
          {body}
        </p>
        <div className="mt-5 flex justify-end gap-2">
          <Button type="button" variant="secondary" onClick={onClose}>
            Cancel
          </Button>
          <Button type="button" variant="danger" onClick={onConfirm} disabled={busy}>
            {confirmLabel}
          </Button>
        </div>
      </div>
    </div>
  );
}
