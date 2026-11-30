/**
 * Interface localisation: every literal tr("…") / t("…") text has a Bengali entry with the same placeholders, the
 * language choice is remembered, and translation never touches numbers or unknown (API) strings.
 */
import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, relative } from "node:path";
import { afterEach, describe, expect, it } from "vitest";
import { BN } from "../lib/i18n/bn";
import { setLocaleForTests, STORAGE_KEY, storedLocale, t, tr, useLocaleStore } from "../lib/i18n";

const ROOT = join(__dirname, "..");
const SCAN = ["app", "components", "lib"];
const SKIP = [/[\\/]app[\\/]docs[\\/]/, /[\\/]lib[\\/]docs[\\/]/, /[\\/]lib[\\/]types[\\/]/, /[\\/]lib[\\/]i18n[\\/]/];

function files(dir: string): string[] {
  return readdirSync(dir).flatMap((n) => {
    const p = join(dir, n);
    if (statSync(p).isDirectory()) return files(p);
    return /\.(ts|tsx)$/.test(n) && !SKIP.some((r) => r.test(p)) ? [p] : [];
  });
}

function literalKeys(): Map<string, string> {
  const out = new Map<string, string>();
  const re = /\b(?:tr|t)\(\s*"((?:[^"\\]|\\.)*)"/g;
  for (const f of SCAN.flatMap((d) => files(join(ROOT, d)))) {
    for (const m of readFileSync(f, "utf8").matchAll(re)) {
      const k = m[1].replace(/\\"/g, '"');
      if (!out.has(k)) out.set(k, relative(ROOT, f));
    }
  }
  return out;
}

const vars = (s: string) => [...s.matchAll(/\{(\w+)\}/g)].map((m) => m[1]).sort();

describe("translation coverage", () => {
  const keys = literalKeys();

  it("finds the interface texts", () => {
    expect(keys.size).toBeGreaterThan(900);
  });

  it("never translates at module load (constants stay English and are translated where they are shown)", async () => {
    // a tr() outside any function runs once at import, so it could not follow a language switch
    const ts = await import("typescript");
    const found: string[] = [];
    for (const f of SCAN.flatMap((d) => files(join(ROOT, d)))) {
      const src = ts.createSourceFile(f, readFileSync(f, "utf8"), ts.ScriptTarget.Latest, true,
                                      f.endsWith("x") ? ts.ScriptKind.TSX : ts.ScriptKind.TS);
      const visit = (n: import("typescript").Node, inFn: boolean) => {
        const fn = inFn || ts.isFunctionLike(n) || ts.isClassDeclaration(n);
        if (!inFn && ts.isCallExpression(n) && ts.isIdentifier(n.expression) && ["tr", "t"].includes(n.expression.text)) {
          found.push(`${relative(ROOT, f)}: ${n.getText().slice(0, 60)}`);
        }
        ts.forEachChild(n, (c) => visit(c, fn));
      };
      visit(src, false);
    }
    expect(found).toEqual([]);
  }, 60_000); // parses every source file with the TypeScript compiler

  it("label, help and description constants have Bengali translations", () => {
    const re = /\b(label|description|help|change|why|title|baseline|category|baseLabel)\s*:\s*"((?:[^"\\]|\\.)*)"/g;
    const allow = new Set(["BlueSense — Water Intelligence for Bangladesh", "desc", "English" /* language names stay in their own language */,
                           "Predict water risk, protect every drop. A decision-support prototype for Bangladesh."]);
    const missing: string[] = [];
    for (const f of SCAN.flatMap((d) => files(join(ROOT, d)))) {
      for (const m of readFileSync(f, "utf8").matchAll(re)) {
        if (/[A-Za-z]{2}/.test(m[2]) && BN[m[2]] === undefined && !allow.has(m[2])) missing.push(`${relative(ROOT, f)}: ${m[2]}`);
      }
    }
    expect(missing).toEqual([]);
  });

  it("every interface text has a Bengali translation", () => {
    const missing = [...keys].filter(([k]) => BN[k] === undefined).map(([k, f]) => `${f}: ${k}`);
    expect(missing).toEqual([]);
  });

  it("Bengali entries keep the same placeholders and are not empty", () => {
    const bad = Object.entries(BN).filter(([k, v]) => !v.trim() || vars(k).join() !== vars(v).join()).map(([k]) => k);
    expect(bad).toEqual([]);
  });

  it("Bengali entries are actually Bengali where the source has words", () => {
    const untouched = Object.entries(BN)
      .filter(([k, v]) => k === v && /[a-z]{4,}/i.test(k) && !/^[A-Z0-9 /.+⌘()_-]+$|BlueSense|XGBoost|Random Forest|make ml|AQUASTAT|GRACE|Ctrl|Shift|Macro-F1/.test(k))
      .map(([k]) => k);
    expect(untouched).toEqual([]);
  });
});

describe("translator", () => {
  afterEach(() => setLocaleForTests("en"));

  it("returns English by default and Bengali when selected, with placeholders filled", () => {
    expect(t("Rain now")).toBe("Rain now");
    setLocaleForTests("bn");
    expect(t("Rain now")).toBe("এখন বৃষ্টি");
    expect(tr("{n} min ago", { n: 5 })).toBe("5 মিনিট আগে");
    expect(tr("Leak {v} m³/s", { v: "0.012" })).toBe("লিক 0.012 m³/s");
  });

  it("leaves unknown strings (API values, numbers) unchanged", () => {
    setLocaleForTests("bn");
    expect(t("dhaka-gazipur")).toBe("dhaka-gazipur");
    expect(t("12.5 mm")).toBe("12.5 mm");
    expect(t(null)).toBe("");
  });
});

describe("language preference", () => {
  it("is remembered in localStorage and falls back to English", () => {
    const store: Record<string, string> = {};
    const g = globalThis as unknown as { window?: unknown; document?: unknown };
    g.window = { localStorage: { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = v; } } };
    g.document = { documentElement: { lang: "en" } };
    try {
      expect(storedLocale()).toBe("en");
      useLocaleStore.getState().setLocale("bn");
      expect(store[STORAGE_KEY]).toBe("bn");
      expect((g.document as { documentElement: { lang: string } }).documentElement.lang).toBe("bn");
      expect(storedLocale()).toBe("bn");
      expect(t("Rain now")).toBe("এখন বৃষ্টি");
      store[STORAGE_KEY] = "fr";
      expect(storedLocale()).toBe("en");
      useLocaleStore.getState().setLocale("en");
      expect(t("Rain now")).toBe("Rain now");
    } finally {
      delete g.window;
      delete g.document;
      setLocaleForTests("en");
    }
  });
});

describe("API language parameter", () => {
  it("adds lang=bn only for the Bengali interface, so English requests are unchanged", async () => {
    const { withLang } = await import("../lib/api/client");
    setLocaleForTests("en");
    expect(withLang("/overview?region=bd")).toBe("/overview?region=bd");
    expect(withLang("/regions")).toBe("/regions");
    setLocaleForTests("bn");
    expect(withLang("/overview?region=bd")).toBe("/overview?region=bd&lang=bn");
    expect(withLang("/regions")).toBe("/regions?lang=bn");
    setLocaleForTests("en");
  });
});
