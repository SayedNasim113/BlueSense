"use client";
/**
 * Settings: only working preferences, saved in this browser (there are no accounts):
 * units (water volume display), default region, motion and transparency.
 */
import Link from "next/link";
import { useState } from "react";
import { Card } from "@/components/ui/Card";
import { DOCS } from "@/components/layout/nav";
import { ConfirmDialog } from "@/components/ui/Overlay";
import { toast } from "@/components/ui/Toast";
import { api } from "@/lib/api/client";
import { useApi } from "@/lib/api/useApi";
import { DEFAULT_PREFS, type MotionPref, type VolumeUnit, useAppStore } from "@/lib/store";
import { tr } from "@/lib/i18n";

function Radio<T extends string>({ name, value, current, label, help, onChange }: {
  name: string; value: T; current: T; label: string; help?: string; onChange: (v: T) => void;
}) {
  return (
    <label className="flex cursor-pointer items-start gap-2.5 rounded-lg p-2 transition hover:bg-light">
      <input type="radio" name={name} value={value} checked={current === value} onChange={() => onChange(value)}
             className="mt-1 accent-[var(--color-primary)]" />
      <span>
        <span className="block text-[13.5px] font-medium text-ink">{label}</span>
        {help && <span className="block text-[12.5px] text-muted">{help}</span>}
      </span>
    </label>
  );
}

export default function SettingsPage() {
  const prefs = useAppStore((s) => s.prefs);
  const setPrefs = useAppStore((s) => s.setPrefs);
  const regions = useApi("regions", api.regions);
  const [confirm, setConfirm] = useState(false);
  const saved = (msg: string) => toast(`${msg} Saved in this browser.`, "success", 3500);

  return (
    <div className="space-y-5">
      <div className="grid gap-5 lg:grid-cols-2">
        <Card title={tr("Units")} subtitle={tr("Water volumes in values, tables and chart axes update across the application")}>
          <fieldset>
            <legend className="sr-only">{tr("Water volume unit")}</legend>
            {([
              ["native", tr("As published"), tr("Each source's own unit: AQUASTAT km³/yr, model results in MCM")],
              ["MCM", tr("MCM (million m³)"), "1 km³ = 1,000 MCM"],
              ["km3", tr("km³ (billion m³)"), "1,000 MCM = 1 km³"],
            ] as [VolumeUnit, string, string][]).map(([v, l, h]) => (
              <Radio key={v} name="volume" value={v} current={prefs.volumeUnit} label={l} help={h}
                     onChange={(x) => { setPrefs({ volumeUnit: x }); saved(`Volumes are now shown as ${l}.`); }} />
            ))}
          </fieldset>
        </Card>

        <Card title={tr("Default region")} subtitle={tr("Updates the active region immediately and is used for links without a region")}>
          <div className="flex flex-wrap items-center gap-2">
            <label htmlFor="default-region" className="text-[13px] text-muted">{tr("Default region")}</label>
            <select id="default-region" value={prefs.defaultRegion} disabled={!regions.data}
                    onChange={(e) => { setPrefs({ defaultRegion: e.target.value }); saved("Default region updated."); }}
                    className="rounded-lg border bg-white px-2 py-1.5 text-[13px] text-ink">
              {regions.data ? (
                <>
                  <option value={regions.data.country.id}>{tr("Bangladesh (national)")}</option>
                  {regions.data.divisions.map((d) => <option key={d.id} value={d.id}>{tr(d.name)}</option>)}
                </>
              ) : <option value={prefs.defaultRegion}>{tr("Loading…")}</option>}
            </select>
          </div>
        </Card>

        <Card title={tr("Motion and transparency")} subtitle={tr("Accessibility preferences for this browser")}>
          <fieldset>
            <legend className="mb-1 text-[12.5px] font-medium text-muted">{tr("Animations")}</legend>
            {([
              ["system", tr("Follow the system setting"), tr("Uses your operating system's reduce-motion preference")],
              ["reduce", tr("Reduce motion"), tr("Turns off transitions and animations")],
              ["allow", tr("Allow motion"), tr("Short (150-250 ms) transitions")],
            ] as [MotionPref, string, string][]).map(([v, l, h]) => (
              <Radio key={v} name="motion" value={v} current={prefs.motion} label={l} help={h}
                     onChange={(x) => { setPrefs({ motion: x }); saved("Motion preference updated."); }} />
            ))}
          </fieldset>
          <label className="mt-2 flex cursor-pointer items-start gap-2.5 rounded-lg p-2 transition hover:bg-light">
            <input type="checkbox" checked={prefs.reduceTransparency} className="mt-1 accent-[var(--color-primary)]"
                   onChange={(e) => { setPrefs({ reduceTransparency: e.target.checked }); saved("Transparency preference updated."); }} />
            <span>
              <span className="block text-[13.5px] font-medium text-ink">{tr("Reduce transparency")}</span>
              <span className="block text-[12.5px] text-muted">{tr("Solid white surfaces instead of frosted glass")}</span>
            </span>
          </label>
        </Card>

        <Card title={tr("Reset")} subtitle={tr("Restore the default preferences")}>
          <p className="mb-3 text-[13px] text-muted">{tr("Units, default region, motion and transparency go back to their defaults. Data is not affected.")}</p>
          <button type="button" onClick={() => setConfirm(true)}
                  className="rounded-lg border border-control bg-white px-3 py-1.5 text-[13px] font-medium text-ink transition hover:bg-light">{tr("Reset preferences…")}</button>
        </Card>

        <Card title={tr("Docs & Pitch")}>
          <p className="mb-3 text-[13px] text-muted">{tr("Live pitch deck, technical docs and system status.")}</p>
          <div className="flex flex-wrap gap-2">
            <Link href={DOCS.href}
                  className="rounded-lg border border-control bg-white px-3 py-1.5 text-[13px] font-medium text-ink transition hover:bg-light">{tr("Open Docs")}</Link>
            <Link href={`${DOCS.href}/admin`}
                  className="rounded-lg border border-control bg-white px-3 py-1.5 text-[13px] font-medium text-ink transition hover:bg-light">{tr("Docs admin")}</Link>
          </div>
        </Card>
      </div>

      <ConfirmDialog open={confirm} title={tr("Reset preferences?")} confirmLabel={tr("Reset")}
                     message={tr("Units, default region, motion and transparency return to their defaults in this browser.")}
                     onCancel={() => setConfirm(false)}
                     onConfirm={() => { setPrefs({ ...DEFAULT_PREFS }); setConfirm(false); saved("Preferences reset."); }} />
    </div>
  );
}
