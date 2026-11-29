"use client";

import { useEffect, useState } from "react";
import { Download } from "lucide-react";

/**
 * Makes the admin portal installable as its own app (own icon, no browser bars) on phone, tablet and computer.
 * It only adds the manifest while an admin page is open, so the rest of the site is not affected, and shows a small
 * "Install admin app" button when the browser offers installation. No service worker: admin data is never cached offline.
 */
interface InstallEvent extends Event {
  prompt: () => Promise<void>;
  userChoice: Promise<{ outcome: "accepted" | "dismissed" }>;
}

export function AdminApp() {
  const [ev, setEv] = useState<InstallEvent | null>(null);
  const [installed, setInstalled] = useState(false);

  useEffect(() => {
    const added: HTMLElement[] = [];
    const add = (tag: string, attrs: Record<string, string>) => {
      const el = document.createElement(tag);
      for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
      document.head.appendChild(el);
      added.push(el);
    };
    add("link", { rel: "manifest", href: "/admin.webmanifest" });
    add("link", { rel: "apple-touch-icon", href: "/brand/admin-192.png" });
    add("meta", { name: "apple-mobile-web-app-capable", content: "yes" });
    add("meta", { name: "mobile-web-app-capable", content: "yes" });
    add("meta", { name: "apple-mobile-web-app-title", content: "Atlas Admin" });

    const onPrompt = (e: Event) => { e.preventDefault(); setEv(e as InstallEvent); };
    const onInstalled = () => { setInstalled(true); setEv(null); };
    window.addEventListener("beforeinstallprompt", onPrompt);
    window.addEventListener("appinstalled", onInstalled);
    if (window.matchMedia("(display-mode: standalone)").matches) setInstalled(true);
    return () => {
      added.forEach((el) => el.remove());
      window.removeEventListener("beforeinstallprompt", onPrompt);
      window.removeEventListener("appinstalled", onInstalled);
    };
  }, []);

  if (!ev || installed) return null;
  return (
    <button
      type="button"
      onClick={async () => { await ev.prompt(); await ev.userChoice.catch(() => null); setEv(null); }}
      className="fixed bottom-4 right-4 z-40 inline-flex items-center gap-2 rounded-full bg-accent px-4 py-2.5 text-sm font-semibold text-white shadow-lg transition hover:opacity-90"
    >
      <Download className="h-4 w-4" aria-hidden /> Install admin app
    </button>
  );
}
