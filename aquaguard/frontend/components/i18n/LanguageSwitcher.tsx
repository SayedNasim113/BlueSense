"use client";
/**
 * Language toggle. It shows the other language ("বাংলা" while reading English, "English" while reading Bengali) and
 * switches to it; the choice is remembered.
 * - "header": one small pill, used only on phones (below md), where the header has room for it.
 * - "sidebar": a row styled like the other sidebar links, used from md up, so the original desktop header keeps its
 *   exact layout (it has as little as 26 px to spare at some widths).
 */
import { Languages } from "lucide-react";
import { useLocaleStore } from "@/lib/i18n";

export function LanguageSwitcher({ variant = "header", collapsed = false }: { variant?: "header" | "sidebar"; collapsed?: boolean }) {
  const locale = useLocaleStore((s) => s.locale);
  const setLocale = useLocaleStore((s) => s.setLocale);
  const toBn = locale === "en";
  const label = toBn ? "বাংলা" : "English";
  const common = {
    type: "button" as const,
    lang: toBn ? "bn" : "en",
    onClick: () => setLocale(toBn ? "bn" : "en"),
    "aria-label": toBn ? "বাংলা — Switch to Bengali" : "English — ইংরেজিতে দেখুন",
    title: toBn ? "বাংলায় দেখুন" : "Switch to English",
  };
  if (variant === "sidebar") {
    return (
      <button {...common} data-testid="language-switcher-sidebar"
              className={`flex w-full items-center gap-3 rounded-xl px-3 py-2 text-[13.5px] font-medium text-white transition hover:bg-white/15 ${collapsed ? "justify-center px-0" : ""}`}>
        <Languages size={18} aria-hidden className="shrink-0" />
        {!collapsed && <span className={`truncate ${toBn ? "font-bangla" : ""}`}>{label}</span>}
      </button>
    );
  }
  return (
    <button {...common} data-testid="language-switcher"
            className={`shrink-0 rounded-full border border-control/60 bg-white/90 px-1.5 py-0.5 text-[12px] font-semibold leading-5 text-primary transition hover:border-primary hover:bg-light ${toBn ? "font-bangla" : ""}`}>
      {label}
    </button>
  );
}
