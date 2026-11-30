"use client";
/**
 * Copilot conversations, kept outside React so the full Copilot page and the floating panel share one conversation
 * ("main"), answers keep streaming while the user moves between pages, and a language switch (which re-mounts the
 * page tree) loses nothing. Each conversation is saved for the browser session (sessionStorage); Map Assistant
 * chats use their own scope. Sending goes through the server pipeline unchanged; only when the API cannot be reached
 * does a pure greeting get the fixed offline reply from lib/copilot/smalltalk.ts.
 */
import { create } from "zustand";
import { ApiError } from "@/lib/api/client";
import { type CopilotEvent, streamCopilot } from "@/lib/api/copilot";
import { offlineSmallTalk } from "@/lib/copilot/smalltalk";
import { getLocale } from "@/lib/i18n";
import type { ChatTurn, CopilotMapContext, CopilotToolCall } from "@/lib/types/contract";
import { clientId } from "./index";

export interface Msg {
  id?: string;
  role: "user" | "assistant";
  content: string;
  tools?: CopilotToolCall[];
  unverified?: number[];
  model?: string;
  streaming?: boolean;
  /** "smalltalk" = fixed server reply (no model), "offline" = fixed browser reply while the API is unreachable */
  kind?: "llm" | "smalltalk" | "offline";
  error?: string;
  errorCode?: string;
  errorStatus?: number;
}

export interface SendOptions {
  region: string;
  context?: CopilotMapContext | null;
}

interface ChatStore {
  chats: Record<string, Msg[]>;
  busy: Record<string, boolean>;
  hydrate: (scope: string) => void;
  send: (scope: string, text: string, opts: SendOptions) => Promise<void>;
  regenerate: (scope: string, opts: SendOptions) => Promise<void>;
  stop: (scope: string) => void;
  reset: (scope: string) => void;
}

const KEY = (scope: string) => `bluesense.chat.${scope}`;
const controllers = new Map<string, AbortController>();
const hydrated = new Set<string>();
let seq = 0;
const newId = () => `m${Date.now().toString(36)}${(seq++).toString(36)}`;

/** Apply one stream event to the assistant message being built (pure, exported for tests). */
export function applyEvent(m: Msg, e: CopilotEvent): Msg {
  switch (e.type) {
    case "delta":
      return { ...m, content: m.content + e.text };
    case "tool": {
      const tools = [...(m.tools ?? [])];
      const i = tools.findIndex((t) => t.name === e.name && t.status === "running");
      const call: CopilotToolCall = { name: e.name, status: e.status, module: e.module, input: e.input, dataKind: e.dataKind,
                                      source: e.source, observedAt: e.observedAt, ms: e.ms };
      if (i >= 0 && e.status !== "running") tools[i] = call;
      else if (e.status === "running" || i < 0) tools.push(call);
      return { ...m, tools };
    }
    case "done":
      return e.provider === "smalltalk"
        ? { ...m, streaming: false, tools: [], unverified: [], kind: "smalltalk" }
        : { ...m, streaming: false, tools: e.tools, unverified: e.unverifiedNumbers, model: e.model, kind: "llm" };
    case "error":
      return { ...m, streaming: false, error: e.detail, errorCode: e.code };
  }
}

/** Earlier turns sent as context: answered turns only (no errors, no unfinished answers), newest last. */
export function historyFor(msgs: Msg[]): ChatTurn[] {
  return msgs.filter((m) => !m.error && !m.streaming && m.content.trim())
    .slice(-8).map((m) => ({ role: m.role, content: m.content.slice(0, 4000) }));
}

function save(scope: string, msgs: Msg[]) {
  try {
    const done = msgs.filter((m) => !m.streaming).slice(-40);
    window.sessionStorage.setItem(KEY(scope), JSON.stringify(done));
  } catch { /* storage unavailable: the conversation still works for this page view */ }
}

export const useChatStore = create<ChatStore>((set, get) => {
  const setMsgs = (scope: string, fn: (all: Msg[]) => Msg[]) => {
    set((s) => {
      const next = fn(s.chats[scope] ?? []);
      save(scope, next);
      return { chats: { ...s.chats, [scope]: next } };
    });
  };
  const updateLast = (scope: string, id: string, fn: (m: Msg) => Msg) =>
    setMsgs(scope, (all) => all.map((m) => (m.id === id ? fn(m) : m)));

  async function ask(scope: string, message: string, history: ChatTurn[], opts: SendOptions) {
    const id = newId();
    setMsgs(scope, (all) => [...all, { id, role: "assistant", content: "", tools: [], streaming: true }]);
    set((s) => ({ busy: { ...s.busy, [scope]: true } }));
    const ctrl = new AbortController();
    controllers.set(scope, ctrl);
    const lang = getLocale();
    try {
      await streamCopilot({ message, region: opts.region, history, clientId: clientId(), lang,
                            ...(opts.context ? { context: opts.context } : {}) },
                          (e) => updateLast(scope, id, (m) => applyEvent(m, e)), ctrl.signal);
      updateLast(scope, id, (m) => (m.streaming ? { ...m, streaming: false } : m));
    } catch (e) {
      const err = e as Error;
      if (err.name === "AbortError") {
        updateLast(scope, id, (m) => ({ ...m, streaming: false, error: "Stopped.", errorCode: "stopped" }));
      } else {
        const api = err instanceof ApiError ? err : null;
        const unreachable = !api || api.status === 0 || api.status >= 500;
        const offline = unreachable ? offlineSmallTalk(message, lang) : null;
        updateLast(scope, id, (m) => offline
          ? { ...m, streaming: false, content: offline, kind: "offline" }
          : { ...m, streaming: false, error: err.message, errorCode: api?.code ?? "network", errorStatus: api?.status ?? 0 });
      }
    } finally {
      if (controllers.get(scope) === ctrl) controllers.delete(scope);
      set((s) => ({ busy: { ...s.busy, [scope]: false } }));
    }
  }

  return {
    chats: {},
    busy: {},
    hydrate: (scope) => {
      if (hydrated.has(scope)) return;
      hydrated.add(scope);
      try {
        const raw = window.sessionStorage.getItem(KEY(scope));
        const msgs = raw ? (JSON.parse(raw) as Msg[]) : [];
        if (Array.isArray(msgs) && msgs.length && !(get().chats[scope]?.length)) {
          set((s) => ({ chats: { ...s.chats, [scope]: msgs.filter((m) => m && typeof m.content === "string") } }));
        }
      } catch { /* ignore a damaged or unavailable session copy */ }
    },
    send: async (scope, text, opts) => {
      const message = text.trim().slice(0, 2000);
      if (!message || get().busy[scope]) return;
      const history = historyFor(get().chats[scope] ?? []);
      setMsgs(scope, (all) => [...all, { id: newId(), role: "user", content: message }]);
      await ask(scope, message, history, opts);
    },
    regenerate: async (scope, opts) => {
      if (get().busy[scope]) return;
      const all = get().chats[scope] ?? [];
      const lastUser = all.map((m) => m.role).lastIndexOf("user");
      if (lastUser < 0) return;
      const message = all[lastUser].content;
      const kept = all.slice(0, lastUser + 1);
      setMsgs(scope, () => kept);
      await ask(scope, message, historyFor(kept.slice(0, -1)), opts);
    },
    stop: (scope) => controllers.get(scope)?.abort(),
    reset: (scope) => {
      controllers.get(scope)?.abort();
      setMsgs(scope, () => []);
    },
  };
});
