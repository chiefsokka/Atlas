"use client";

import { Children, Fragment, forwardRef, isValidElement, useCallback, useEffect, useId, useMemo, useRef, useState } from "react";
import type { ReactElement, ReactNode } from "react";
import { createPortal } from "react-dom";
import { Check, ChevronDown } from "lucide-react";
import { cn } from "@/lib/utils";

export interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {}

const Input = forwardRef<HTMLInputElement, InputProps>(({ className, type, ...props }, ref) => (
  <input
    type={type}
    className={cn(
      "cu-input flex h-10 w-full rounded-btn border border-border bg-surface px-3 py-2 text-sm text-text-primary placeholder:text-text-muted disabled:cursor-not-allowed disabled:opacity-50",
      className
    )}
    ref={ref}
    {...props}
  />
));
Input.displayName = "Input";

const Textarea = forwardRef<HTMLTextAreaElement, React.TextareaHTMLAttributes<HTMLTextAreaElement>>(
  ({ className, ...props }, ref) => (
    <textarea
      className={cn(
        "flex min-h-[100px] w-full rounded-btn border border-border bg-surface px-3 py-2 text-sm text-text-primary placeholder:text-text-muted disabled:cursor-not-allowed disabled:opacity-50",
        className
      )}
      ref={ref}
      {...props}
    />
  )
);
Textarea.displayName = "Textarea";

const Label = forwardRef<HTMLLabelElement, React.LabelHTMLAttributes<HTMLLabelElement>>(
  ({ className, ...props }, ref) => (
    // eslint-disable-next-line jsx-a11y/label-has-associated-control
    <label ref={ref} className={cn("text-sm font-medium text-text-primary", className)} {...props} />
  )
);
Label.displayName = "Label";

/* ── Select ───────────────────────────────────────────────────────────────────────────
   A drop-in replacement for <select>: same props, same <option>/<optgroup> children, same onChange(e.target.value).
   The list is our own glass menu instead of the browser's, so it matches the rest of the UI and keeps its contrast. */

type Item = { kind: "option"; value: string; label: string; disabled: boolean } | { kind: "group"; label: string };

function collect(nodes: ReactNode, out: Item[]) {
  Children.forEach(nodes, (child) => {
    if (!isValidElement(child)) return;
    const el = child as ReactElement<{ children?: ReactNode; value?: unknown; label?: string; disabled?: boolean }>;
    if (el.type === Fragment) return collect(el.props.children, out);
    if (el.type === "optgroup") {
      out.push({ kind: "group", label: String(el.props.label ?? "") });
      return collect(el.props.children, out);
    }
    if (el.type === "option") {
      const text = Children.toArray(el.props.children).join("");
      out.push({ kind: "option", value: el.props.value === undefined ? text : String(el.props.value), label: text, disabled: !!el.props.disabled });
    }
  });
}

type SelectProps = Omit<React.SelectHTMLAttributes<HTMLSelectElement>, "onChange" | "value" | "defaultValue"> & {
  value?: string | number | readonly string[];
  defaultValue?: string | number;
  onChange?: (e: { target: { value: string; name?: string }; currentTarget: { value: string; name?: string } }) => void;
};

