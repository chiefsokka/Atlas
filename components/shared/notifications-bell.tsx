"use client";

import { useCallback, useRef, useState } from "react";
import Link from "next/link";
import { Bell } from "lucide-react";
import { formatDistanceToNow } from "date-fns";
import { Button } from "@/components/ui/button";
import { usePoll } from "@/lib/use-poll";

interface Notification {
  id: string;
  title: string;
  body?: string | null;
  href?: string | null;
  readAt?: string | null;
  createdAt: string;
}

export function NotificationsBell() {
  const [open, setOpen] = useState(false);
  const [items, setItems] = useState<Notification[]>([]);
  const [unread, setUnread] = useState(0);
  const unreadRef = useRef(0);

  const load = useCallback(
    () =>
      fetch("/api/notifications")
        .then((r) => (r.ok ? r.json() : null))
        .then((d: { notifications: Notification[]; unread: number } | null) => {
          if (!d) return false;
          const changed = d.unread !== unreadRef.current;
          setItems(d.notifications);
          setUnread(d.unread);
          unreadRef.current = d.unread;
          return changed;
        })
        .catch(() => false),
    [],
  );
  usePoll(load, 120_000, { maxMs: 300_000 });

  const markRead = () => {
    if (unread > 0) {
      fetch("/api/notifications", { method: "PATCH" }).catch(() => {});
      setUnread(0);
    }
  };

  return (
    <div className="relative">
      <Button
        variant="ghost"
        size="icon"
        className="rounded-full"
        aria-label={`Notifications${unread ? ` (${unread} unread)` : ""}`}
        onClick={() => {
          setOpen(!open);
          if (!open) markRead();
        }}
      >
        <Bell className="h-4 w-4" />
        {unread > 0 && (
          <span className="absolute right-1.5 top-1.5 h-2 w-2 rounded-full bg-error" aria-hidden />
        )}
      </Button>
      {open && (
        <>
          <div className="fixed inset-0 z-40" onClick={() => setOpen(false)} aria-hidden />
          <div className="lg lg-pop absolute right-0 z-50 mt-3 w-80 max-w-[calc(100vw-2rem)] rounded-[22px] p-2">
            <p className="px-3 py-2 text-xs font-semibold uppercase tracking-wide text-text-muted">
              Notifications
            </p>
            {items.length === 0 ? (
              <p className="px-3 py-4 text-sm text-text-muted">Nothing yet.</p>
            ) : (
              <ul className="max-h-80 space-y-1 overflow-y-auto">
                {items.map((n) => (
                  <li key={n.id}>
                    <Link
                      href={n.href ?? "#"}
                      onClick={() => setOpen(false)}
                      className="block rounded-btn px-3 py-2 hover:bg-surface-alt"
                    >
                      <p className="text-sm font-medium text-text-primary">{n.title}</p>
                      {n.body && <p className="truncate text-xs text-text-muted">{n.body}</p>}
                      <p className="mt-0.5 text-[11px] text-text-muted">
                        {formatDistanceToNow(new Date(n.createdAt), { addSuffix: true })}
                      </p>
                    </Link>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </>
      )}
    </div>
  );
}
