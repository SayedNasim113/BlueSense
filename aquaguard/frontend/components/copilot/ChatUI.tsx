"use client";
/**
 * BlueSense AI chat, shared by the Copilot page, the floating panel and the Map Assistant. Answers stream from
 * /api/copilot/stream through the unchanged server pipeline (read-only tools, grounding, guardrails, limits). The
 * chat shows which data each answer used, flags numbers that could not be matched, and explains problems in plain
 * words. Greetings and thanks get fixed friendly replies without the language model (server side; in the browser only
 * while the API is unreachable). Conversations live in lib/store/chat.ts.
 */
import { AlertTriangle, Bot, Check, CircleSlash, Copy, Loader2, MessageSquarePlus, RotateCcw, Send, Square, User, Wrench } from "lucide-react";
import Link from "next/link";
import { type KeyboardEvent, useEffect, useRef, useState } from "react";
import { api } from "@/lib/api/client";
import { useApi } from "@/lib/api/useApi";
import { fmtNumber } from "@/lib/format";
import { getLocale, tr } from "@/lib/i18n";
import { useAppStore } from "@/lib/store";
import { applyEvent, type Msg, useChatStore } from "@/lib/store/chat";
import type { CopilotMapContext, CopilotToolCall } from "@/lib/types/contract";

export { applyEvent };
export type { Msg };

/** Starter questions per interface language (the Bengali list is written for Bengali users, not translated). */
const STARTERS = {
  en: ["How much water is available in my area?", "Will there be a water shortage next month?", "When should I irrigate my crops?",
       "How can I save water?", "Explain my district's water risk.", "What can BlueSense do?"],
  bn: ["আমার এলাকায় পানির অবস্থা কেমন?", "আগামী মাসে কি পানির সংকট হবে?", "ফসলে কখন সেচ দেওয়া উচিত?",
       "কীভাবে পানি সাশ্রয় করতে পারি?", "আমার জেলার পানি সংকটের ঝুঁকি কতটুকু?", "BlueSense কীভাবে আমাকে সাহায্য করতে পারে?"],
};
const FOLLOW_UPS = {
  en: ["Explain it more simply", "What should I do now?", "What about next month?"],
  bn: ["আরও সহজ করে বলুন", "এখন আমার কী করা উচিত?", "আগামী মাসে কেমন হবে?"],
};
const WELCOME = {
  en: "Hi there! 👋 I'm BlueSense AI, your friendly water assistant. Ask me about water, farming, irrigation, or future water risks. You can talk to me in English, বাংলা, or Banglish. How can I help you today?",
  bn: "স্বাগতম! 👋 আমি BlueSense AI, আপনার পানি বিষয়ক সহকারী। পানি, কৃষি, সেচ বা ভবিষ্যতের পানি সংকট সম্পর্কে সহজ ভাষায় জানতে আমাকে প্রশ্ন করুন।",
};

/** Tool names as shown to people (English source; translated where shown). */
export const TOOL_LABEL: Record<string, string> = {
  get_current_weather: "Current weather", get_weather_forecast: "Weather forecast", get_dashboard_kpis: "Dashboard KPIs",
  get_division_indicators: "Division indicators", get_water_statistics: "AQUASTAT statistics",
  get_national_water_budget: "National water budget", get_groundwater_trend: "GRACE storage trend", get_alerts: "Alerts",
  get_prediction: "ML prediction", estimate_irrigation: "Irrigation estimate", run_what_if: "What-if run",
  get_regional_intelligence: "Regional analysis", compare_divisions: "Division comparison",
  compare_periods: "Period comparison", search_docs: "BlueSense documentation",
};
const MODULE_PATH: Record<string, string> = {
  "Command Center": "/command-center", "Water Budget": "/water-budget", "Water Explorer": "/explorer",
  "Prediction Lab": "/prediction-lab", "Smart Irrigation": "/irrigation", "What-if": "/what-if",
};

const NO_MSGS: Msg[] = [];
const OUTAGE = "I'm having a little trouble connecting right now. Please try again in a moment. You can still explore BlueSense's water dashboards and available predictions.";

/** A plain-language explanation of a failed answer; technical details stay available on request. */
export function friendlyError(m: Pick<Msg, "errorCode" | "errorStatus" | "error">): { text: string; detailVisible: boolean } {
  const code = m.errorCode ?? "";
  if (code === "stopped") return { text: tr("Stopped."), detailVisible: false };
  if (code === "not_configured") {
    return { text: tr("AI answers are switched off on this server right now, so I can only chat. You can still explore BlueSense's water dashboards and available predictions."), detailVisible: false };
  }
  if (["quota_exhausted", "llm_rate_limited", "site_daily_limit", "rate_limited", "daily_limit", "busy"].includes(code) || m.errorStatus === 429) {
    return { text: tr("Many questions are being asked right now, so I need a short break. Please try again a little later."), detailVisible: true };
  }
  // an outage is a connection or provider problem; other errors (e.g. a refusal) keep their own message visible
  const unreachable = !code && m.errorStatus !== undefined && (m.errorStatus === 0 || m.errorStatus >= 500);
  if (["network", "llm_unavailable", "llm_timeout", "llm_auth", "llm_config"].includes(code) || unreachable) {
    return { text: tr(OUTAGE), detailVisible: false };
  }
  return { text: tr("I couldn't answer that one."), detailVisible: true };
}