const Select = forwardRef<HTMLButtonElement, SelectProps>(
  ({ className, children, value, defaultValue, onChange, disabled, id, name, required, ...rest }, ref) => {
    const items = useMemo(() => { const o: Item[] = []; collect(children, o); return o; }, [children]);
    const options = items.filter((i): i is Extract<Item, { kind: "option" }> => i.kind === "option");
    const [inner, setInner] = useState<string>(defaultValue !== undefined ? String(defaultValue) : options[0]?.value ?? "");
    const current = value !== undefined ? String(value) : inner;
    const selected = options.find((o) => o.value === current) ?? (value === undefined ? options[0] : undefined);

    const [open, setOpen] = useState(false);
    const [active, setActive] = useState(-1);
    const [pos, setPos] = useState<{ left: number; top?: number; bottom?: number; width: number; max: number } | null>(null);
    const btn = useRef<HTMLButtonElement | null>(null);
    const menu = useRef<HTMLDivElement | null>(null);
    const typed = useRef({ s: "", t: 0 });
    const uid = useId();

    const setRefs = (el: HTMLButtonElement | null) => {
      btn.current = el;
      if (typeof ref === "function") ref(el);
      else if (ref) (ref as React.MutableRefObject<HTMLButtonElement | null>).current = el;
    };

    const place = useCallback(() => {
      const el = btn.current;
      if (!el) return;
      const r = el.getBoundingClientRect();
      const vh = window.innerHeight;
      const below = vh - r.bottom - 12;
      const above = r.top - 12;
      const flip = below < 220 && above > below;
      const width = Math.max(r.width, 176);
      const left = Math.min(Math.max(8, r.left), Math.max(8, window.innerWidth - width - 8));
      setPos(flip ? { left, bottom: vh - r.top + 6, width, max: Math.min(340, above) } : { left, top: r.bottom + 6, width, max: Math.min(340, below) });
    }, []);

    const close = useCallback(() => { setOpen(false); setActive(-1); }, []);

    const choose = (v: string) => {
      if (value === undefined) setInner(v);
      onChange?.({ target: { value: v, name }, currentTarget: { value: v, name } });
      close();
      btn.current?.focus();
    };

    const openMenu = () => {
      if (disabled) return;
      place();
      setActive(Math.max(0, options.findIndex((o) => o.value === current)));
      setOpen(true);
    };

    useEffect(() => {
      if (!open) return;
      const onDown = (e: MouseEvent | TouchEvent) => {
        const t = e.target as Node;
        if (menu.current?.contains(t) || btn.current?.contains(t)) return;
        close();
      };
      const onMove = (e: Event) => { if (!(e.target instanceof Node && menu.current?.contains(e.target))) close(); };
      document.addEventListener("mousedown", onDown);
      document.addEventListener("touchstart", onDown);
      window.addEventListener("resize", close);
      window.addEventListener("scroll", onMove, true);
      return () => {
        document.removeEventListener("mousedown", onDown);
        document.removeEventListener("touchstart", onDown);
        window.removeEventListener("resize", close);
        window.removeEventListener("scroll", onMove, true);
      };
    }, [open, close]);

    // keep the highlighted row in view
    useEffect(() => {
      if (!open || active < 0) return;
      menu.current?.querySelector<HTMLElement>(`[data-i="${active}"]`)?.scrollIntoView({ block: "nearest" });
    }, [open, active]);

    const step = (dir: 1 | -1, from: number) => {
      let i = from;
      for (let n = 0; n < options.length; n++) {
        i = (i + dir + options.length) % options.length;
        if (!options[i].disabled) return i;
      }
      return from;
    };

    const onKey = (e: React.KeyboardEvent) => {
      if (disabled) return;
      if (!open) {
        if (["ArrowDown", "ArrowUp", "Enter", " "].includes(e.key)) { e.preventDefault(); openMenu(); }
        return;
      }
      if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); close(); }
      else if (e.key === "ArrowDown") { e.preventDefault(); setActive((a) => step(1, a)); }
      else if (e.key === "ArrowUp") { e.preventDefault(); setActive((a) => step(-1, a)); }
      else if (e.key === "Home") { e.preventDefault(); setActive(0); }
      else if (e.key === "End") { e.preventDefault(); setActive(options.length - 1); }
      else if (e.key === "Enter" || e.key === " ") { e.preventDefault(); if (options[active] && !options[active].disabled) choose(options[active].value); }
      else if (e.key === "Tab") close();
      else if (e.key.length === 1) {
        const now = Date.now();
        typed.current.s = now - typed.current.t > 700 ? e.key.toLowerCase() : typed.current.s + e.key.toLowerCase();
        typed.current.t = now;
        const hit = options.findIndex((o) => o.label.toLowerCase().startsWith(typed.current.s));
        if (hit >= 0) setActive(hit);
      }
    };

    let optIndex = -1;
    const menuNode =
      open && pos && typeof document !== "undefined"
        ? createPortal(
            <div
              ref={menu}
              id={`${uid}-list`}
              role="listbox"
              aria-label={rest["aria-label"]}
              className="no-glass lg-pop fixed z-[400] overflow-y-auto overscroll-contain rounded-2xl border p-1.5 [scrollbar-width:thin]"
              style={{
                left: pos.left,
                top: pos.top,
                bottom: pos.bottom,
                width: pos.width,
                maxHeight: pos.max,
                transformOrigin: pos.bottom !== undefined ? "bottom left" : "top left",
                background: "linear-gradient(160deg, rgb(var(--color-surface) / 0.94), rgb(var(--color-bg) / 0.9))",
                borderColor: "rgb(var(--lg-edge) / 0.35)",
                backdropFilter: "blur(22px) saturate(1.6)",
                WebkitBackdropFilter: "blur(22px) saturate(1.6)",
                boxShadow: "0 1px 0 rgb(255 255 255 / 0.14) inset, 0 24px 48px -16px rgb(0 0 0 / 0.55), 0 4px 12px -4px rgb(0 0 0 / 0.3)",
              }}
            >
              {items.map((it, k) => {
                if (it.kind === "group") return (
                  <div key={`g${k}`} role="presentation" className="px-3 pb-1 pt-2.5 text-[11px] font-semibold uppercase tracking-wide text-text-muted">{it.label}</div>
                );
                optIndex += 1;
                const i = optIndex;
                const on = it.value === current;
                return (
                  <div
                    key={`o${k}`}
                    id={`${uid}-o${i}`}
                    data-i={i}
                    role="option"
                    aria-selected={on}
                    aria-disabled={it.disabled || undefined}
                    onMouseEnter={() => !it.disabled && setActive(i)}
                    onClick={() => !it.disabled && choose(it.value)}
                    className={cn(
                      "flex min-h-[40px] cursor-pointer items-center gap-2 rounded-xl px-3 py-2 text-sm transition-colors",
                      it.disabled ? "cursor-not-allowed opacity-40" : active === i ? "bg-accent/25 text-text-primary" : "text-text-primary",
                      on && "font-medium"
                    )}
                  >
                    <span className="min-w-0 flex-1 break-words">{it.label || " "}</span>
                    {on && <Check className="h-4 w-4 shrink-0 text-accent" aria-hidden />}
                  </div>
                );
              })}
            </div>,
            document.body
          )
        : null;

    return (
      <>
        <button
          {...(rest as React.ButtonHTMLAttributes<HTMLButtonElement>)}
          ref={setRefs}
          type="button"
          id={id}
          disabled={disabled}
          role="combobox"
          aria-haspopup="listbox"
          aria-expanded={open}
          aria-controls={open ? `${uid}-list` : undefined}
          aria-activedescendant={open && active >= 0 ? `${uid}-o${active}` : undefined}
          onClick={() => (open ? close() : openMenu())}
          onKeyDown={onKey}
          className={cn(
            "flex h-10 w-full items-center justify-between gap-2 rounded-btn border border-border bg-surface px-3 py-2 text-left text-sm text-text-primary transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent/50 disabled:cursor-not-allowed disabled:opacity-50",
            open && "border-accent",
            className
          )}
        >
          <span className={cn("min-w-0 flex-1 truncate", !selected && "text-text-muted")}>{selected?.label ?? "Select…"}</span>
          <ChevronDown className={cn("h-4 w-4 shrink-0 text-text-muted transition-transform", open && "rotate-180")} aria-hidden />
        </button>
        {name && <input type="hidden" name={name} value={current} required={required} />}
        {menuNode}
      </>
    );
  }
);
Select.displayName = "Select";

export { Input, Textarea, Label, Select };
