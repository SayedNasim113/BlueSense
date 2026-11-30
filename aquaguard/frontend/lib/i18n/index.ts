/**
 * BlueSense interface localisation (English source text, Bengali dictionary).
 *
 * - `t("English text", { n: 3 })` returns the Bengali text when the interface language is Bengali, otherwise the
 *   English source, with `{name}` placeholders filled. Missing Bengali entries fall back to English (and the
 *   coverage test in tests/i18n.test.ts fails for every literal `t("…")` without an entry).
 * - The language is kept in a small store, remembered in localStorage (`bluesense.lang`) and mirrored on
 *   `<html lang>`. `LocaleRoot` re-mounts the page tree when it changes, so module-level and memoised text updates
 *   instantly; app state lives in stores outside React and survives the switch.
 * - Only the presentation changes: numbers, units, identifiers, data records and API values are never translated.
 */
"use client";
import { create } from "zustand";
import { BN } from "./bn";

export type Locale = "en" | "bn";
export const LOCALES: Locale[] = ["en", "bn"];
export const STORAGE_KEY = "bluesense.lang";

let current: Locale = "en";

interface LocaleStore {
  locale: Locale;
  setLocale: (l: Locale) => void;
}

export const useLocaleStore = create<LocaleStore>((set) => ({
  locale: "en",
  setLocale: (locale) => {
    current = locale;
    try {
      window.localStorage.setItem(STORAGE_KEY, locale);
    } catch {
      /* private mode: the choice lasts for this page only */
    }
    if (typeof document !== "undefined") document.documentElement.lang = locale;
    set({ locale });
  },
}));

/** Stored preference (English when nothing valid is stored). */
export function storedLocale(): Locale {
  try {
    const v = window.localStorage.getItem(STORAGE_KEY);
    return v === "bn" || v === "en" ? v : "en";
  } catch {
    return "en";
  }
}

export function getLocale(): Locale {
  return current;
}

/** For tests and non-React callers. */
export function setLocaleForTests(l: Locale): void {
  current = l;
}

function fill(text: string, vars?: Record<string, string | number | null | undefined>): string {
  if (!vars) return text;
  return text.replace(/\{(\w+)\}/g, (m, k) => (vars[k] === undefined || vars[k] === null ? m : String(vars[k])));
}

/** Translate an English interface string (see the file comment). */
export function t(source: string | null | undefined, vars?: Record<string, string | number | null | undefined>): string {
  if (source === null || source === undefined) return "";
  if (current === "bn") {
    const hit = BN[source];
    if (hit !== undefined) return fill(hit, vars);
  }
  return fill(source, vars);
}

/** Translate a value that may not be a known interface string (e.g. a label coming from the API). */
export function tMaybe(source: string | null | undefined): string {
  if (!source) return source ?? "";
  return t(source);
}

/** React hook: re-renders when the language changes and returns `t` plus the active locale. */
export function useT() {
  const locale = useLocaleStore((s) => s.locale);
  return { t, locale };
}

/** Same as `t`; the name used across components (`t` is a common local variable name there). */
export const tr = t;