function ToolChips({ tools }: { tools: CopilotToolCall[] }) {
  return (
    <div className="mt-2">
      <p className="text-[11px] font-medium uppercase tracking-wide text-muted">{tr("Sources")}</p>
      <ul className="mt-1 flex flex-wrap gap-1.5" aria-label={tr("Data looked up")}>
        {tools.map((t, i) => {
          const where = typeof t.input?.region === "string" ? ` · ${t.input.region}` : "";
          const label = `${tr(TOOL_LABEL[t.name] ?? t.name)}${where}`;
          const icon = t.status === "running" ? <Loader2 size={12} className="animate-spin" aria-hidden /> : t.status === "error" ? <CircleSlash size={12} aria-hidden /> : <Wrench size={12} aria-hidden />;
          const cls = `inline-flex items-center gap-1 rounded-full border px-2 py-0.5 text-[11.5px] ${t.status === "error" ? "border-risk/40 text-[#b42318]" : "border-border text-muted"}`;
          const body = <>{icon}{label}{t.dataKind?.length ? ` · ${t.dataKind.join(", ")}` : ""}{t.status === "error" ? ` · ${tr("failed")}` : ""}</>;
          return (
            <li key={i}>
              {t.module && MODULE_PATH[t.module] && t.status === "done"
                ? <Link href={MODULE_PATH[t.module]} className={`${cls} hover:border-primary hover:text-primary`} title={tr("Open {module}", { module: tr(t.module) })}>{body}</Link>
                : <span className={cls}>{body}</span>}
            </li>
          );
        })}
      </ul>
    </div>
  );
}

function Typing({ tools }: { tools?: CopilotToolCall[] }) {
  const looking = tools?.some((t) => t.status === "running");
  return (
    <p className="flex items-center gap-2 text-[12.5px] text-muted" role="status">
      <span className="inline-flex gap-1" aria-hidden>
        {[0, 150, 300].map((d) => <span key={d} className="h-1.5 w-1.5 animate-bounce rounded-full bg-primary/70" style={{ animationDelay: `${d}ms` }} />)}
      </span>
      {looking ? tr("Looking up BlueSense data…") : tr("BlueSense AI is typing…")}
    </p>
  );
}

function Avatar({ role }: { role: Msg["role"] }) {
  return role === "assistant"
    ? <span className="mt-0.5 grid h-7 w-7 shrink-0 place-items-center rounded-full bg-gradient-to-br from-primary to-[#38bdf8] text-white shadow-sm"><Bot size={15} aria-hidden /></span>
    : <span className="mt-0.5 grid h-7 w-7 shrink-0 place-items-center rounded-full bg-bg text-muted"><User size={15} aria-hidden /></span>;
}

function CopyButton({ text }: { text: string }) {
  const [done, setDone] = useState(false);
  async function copy() {
    try {
      await navigator.clipboard.writeText(text);
      setDone(true);
      setTimeout(() => setDone(false), 1500);
    } catch { /* clipboard not available: nothing to do */ }
  }
  return (
    <button type="button" onClick={copy} aria-label={done ? tr("Copied") : tr("Copy answer")} title={done ? tr("Copied") : tr("Copy answer")}
            className="rounded p-1 text-muted hover:bg-bg hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary">
      {done ? <Check size={13} aria-hidden /> : <Copy size={13} aria-hidden />}
    </button>
  );
}

function Chips({ items, onPick, label }: { items: string[]; onPick: (s: string) => void; label: string }) {
  return (
    <div className="flex flex-wrap gap-1.5 pl-9" role="group" aria-label={label}>
      {items.map((s) => (
        <button key={s} type="button" onClick={() => onPick(s)}
                className="rounded-full border border-border bg-white px-2.5 py-1 text-left text-[12.5px] font-bangla text-ink transition hover:border-primary hover:text-primary focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary">
          {s}
        </button>
      ))}
    </div>
  );
}

