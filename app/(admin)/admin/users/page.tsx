"use client";

import { useCallback, useEffect, useState } from "react";
import { format } from "date-fns";
import { PageHeader } from "@/components/shared/page-header";
import { Input, Select } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { LoadingSpinner } from "@/components/shared/loading";
import { Button } from "@/components/ui/button";

interface UserRow {
  id: string;
  email: string;
  name: string | null;
  role: string;
  subscriptionStatus: string;
  package: string;
  devices: number;
  deviceLimit: number;
  createdAt: string;
  institution: { name: string } | null;
  school: string | null;
  schoolCountry: string | null;
}

const ROLES = ["", "STUDENT", "TEACHER", "ADMIN", "INSTITUTION_ADMIN"];

export default function UsersAdminPage() {
  const [users, setUsers] = useState<UserRow[] | null>(null);
  const [total, setTotal] = useState(0);
  const [plansFor, setPlansFor] = useState<string | null>(null);
  const [page, setPage] = useState(1);
  const [role, setRole] = useState("");
  const [q, setQ] = useState("");

  const load = useCallback(() => {
    const params = new URLSearchParams({ page: String(page) });
    if (role) params.set("role", role);
    if (q) params.set("q", q);
    fetch(`/api/admin/users?${params}`)
      .then((r) => r.json())
      .then((d: { users: UserRow[]; total: number }) => {
        setUsers(d.users);
        setTotal(d.total);
      })
      .catch(() => setUsers([]));
  }, [page, role, q]);

  useEffect(() => {
    const t = setTimeout(load, q ? 300 : 0);
    return () => clearTimeout(t);
  }, [load, q]);

  const changeRole = async (userId: string, newRole: string) => {
    setUsers((prev) => prev!.map((u) => (u.id === userId ? { ...u, role: newRole } : u)));
    await fetch("/api/admin/users", {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ userId, role: newRole }),
    });
  };

  const changePackage = async (userId: string, pkg: string) => {
    setUsers((prev) => prev!.map((u) => (u.id === userId ? { ...u, package: pkg, subscriptionStatus: pkg === "FREE" ? "NONE" : "ACTIVE" } : u)));
    await fetch("/api/admin/users", {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ userId, package: pkg }),
    });
  };

  const setLimit = async (userId: string, n: number) => {
    const prevLimit = users?.find((u) => u.id === userId)?.deviceLimit;
    setUsers((prev) => prev!.map((u) => (u.id === userId ? { ...u, deviceLimit: n } : u)));
    const r = await fetch("/api/admin/users", { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ userId, deviceLimit: n }) });
    if (!r.ok && prevLimit !== undefined) setUsers((prev) => prev!.map((u) => (u.id === userId ? { ...u, deviceLimit: prevLimit } : u)));
  };

  const resetDevices = async (userId: string) => {
    if (!window.confirm("Sign this account out of all devices?")) return;
    setUsers((prev) => prev!.map((u) => (u.id === userId ? { ...u, devices: 0 } : u)));
    await fetch("/api/admin/users", {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ userId, resetDevices: true }),
    });
  };

  return (
    <div>
      <PageHeader
        title="Users"
        description={`${total} accounts`}
        actions={
          <div className="flex gap-2">
            <Input
              placeholder="Search name or email…"
              value={q}
              onChange={(e) => {
                setQ(e.target.value);
                setPage(1);
              }}
              className="w-56"
              aria-label="Search users"
            />
            <Select
              value={role}
              onChange={(e) => {
                setRole(e.target.value);
                setPage(1);
              }}
              className="w-44"
              aria-label="Filter by role"
            >
              {ROLES.map((r) => (
                <option key={r} value={r}>{r || "All roles"}</option>
              ))}
            </Select>
          </div>
        }
      />

      {users === null ? (
        <LoadingSpinner />
      ) : (
        <>
          <div className="overflow-x-auto rounded-card border border-border bg-surface">
            <table className="w-full text-sm">
              <thead className="bg-surface-alt text-left text-xs uppercase tracking-wide text-text-muted">
                <tr>
                  <th className="px-4 py-3">User</th>
                  <th className="px-4 py-3">Role</th>
                  <th className="px-4 py-3">Package</th>
                  <th className="px-4 py-3">Subscription</th>
                  <th className="px-4 py-3">Devices</th>
                  <th className="px-4 py-3">School</th>
                  <th className="px-4 py-3">Institution</th>
                  <th className="px-4 py-3">Joined</th>
                </tr>
              </thead>
              <tbody>
                {users.map((u) => (
                  <tr key={u.id} className="border-t border-border">
                    <td className="px-4 py-3">
                      <p className="font-medium text-text-primary">{u.name ?? "—"}</p>
                      <p className="text-xs text-text-muted">{u.email}</p>
                    </td>
                    <td className="px-4 py-3">
                      <Select
                        value={u.role}
                        onChange={(e) => changeRole(u.id, e.target.value)}
                        className="h-9 w-44 text-xs"
                        aria-label={`Role for ${u.email}`}
                      >
                        {ROLES.filter(Boolean).map((r) => (
                          <option key={r} value={r}>{r}</option>
                        ))}
                      </Select>
                    </td>
                    <td className="px-4 py-3">
                      <Select
                        value={u.package}
                        onChange={(e) => changePackage(u.id, e.target.value)}
                        className="h-9 w-32 text-xs"
                        aria-label={`Plan for all subjects of ${u.email}`}
                      >
                        {[["FREE", "Free"], ["PREMIUM", "Plus"], ["PRO", "Pro"]].map(([v, l]) => (<option key={v} value={v}>{l}</option>))}
                      </Select>
                      {u.role === "STUDENT" && (
                        <button type="button" className="mt-1 block text-xs text-accent hover:underline" onClick={() => setPlansFor(plansFor === u.id ? null : u.id)}>
                          {plansFor === u.id ? "Hide subjects" : "Per subject"}
                        </button>
                      )}
                      {plansFor === u.id && <SubjectPlans userId={u.id} onChanged={load} />}
                    </td>
                    <td className="px-4 py-3">
                      <Badge variant={u.subscriptionStatus === "ACTIVE" ? "success" : u.subscriptionStatus === "TRIALING" ? "warning" : "muted"}>
                        {u.subscriptionStatus}
                      </Badge>
                    </td>
                    <td className="px-4 py-3">
                      <div className="flex items-center gap-2">
                        <Badge variant={u.deviceLimit > 0 && u.devices >= u.deviceLimit ? "warning" : "muted"}>{u.devices} / {u.deviceLimit > 0 ? u.deviceLimit : "∞"}</Badge>
                        <select
                          value={u.deviceLimit}
                          onChange={(e) => setLimit(u.id, Number(e.target.value))}
                          aria-label={`Device limit for ${u.email}`}
                          className="h-8 rounded-btn border border-border bg-surface px-1 text-xs text-text-primary"
                        >
                          {[1, 2, 3, 4, 5, 10, 25].map((n) => (<option key={n} value={n}>{n}</option>))}
                          <option value={0}>Unlimited</option>
                          {![0, 1, 2, 3, 4, 5, 10, 25].includes(u.deviceLimit) && <option value={u.deviceLimit}>{u.deviceLimit}</option>}
                        </select>
                        {u.devices > 0 && (
                          <button type="button" className="text-xs text-accent hover:underline" onClick={() => resetDevices(u.id)}>Reset</button>
                        )}
                      </div>
                    </td>
                    <td className="px-4 py-3 text-text-muted">{u.school ? (u.schoolCountry ? `${u.school} · ${u.schoolCountry}` : u.school) : "—"}</td>
                    <td className="px-4 py-3 text-text-muted">{u.institution?.name ?? "—"}</td>
                    <td className="px-4 py-3 text-text-muted">{format(new Date(u.createdAt), "d MMM yyyy")}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <div className="mt-4 flex items-center justify-between">
            <Button variant="outline" size="sm" disabled={page === 1} onClick={() => setPage(page - 1)}>
              Previous
            </Button>
            <span className="text-sm text-text-muted">
              Page {page} of {Math.max(1, Math.ceil(total / 50))}
            </span>
            <Button variant="outline" size="sm" disabled={page * 50 >= total} onClick={() => setPage(page + 1)}>
              Next
            </Button>
          </div>
        </>
      )}
    </div>
  );
}

/** Per-subject plan editor for one student (Free / Plus / Pro on each of their subjects). */
function SubjectPlans({ userId, onChanged }: { userId: string; onChanged: () => void }) {
  const [subs, setSubs] = useState<{ id: string; name: string; tier: string; viaStripe: boolean }[] | null>(null);
  const [err, setErr] = useState("");
  useEffect(() => {
    fetch(`/api/admin/users/plans?userId=${encodeURIComponent(userId)}`, { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: { subjects: typeof subs }) => setSubs(d.subjects))
      .catch(() => setErr("Could not load subjects."));
  }, [userId]);
  const set = async (subjectId: string, tier: string) => {
    setErr("");
    const r = await fetch("/api/admin/users/plans", { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ userId, subjectId, tier }) });
    if (!r.ok) return setErr("Could not change the plan.");
    setSubs((p) => p && p.map((s) => (s.id === subjectId ? { ...s, tier } : s)));
    onChanged();
  };
  if (err && !subs) return <p className="mt-2 text-xs text-error">{err}</p>;
  if (!subs) return <p className="mt-2 text-xs text-text-muted">Loading…</p>;
  if (!subs.length) return <p className="mt-2 text-xs text-text-muted">No subjects chosen yet.</p>;
  return (
    <div className="mt-2 space-y-1.5">
      {subs.map((s) => (
        <label key={s.id} className="flex items-center justify-between gap-2 text-xs text-text-body">
          <span className="min-w-0 truncate">{s.name}{s.viaStripe ? " (paid)" : ""}</span>
          <Select value={s.tier} onChange={(e) => set(s.id, e.target.value)} className="h-8 w-24 text-xs" aria-label={`Plan for ${s.name}`}>
            <option value="FREE">Free</option><option value="PLUS">Plus</option><option value="PRO">Pro</option>
          </Select>
        </label>
      ))}
      {err && <p className="text-xs text-error">{err}</p>}
    </div>
  );
}
