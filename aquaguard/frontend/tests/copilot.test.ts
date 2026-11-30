import { describe, expect, it } from "vitest";
import { applyEvent, type Msg } from "../components/copilot/ChatUI";
import { parseSSE } from "../lib/api/copilot";

const ev = (type: string, data: object) => `event: ${type}\ndata: ${JSON.stringify({ type, ...data })}\n\n`;

describe("Copilot server-sent events", () => {
  it("parses complete events and keeps the unfinished remainder", () => {
    const buf = ev("delta", { text: "Hel" }) + ev("delta", { text: "lo" }) + "event: tool\ndata: {\"type\":\"to";
    const { events, rest } = parseSSE(buf);
    expect(events).toEqual([{ type: "delta", text: "Hel" }, { type: "delta", text: "lo" }]);
    expect(rest).toBe("event: tool\ndata: {\"type\":\"to");
  });

  it("handles CRLF line endings and skips malformed data", () => {
    const { events } = parseSSE("event: delta\r\ndata: {\"type\":\"delta\",\"text\":\"a\"}\r\n\r\ndata: {broken\n\n");
    expect(events).toEqual([{ type: "delta", text: "a" }]);
  });
});

describe("assembling an answer", () => {
  it("appends text, tracks tool status and finishes with the verification result", () => {
    let m: Msg = { role: "assistant", content: "", tools: [], streaming: true };
    m = applyEvent(m, { type: "delta", text: "Checking. " });
    m = applyEvent(m, { type: "tool", name: "get_current_weather", status: "running" });
    expect(m.tools?.[0].status).toBe("running");
    m = applyEvent(m, { type: "tool", name: "get_current_weather", status: "done", module: "Command Center", dataKind: ["model_current"] });
    expect(m.tools).toHaveLength(1);
    expect(m.tools?.[0]).toMatchObject({ status: "done", module: "Command Center" });
    m = applyEvent(m, { type: "delta", text: "It is 21 °C." });
    m = applyEvent(m, { type: "done", model: "claude-opus-5-5", stopReason: "end_turn", tools: m.tools ?? [], unverifiedNumbers: [98765] });
    expect(m.content).toBe("Checking. It is 21 °C.");
    expect(m.streaming).toBe(false);
    expect(m.unverified).toEqual([98765]);
  });

  it("an error ends the answer and is shown, never replaced by a canned reply", () => {
    const m = applyEvent({ role: "assistant", content: "", streaming: true }, { type: "error", code: "refusal", detail: "The model declined to answer this request." });
    expect(m).toMatchObject({ content: "", streaming: false, error: "The model declined to answer this request." });
  });
});

import { friendlyError } from "../components/copilot/ChatUI";
import { classifySmallTalk, offlineSmallTalk } from "../lib/copilot/smalltalk";
import { setLocaleForTests } from "../lib/i18n";
import { historyFor } from "../lib/store/chat";

describe("BlueSense AI chat behaviour", () => {
  it("offline small talk covers English, Bengali and Banglish greetings only", () => {
    expect(offlineSmallTalk("Hi", "en")).toBe("Hi there! 👋 How can I help you today?");
    expect(offlineSmallTalk("Kemon acho?", "en")).toBe("আমি ভালো আছি! 😊 আপনি কেমন আছেন?");
    expect(offlineSmallTalk("ধন্যবাদ", "en")).toMatch(/ধন্যবাদ/);
    expect(offlineSmallTalk("Hello", "bn")).toMatch(/হ্যালো/);
    for (const q of ["Hi, will Rajshahi face a water shortage?", "Amader elakay pani kombe?", "hello when should I irrigate", "rain in Dhaka"]) {
      expect(classifySmallTalk(q)).toBeNull();
    }
    for (const lang of ["en", "bn"] as const) {
      for (const m of ["hi", "how are you", "thanks", "bye", "what can you do"]) expect(offlineSmallTalk(m, lang)).not.toMatch(/\d|[০-৯]/);
    }
  });

  it("explains failures in friendly words and keeps the technical detail", () => {
    setLocaleForTests("en");
    expect(friendlyError({ errorCode: "network", errorStatus: 0, error: "x" }).text).toMatch(/little trouble connecting/);
    expect(friendlyError({ errorCode: "llm_unavailable", errorStatus: 503, error: "Gemini HTTP 503" })).toMatchObject({ detailVisible: false });
    expect(friendlyError({ errorCode: "quota_exhausted", errorStatus: 429, error: "reset" })).toMatchObject({ detailVisible: true });
    expect(friendlyError({ errorCode: "refusal", errorStatus: 200, error: "declined" })).toMatchObject({ detailVisible: true });
    // errors inside the stream carry a code but no HTTP status: the message must stay visible
    expect(friendlyError({ errorCode: "refusal", error: "declined" })).toMatchObject({ text: "I couldn't answer that one.", detailVisible: true });
    expect(friendlyError({ errorCode: "llm_unavailable", error: "Gemini HTTP 503" })).toMatchObject({ detailVisible: false });
    setLocaleForTests("bn");
    expect(friendlyError({ errorCode: "network", errorStatus: 0, error: "x" }).text).toMatch(/সংযোগে একটু সমস্যা/);
    setLocaleForTests("en");
  });

  it("sends only answered turns as conversation context", () => {
    const h = historyFor([
      { role: "user", content: "How is Rajshahi?" }, { role: "assistant", content: "Drier than normal." },
      { role: "user", content: "x" }, { role: "assistant", content: "", error: "failed", errorCode: "network" },
      { role: "user", content: "And next month?" }, { role: "assistant", content: "", streaming: true },
    ]);
    expect(h).toEqual([{ role: "user", content: "How is Rajshahi?" }, { role: "assistant", content: "Drier than normal." },
                       { role: "user", content: "x" }, { role: "user", content: "And next month?" }]);
  });

  it("marks fixed small-talk replies so they show no model note", () => {
    let m: Msg = { role: "assistant", content: "", streaming: true };
    m = applyEvent(m, { type: "delta", text: "Hi there!" });
    m = applyEvent(m, { type: "done", model: "", provider: "smalltalk", stopReason: "end", tools: [], unverifiedNumbers: [] });
    expect(m).toMatchObject({ kind: "smalltalk", streaming: false, content: "Hi there!" });
    expect(m.model).toBeUndefined();
  });
});
