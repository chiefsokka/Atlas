"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { RefreshCw } from "lucide-react";
import { cn } from "@/lib/utils";

export interface G {
  text: string;
  /** shown under the date: what language, and what it means */
  note: string;
}

const hello = (lang: string) => `${lang} for "hello"`;

export function pool(hour: number): G[] {
  const tod = hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening";
  return [
    { text: tod, note: "English" },
    { text: "Hola", note: hello("Spanish") },
    { text: "Bonjour", note: hello("French") },
    { text: "Ciao", note: `${hello("Italian")} and "bye"` },
    { text: "Hallo", note: hello("German") },
    { text: "Olá", note: hello("Portuguese") },
    { text: "Namaste", note: "Hindi, \"I bow to you\"" },
    { text: "Assalamu alaikum", note: "Arabic, \"peace be upon you\"" },
    { text: "Shubho shokal", note: "Bengali for \"good morning\"" },
    { text: "Konnichiwa", note: hello("Japanese") },
    { text: "Annyeong", note: hello("Korean") },
    { text: "Nǐ hǎo", note: hello("Mandarin") },
    { text: "Merhaba", note: hello("Turkish") },
    { text: "Habari", note: "Swahili, \"what's the news?\"" },
    { text: "Shalom", note: "Hebrew, \"peace\"" },
    { text: "Sawubona", note: "Zulu, \"I see you\"" },
    { text: "Salaam", note: "Persian, \"peace\"" },
    { text: "Privet", note: hello("Russian") },
    { text: "Hej", note: hello("Swedish") },
    { text: "Kia ora", note: "Māori, \"be well\"" },
    { text: "Aloha", note: "Hawaiian, \"love and welcome\"" },
    { text: "Sawasdee", note: hello("Thai") },
    { text: "Xin chào", note: hello("Vietnamese") },
    { text: "Selamat pagi", note: "Indonesian for \"good morning\"" },
    { text: "Yassou", note: hello("Greek") },
    { text: "Dzień dobry", note: "Polish for \"good day\"" },
    { text: "Welcome back", note: "Atlas" },
    { text: "Ready to climb", note: "Atlas" },
    { text: "Hello there", note: "Pip says hi" },
  ];
}

/** Today's greeting. Different every visit (never the same twice running); tap it for another. */
export function Greeting({ name, hour }: { name: string; hour: number }) {
  const [g, setG] = useState<G | null>(null);
  const [tick, setTick] = useState(0);
  const last = useRef("");

  const roll = useCallback(() => {
    const list = pool(hour);
    let prev = last.current;
    if (!prev) { try { prev = sessionStorage.getItem("atlas-greet") ?? ""; } catch { /* ignore */ } }
    const options = list.filter((x) => x.text !== prev);
    const next = options[Math.floor(Math.random() * options.length)];
    last.current = next.text;
    try { sessionStorage.setItem("atlas-greet", next.text); } catch { /* ignore */ }
    setG(next);
    setTick((t) => t + 1);
  }, [hour]);

  useEffect(() => { roll(); }, [roll]);

  const text = g?.text ?? (hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening");
  return (
    <>
      <h1 className="font-display text-3xl text-text-primary sm:text-4xl">
        <button
          type="button"
          onClick={roll}
          title="Tap for another greeting"
          className="group -mx-1 rounded-lg px-1 text-left transition hover:bg-accent-light/60 focus-visible:outline focus-visible:outline-2 focus-visible:outline-accent"
        >
          <span key={tick} className="inline-block animate-[greet-in_0.45s_ease-out]">{text}</span>
          <span className="text-text-primary">, {name}</span>
        </button>
      </h1>
      {g && <p className="mt-1 text-xs text-text-muted">{g.note}</p>}
    </>
  );
}

interface Fact { fact: string; subject: string; fromPip: boolean }

/** A fresh Pip fun fact each time the student lands on Today. */
export function FunFact({ className }: { className?: string }) {
  const [f, setF] = useState<Fact | null>(null);
  const [loading, setLoading] = useState(true);
  const [failed, setFailed] = useState(false);
  const alive = useRef(true);

  const load = useCallback(() => {
    setLoading(true);
    let avoid = "";
    try { avoid = sessionStorage.getItem("atlas-fact") ?? ""; } catch { /* ignore */ }
    fetch(`/api/student/fun-fact?avoid=${encodeURIComponent(avoid)}`, { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject()))
      .then((d: Fact) => {
        if (!alive.current) return;
        setF(d);
        setFailed(false);
        try { sessionStorage.setItem("atlas-fact", d.fact.slice(0, 120)); } catch { /* ignore */ }
      })
      .catch(() => alive.current && setFailed(true))
      .finally(() => alive.current && setLoading(false));
  }, []);

  useEffect(() => {
    alive.current = true;
    load();
    return () => { alive.current = false; };
  }, [load]);

  if (failed && !f) return null;
  return (
    <aside className={cn("rounded-xl border border-border bg-surface px-4 py-3", className)} aria-label="Fun fact">
      <div className="flex items-center gap-2">
        <p className="text-xs font-semibold uppercase tracking-wide text-accent">
          {f?.fromPip === false ? "Fun fact" : "Pip's fun fact"}{f?.subject ? ` · ${f.subject}` : ""}
        </p>
        <button
          type="button"
          onClick={load}
          disabled={loading}
          title="Another fact"
          aria-label="Another fun fact"
          className="ml-auto grid h-7 w-7 place-items-center rounded-md text-text-muted transition hover:bg-accent-light hover:text-accent disabled:opacity-50"
        >
          <RefreshCw className={cn("h-3.5 w-3.5", loading && "animate-spin")} aria-hidden />
        </button>
      </div>
      {f && !loading ? (
        <p className="mt-1 text-sm leading-relaxed text-text-body">{f.fact}</p>
      ) : (
        <div className="mt-2 space-y-1.5" aria-busy="true">
          <div className="h-3 w-full animate-pulse rounded bg-border/60" />
          <div className="h-3 w-2/3 animate-pulse rounded bg-border/60" />
        </div>
      )}
    </aside>
  );
}