export function ChatUI({ compact = false, suggestions, intro, context = null, region: regionProp, idPrefix }: {
  compact?: boolean;
  /** Suggested first questions (default: the general starter list in the interface language). */
  suggestions?: string[];
  /** Welcome text (default: the BlueSense AI welcome in the interface language). */
  intro?: string;
  /** Map selection sent to the backend as validated app context (Water Explorer). */
  context?: CopilotMapContext | null;
  /** Region id for the backend (default: the global region). */
  region?: string;
  /** Unique id prefix when more than one chat is on a page (also gives the chat its own conversation). */
  idPrefix?: string;
} = {}) {
  const globalRegion = useAppStore((s) => s.selectedRegion) || "bd";
  const region = regionProp ?? globalRegion;
  const lang = getLocale();
  const scope = idPrefix ?? "main";
  const status = useApi("copilot-status", api.copilotStatus);
  const msgs = useChatStore((s) => s.chats[scope] ?? NO_MSGS);
  const busy = useChatStore((s) => !!s.busy[scope]);
  const { hydrate, send, regenerate, stop, reset } = useChatStore.getState();
  const [input, setInput] = useState("");
  const list = useRef<HTMLDivElement>(null);
  const box = useRef<HTMLTextAreaElement>(null);
  const stick = useRef(true);
  const notConfigured = status.data?.status === "not_configured";
  const inputId = idPrefix ? `${idPrefix}-input` : compact ? "copilot-input-panel" : "copilot-input";
  const noteId = `${inputId}-status`;
  const opts = { region, context };

  useEffect(() => { hydrate(scope); }, [hydrate, scope]);
  useEffect(() => {
    // follow new text only while the reader is at the bottom; scroll the list, never the page
    const el = list.current;
    if (el && stick.current) el.scrollTo({ top: el.scrollHeight, behavior: "smooth" });
  }, [msgs]);
  useEffect(() => {
    const el = box.current;
    if (!el) return;
    el.style.height = "auto";
    el.style.height = `${Math.min(el.scrollHeight, 140)}px`;
  }, [input]);

  function submit(text: string) {
    if (!text.trim() || busy) return;
    stick.current = true;
    setInput("");
    void send(scope, text, opts);
  }
  function onKeyDown(e: KeyboardEvent<HTMLTextAreaElement>) {
    if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) {
      e.preventDefault();
      submit(input);
    } else if (e.key === "Escape" && busy) {
      stop(scope);
    }
  }

  const starters = (suggestions ?? STARTERS[lang]).slice(0, compact ? 4 : 6);
  const last = msgs[msgs.length - 1];
  const showStarters = !busy && (msgs.length === 0 || (last?.role === "assistant" && (last.kind === "smalltalk" || last.kind === "offline")));
  const showFollowUps = !busy && last?.role === "assistant" && last.kind === "llm" && !last.error && !!last.content;
  const lastAssistant = msgs.map((m) => m.role).lastIndexOf("assistant");

  return (
    <div className="flex h-full min-h-0 flex-col">
      <div ref={list} className="min-h-0 flex-1 space-y-3 overflow-y-auto p-3" aria-live="polite" aria-busy={busy}
           onScroll={(e) => { const el = e.currentTarget; stick.current = el.scrollHeight - el.scrollTop - el.clientHeight < 60; }}>
        {notConfigured && (
          <p id={noteId} role="status" className="rounded-lg border border-warning/40 bg-[#fff6e5] px-3 py-2 text-[12.5px] text-ink">
            {tr("AI answers are switched off on this server right now, so I can only chat. You can still explore BlueSense's water dashboards and available predictions.")}
          </p>
        )}
        <div className="flex gap-2">
          <Avatar role="assistant" />
          <div className="max-w-[85%] rounded-2xl rounded-tl-sm border border-border bg-white px-3 py-2 text-[13.5px] leading-relaxed text-ink shadow-sm">
            <p className="whitespace-pre-wrap font-bangla">{intro ?? WELCOME[lang]}</p>
          </div>
        </div>
        {msgs.map((m, i) => {
          const err = m.error ? friendlyError(m) : null;
          const details = m.error && err && !err.detailVisible && m.errorCode !== "stopped" && m.errorCode !== "not_configured";
          return (
            <div key={m.id ?? i} className={`flex gap-2 ${m.role === "user" ? "justify-end" : ""}`} data-testid={m.role === "assistant" ? "copilot-answer" : undefined}>
              {m.role === "assistant" && <Avatar role="assistant" />}
              <div className={`min-w-0 max-w-[85%] ${m.role === "user" ? "" : "flex-1 sm:flex-none"}`}>
                <div className={`rounded-2xl px-3 py-2 text-[13.5px] leading-relaxed shadow-sm ${m.role === "user" ? "rounded-tr-sm bg-primary text-white" : "rounded-tl-sm border border-border bg-white text-ink"}`}>
                  {m.content && <p className="whitespace-pre-wrap break-words font-bangla">{m.content}{m.streaming && <span className="ml-0.5 inline-block h-3.5 w-1.5 animate-pulse bg-primary/60 align-middle" aria-hidden />}</p>}
                  {m.streaming && !m.content && <Typing tools={m.tools} />}
                  {!!m.tools?.length && <ToolChips tools={m.tools} />}
                  {!!m.unverified?.length && (
                    <p className="mt-2 flex items-start gap-1.5 rounded-md bg-[#fff6e5] px-2 py-1 text-[12px] text-[#8a4b00]">
                      <AlertTriangle size={13} className="mt-0.5 shrink-0" aria-hidden />
                      {tr("Check {numbers}: not found in the data the Copilot looked up.", { numbers: m.unverified.map((n) => fmtNumber(n)).join(", ") })}
                    </p>
                  )}
                  {err && (
                    <div className="mt-1 text-[12.5px]">
                      <p className={m.errorCode === "stopped" ? "text-muted" : "text-[#8a4b00]"}>{err.text}</p>
                      {err.detailVisible && <p className="mt-1 whitespace-pre-wrap text-muted">{m.error}</p>}
                      {details && (
                        <details className="mt-1 text-muted">
                          <summary className="cursor-pointer text-[11.5px]">{tr("Technical details")}</summary>
                          <p className="mt-1 whitespace-pre-wrap text-[11.5px]">{m.error}</p>
                        </details>
                      )}
                    </div>
                  )}
                  {m.model && m.kind === "llm" && <p className="mt-2 text-[11px] text-muted">{tr("Generated by {model} from BlueSense data. AI answers can contain mistakes.", { model: m.model })}</p>}
                </div>
                {m.role === "assistant" && !m.streaming && (
                  <div className="mt-0.5 flex items-center gap-0.5 pl-1">
                    {m.content && <CopyButton text={m.content} />}
                    {i === lastAssistant && !busy && (m.kind === "llm" || m.error) && (
                      <button type="button" onClick={() => { stick.current = true; void regenerate(scope, opts); }} aria-label={tr("Regenerate answer")} title={tr("Regenerate answer")}
                              className="rounded p-1 text-muted hover:bg-bg hover:text-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary">
                        <RotateCcw size={13} aria-hidden />
                      </button>
                    )}
                  </div>
                )}
              </div>
              {m.role === "user" && <Avatar role="user" />}
            </div>
          );
        })}
        {showStarters && <Chips items={starters} onPick={submit} label={tr("Suggested questions")} />}
        {showFollowUps && <Chips items={FOLLOW_UPS[lang]} onPick={submit} label={tr("Suggested follow-up questions")} />}
        {status.error && !msgs.length && <p className="pl-9 text-[12px] text-muted">{tr(OUTAGE)}</p>}
      </div>
      <form className="border-t border-border p-2.5 sm:p-3" onSubmit={(e) => { e.preventDefault(); submit(input); }}>
        <div className="flex items-end gap-2">
          {msgs.length > 0 && (
            <button type="button" onClick={() => { reset(scope); setInput(""); box.current?.focus(); }} aria-label={tr("New conversation")} title={tr("New conversation")}
                    className="mb-0.5 grid h-9 w-9 shrink-0 place-items-center rounded-lg border border-border bg-white text-muted hover:border-primary hover:text-primary">
              <MessageSquarePlus size={16} aria-hidden />
            </button>
          )}
          <label htmlFor={inputId} className="sr-only">{tr("Ask the Copilot")}</label>
          <textarea id={inputId} ref={box} value={input} rows={1} onChange={(e) => setInput(e.target.value)} onKeyDown={onKeyDown} maxLength={2000}
                    aria-describedby={notConfigured ? noteId : undefined}
                    placeholder={tr("Ask in English, বাংলা or Banglish…")}
                    className="min-h-[38px] min-w-0 flex-1 resize-none rounded-lg border border-border px-3 py-2 text-[13.5px] leading-snug font-bangla focus:border-primary focus:outline-none focus:ring-2 focus:ring-primary/20" />
          {busy ? (
            <button type="button" onClick={() => stop(scope)} aria-label={tr("Stop answer")} className="mb-0.5 grid h-9 w-9 shrink-0 place-items-center rounded-lg border border-border bg-white text-ink hover:bg-bg">
              <Square size={15} aria-hidden />
            </button>
          ) : (
            <button type="submit" disabled={!input.trim()} aria-label={tr("Send")} className="mb-0.5 grid h-9 w-9 shrink-0 place-items-center rounded-lg bg-primary text-white transition hover:bg-primary-dark disabled:opacity-50">
              <Send size={16} aria-hidden />
            </button>
          )}
        </div>
        {!compact && <p className="mt-1.5 hidden text-[11px] text-muted sm:block">{tr("Enter to send · Shift + Enter for a new line")}</p>}
      </form>
    </div>
  );
}
