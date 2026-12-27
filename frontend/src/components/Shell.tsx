import { useState } from "react";
import { NavLink, Outlet, useNavigate } from "react-router-dom";
import { useAuth } from "../auth/AuthProvider";
import { Button } from "./ui";

const links = [
  { to: "/", label: "Dashboard", end: true },
  { to: "/students", label: "Students" },
  { to: "/students/new", label: "Register" },
  { to: "/academics", label: "Academics" },
  { to: "/analytics", label: "Analytics" },
  { to: "/reports", label: "Reports" },
  { to: "/users", label: "Users", admin: true },
  { to: "/settings", label: "Settings" },
];

export function Shell() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [collapsed, setCollapsed] = useState(() => localStorage.getItem("srms_sidebar") === "1");
  const [open, setOpen] = useState(false);

  function toggleCollapsed() {
    setCollapsed((current) => {
      localStorage.setItem("srms_sidebar", current ? "0" : "1");
      return !current;
    });
  }

  async function handleLogout() {
    await logout();
    navigate("/login");
  }

  const nav = (
    <nav className="flex flex-1 flex-col gap-1 px-3" aria-label="Primary">
      {links
        .filter((link) => !link.admin || user?.role === "admin")
        .map((link) => (
          <NavLink
            key={link.to}
            to={link.to}
            end={link.end}
            onClick={() => setOpen(false)}
            className="rounded-lg px-3 py-2 text-sm"
            style={({ isActive }) => ({
              background: isActive ? "rgba(255,255,255,0.08)" : "transparent",
              color: isActive ? "var(--sidebar-text)" : "var(--sidebar-muted)",
            })}
          >
            {collapsed ? link.label.slice(0, 1) : link.label}
          </NavLink>
        ))}
    </nav>
  );

  return (
    <div className="min-h-screen lg:flex">
      <aside
        className={`no-print fixed inset-y-0 left-0 z-30 flex flex-col transition-transform lg:static lg:translate-x-0 ${open ? "translate-x-0" : "-translate-x-full"} ${collapsed ? "w-20" : "w-64"}`}
        style={{ background: "var(--sidebar)", color: "var(--sidebar-text)" }}
      >
        <div className="flex items-center justify-between px-4 py-5">
          <div>
            <p className="font-display text-xl">{collapsed ? "SR" : "SRMS"}</p>
            {!collapsed ? <p className="text-xs" style={{ color: "var(--sidebar-muted)" }}>Student records</p> : null}
          </div>
          <button type="button" className="hidden text-xs lg:block" onClick={toggleCollapsed} aria-label={collapsed ? "Expand sidebar" : "Collapse sidebar"}>
            {collapsed ? "›" : "‹"}
          </button>
        </div>
        {nav}
        <div className="mt-auto border-t px-4 py-4" style={{ borderColor: "rgba(255,255,255,0.08)" }}>
          {!collapsed ? (
            <p className="truncate text-sm">{user?.full_name}</p>
          ) : null}
          {!collapsed ? (
            <p className="truncate text-xs capitalize" style={{ color: "var(--sidebar-muted)" }}>
              {user?.role}
            </p>
          ) : null}
          <Button type="button" variant="secondary" className="mt-3 w-full" onClick={handleLogout} style={{ color: "var(--sidebar-text)", borderColor: "rgba(255,255,255,0.16)" }}>
            {collapsed ? "Out" : "Sign out"}
          </Button>
        </div>
      </aside>
      {open ? <button type="button" className="fixed inset-0 z-20 bg-black/40 lg:hidden" aria-label="Close menu" onClick={() => setOpen(false)} /> : null}
      <div className="min-w-0 flex-1">
        <header className="no-print flex items-center justify-between border-b px-4 py-3 lg:hidden" style={{ borderColor: "var(--line)" }}>
          <button type="button" onClick={() => setOpen(true)} aria-label="Open menu">
            Menu
          </button>
          <span className="font-display">SRMS</span>
        </header>
        <main className="px-4 py-6 sm:px-8">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
