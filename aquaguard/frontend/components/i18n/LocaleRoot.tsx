"use client";
/**
 * Applies the remembered interface language on load and re-mounts the page tree when the language changes, so every
 * piece of text (including text computed once per mount) switches at once. Stores keep the app state.
 */
import { Fragment, type ReactNode, useEffect } from "react";
import { storedLocale, t, useLocaleStore } from "@/lib/i18n";

export function LocaleRoot({ children }: { children: ReactNode }) {
  const locale = useLocaleStore((s) => s.locale);
  const setLocale = useLocaleStore((s) => s.setLocale);
  useEffect(() => {
    const saved = storedLocale();
    if (saved !== "en") setLocale(saved);
    else document.documentElement.lang = "en";
  }, [setLocale]);
  return (
    <Fragment key={locale}>
      <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:left-2 focus:top-2 focus:z-50 focus:rounded focus:bg-white focus:px-3 focus:py-2 focus:text-primary">
        {t("Skip to content")}
      </a>
      {children}
    </Fragment>
  );
}
