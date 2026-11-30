/**
 * Offline small talk: used ONLY when the BlueSense API cannot be reached, so a greeting still gets a friendly
 * reply. The server (backend/app/services/smalltalk.py) is the primary handler; this is a deliberately small copy
 * for outages. Replies are fixed social sentences: no water data, numbers, predictions or scientific claims. Any
 * message with other words (a real question) returns null and the user sees the friendly outage message instead.
 */
export type SmallTalkKind = "greeting" | "how_are_you" | "thanks" | "bye" | "capabilities";

const PHRASES: [SmallTalkKind, string[]][] = [
  ["capabilities", ["what can you do", "what can u do", "who are you", "what is bluesense", "what can bluesense do",
    "how can you help", "how can bluesense help me", "help", "tumi ki korte paro", "apni ki korte paren",
    "আপনি কী করতে পারেন", "আপনি কি করতে পারেন", "তুমি কী করতে পারো", "bluesense কীভাবে আমাকে সাহায্য করতে পারে"]],
  ["how_are_you", ["how are you", "how r u", "how are u", "whats up", "kemon acho", "kemon achen", "kemon aso",
    "kemon asen", "kmn aso", "kmn acho", "ki khobor", "কেমন আছেন", "কেমন আছো", "কেমন আছ", "কী খবর", "কি খবর"]],
  ["bye", ["goodbye", "good bye", "bye bye", "bye", "see you", "take care", "allah hafez", "khoda hafez",
    "আল্লাহ হাফেজ", "খোদা হাফেজ", "বিদায়"]],
  ["thanks", ["thank you", "thanks", "thank u", "thx", "dhonnobad", "dhonyobad", "ধন্যবাদ", "শুকরিয়া"]],
  ["greeting", ["good morning", "good afternoon", "good evening", "hello", "hey", "hi", "assalamu alaikum",
    "assalamualaikum", "salam", "adab", "nomoskar", "আসসালামু আলাইকুম", "সালাম", "আদাব", "নমস্কার", "হ্যালো", "হাই"]],
];
const FILLER = new Set(["bluesense", "ai", "bot", "there", "dear", "friend", "bhai", "apu", "vai", "ji", "so", "much",
  "very", "a", "lot", "ok", "okay", "and", "you", "u", "ভাই", "আপু", "জি", "অনেক", "আপনাকে"]);
const BANGLISH = /\b(kemon|acho|achen|aso|asen|kmn|khobor|dhonnobad|dhonyobad|hafez|tumi|apni|korte|paro|paren|bhai|apu|vai|assalamu|alaikum|assalamualaikum|salam|adab|nomoskar)\b/;

function norm(s: string): string {
  return s.normalize("NFC").toLowerCase().replace(/[^\p{L}\p{N}\p{M}\s]/gu, " ").replace(/\s+/g, " ").trim();
}

/** The kind of a pure social message, or null when it contains anything else. */
export function classifySmallTalk(message: string): SmallTalkKind | null {
  if (message.length > 120) return null;
  let text = ` ${norm(message)} `;
  if (!text.trim()) return null;
  const found: SmallTalkKind[] = [];
  const all = PHRASES.flatMap(([k, ps]) => ps.map((p) => [k, norm(p)] as const)).sort((a, b) => b[1].length - a[1].length);
  for (const [kind, phrase] of all) {
    while (text.includes(` ${phrase} `)) { text = text.replace(` ${phrase} `, " "); found.push(kind); }
  }
  if (!found.length || text.split(" ").some((w) => w && !FILLER.has(w))) return null;
  return (["capabilities", "how_are_you", "bye", "thanks", "greeting"] as const).find((k) => found.includes(k)) ?? null;
}

const REPLIES: Record<"en" | "bn", Record<SmallTalkKind, string>> = {
  en: {
    greeting: "Hi there! 👋 How can I help you today?",
    how_are_you: "I'm doing well, thanks for asking! 😊 How are you?",
    thanks: "You're welcome! 😊 Let me know if you have another question.",
    bye: "Goodbye! 👋 Come back any time you have a question about water or farming.",
    capabilities: "I can explain rainfall, water risk and predictions for each division, when to irrigate crops, the national water budget and what-if scenarios, using BlueSense's data. You can ask in English, বাংলা or Banglish.",
  },
  bn: {
    greeting: "হ্যালো! 👋 আজ আপনাকে কীভাবে সাহায্য করতে পারি?",
    how_are_you: "আমি ভালো আছি! 😊 আপনি কেমন আছেন?",
    thanks: "আপনাকেও ধন্যবাদ! 😊 আর কোনো প্রশ্ন থাকলে জানাবেন।",
    bye: "আল্লাহ হাফেজ! 👋 পানি বা কৃষি নিয়ে প্রশ্ন থাকলে যেকোনো সময় আবার আসবেন।",
    capabilities: "আমি BlueSense-এর তথ্য দিয়ে প্রতিটি বিভাগের বৃষ্টি, পানির ঝুঁকি ও পূর্বাভাস, ফসলে কখন সেচ দেবেন, দেশের পানির হিসাব এবং \"কী হলে কী হবে\" পরিস্থিতি সহজভাবে বুঝিয়ে বলতে পারি। ইংরেজি, বাংলা বা Banglish — যেভাবে সুবিধা, প্রশ্ন করুন।",
  },
};

/** A fixed reply in the user's language (Bengali script or Banglish -> Bengali, otherwise the UI language). */
export function offlineSmallTalk(message: string, uiLang: "en" | "bn"): string | null {
  const kind = classifySmallTalk(message);
  if (!kind) return null;
  const bn = /[ঀ-৿]/.test(message) || BANGLISH.test(norm(message)) || uiLang === "bn";
  return REPLIES[bn ? "bn" : "en"][kind];
}
