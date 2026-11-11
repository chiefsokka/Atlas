"use client";

import { RichText } from "@/components/shared/rich-text";
import { useEffect, useRef, useState } from "react";
import { Send, Trash2 } from "lucide-react";
import { PageHeader } from "@/components/shared/page-header";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/input";
import { Mascot } from "@/components/shared/mascot";
import { usePaywall } from "@/components/shared/paywall-modal";
import { cn } from "@/lib/utils";

interface Message { id: string; role: "USER" | "ASSISTANT"; content: string }

const STARTERS = [
  "Explain a topic I find hard",
  "Quiz me with 3 questions",
  "How do I reach a 7 in Criterion D?",
  "Help me plan my revision this week",
];

export default function AiAssistantPage() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [streaming, setStreaming] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const bottomRef = useRef<HTMLDivElement>(null);
  const showPaywall = usePaywall((s) => s.show);

  useEffect(() => {
    fetch("/api/ai/chat")
      .then((r) => (r.ok ? r.json() : { messages: [] }))
      .then((d: { messages: Message[] }) => setMessages(d.messages))
      .catch(() => {});
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const send = async (override?: string) => {
    const text = (override ?? input).trim();
    if (!text || streaming) return;
    setInput("");
    setError(null);
    setStreaming(true);
    const stamp = Date.now();
    setMessages((m) => [
      ...m,
      { id: `u-${stamp}`, role: "USER", content: text },
      { id: `a-${stamp}`, role: "ASSISTANT", content: "" },
    ]);

    try {
      const res = await fetch("/api/ai/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text }),
      });
      if (!res.ok) {
        const body = (await res.json().catch(() => ({}))) as { error?: string; paywalled?: boolean };
        if (body.paywalled) showPaywall();
        throw new Error(body.error ?? "Request failed");
      }
      const reader = res.body?.getReader();
      const decoder = new TextDecoder();
      if (reader) {
        for (;;) {
          const { done, value } = await reader.read();
          if (done) break;
          const chunk = decoder.decode(value, { stream: true });
          setMessages((m) => {
            const copy = [...m];
            const last = copy[copy.length - 1];
            copy[copy.length - 1] = { ...last, content: last.content + chunk };
            return copy;
          });
        }
      }
    } catch (e) {
      setError((e as Error).message);
      setMessages((m) => m.slice(0, -2)); // drop the unanswered exchange; the text is put back to retry
      setInput(text);
    } finally {
      setStreaming(false);
    }
  };

  const clear = async () => {
    if (!messages.length || streaming) return;
    if (!window.confirm("Clear this conversation? This cannot be undone.")) return;
    await fetch("/api/ai/chat", { method: "DELETE" }).catch(() => {});
    setMessages([]);
  };

  return (
    <div className="flex h-[calc(100dvh-8.5rem)] min-h-[480px] flex-col">
      <PageHeader
        title="AI Tutor"
        description="Ask about any MYP topic. Your tutor explains step by step and checks your understanding."
        actions={
          <button
            type="button"
            onClick={clear}
            disabled={!messages.length || streaming}
            className="flex items-center gap-1.5 text-sm text-text-muted hover:text-text-primary disabled:opacity-40"
          >
            <Trash2 className="h-4 w-4" aria-hidden /> New chat
          </button>
        }
      />

      <div className="flex-1 space-y-4 overflow-y-auto rounded-card border border-border bg-surface p-4" aria-live="polite">
        {messages.length === 0 && (
          <div className="flex h-full flex-col items-center justify-center text-center">
            <Mascot pose="wave" float className="w-28" />
            <h2 className="mt-3 font-display text-2xl text-text-primary">Hi, I&apos;m Pip. What are we studying?</h2>
            <p className="mt-1 max-w-sm text-sm text-text-muted">
              I know the MYP criteria and your subjects. Try one of these, or ask anything.
            </p>
            <div className="mt-5 flex flex-wrap justify-center gap-2">
              {STARTERS.map((s) => (
                <button
                  key={s}
                  type="button"
                  onClick={() => void send(s)}
                  className="rounded-btn border border-border bg-bg px-3 py-2 text-sm text-text-body transition-colors hover:border-accent hover:text-text-primary"
                >
                  {s}
                </button>
              ))}
            </div>
          </div>
        )}
        {messages.map((m) => (
          <div key={m.id} className={cn("flex items-end gap-2", m.role === "USER" && "justify-end")}>
            {m.role === "ASSISTANT" && (
              <Mascot pose={streaming && !m.content ? "think" : "idle"} className="mb-0.5 w-8 shrink-0" />
            )}
            <div
              className={cn(
                "max-w-[85%] rounded-card px-4 py-2.5 text-sm leading-relaxed",
                m.role === "USER"
                  ? "rounded-br-sm bg-accent text-white"
                  : "rounded-bl-sm bg-surface-alt text-text-body"
              )}
            >
              {m.role === "USER" ? <span className="whitespace-pre-wrap">{m.content}</span> : m.content ? <RichText text={m.content} /> : streaming ? "Thinking…" : ""}
            </div>
          </div>
        ))}
        <div ref={bottomRef} />
      </div>

      {error && (
        <p className="mt-2 text-sm text-error" role="alert">
          {error}
        </p>
      )}

      <form
        onSubmit={(e) => {
          e.preventDefault();
          void send();
        }}
        className="mt-3 flex items-end gap-2"
      >
        <Textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              void send();
            }
          }}
          placeholder="Ask your tutor… (Enter to send, Shift+Enter for a new line)"
          className="min-h-[52px]"
          aria-label="Message the AI tutor"
        />
        <Button type="submit" size="icon" loading={streaming} disabled={!input.trim()} aria-label="Send message">
          <Send className="h-4 w-4" />
        </Button>
      </form>
    </div>
  );
}
