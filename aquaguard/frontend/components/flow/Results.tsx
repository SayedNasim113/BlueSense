"use client";
/** Results tab, the KPI bar under the scene and the legend. All values are the engine's (conceptual) answer. */
import type { ReactNode } from "react";
import { Plot } from "@/components/charts/Plot";
import { axisTitle, baseLayout, SERIES } from "@/components/charts/theme";
import { displayUnit, fmtMeasure, fmtNumber, fmtVolume, volumeValue } from "@/lib/format";
import { accounting, balanceStatus, DEST_STATUS, fmt, LIMIT_TEXT, num } from "@/lib/flow/derive";
import { DEST_LABEL, type DestId } from "@/lib/flow/network";
import type { FlowResponse, FlowState } from "@/lib/types/contract";
import { StatusPill, StatusText } from "./Status";
import { tr } from "@/lib/i18n";

const SAVING_LABEL: Record<string, string> = {
  leakReduction: "Leakage avoided", lossPctReduction: "Loss reduction", deliveredGain: "Extra delivered",
  setpointReduction: "Set-point lowered by",
};

function Kpi({ label, value, sub, testId }: { label: string; value: ReactNode; sub?: ReactNode; testId?: string }) {
  return (
    <div className="min-w-0 rounded-lg border border-border bg-white px-3 py-2" data-testid={testId}>
      <div className="text-[11.5px] font-medium uppercase tracking-wide text-muted">{label}</div>
      <div className="truncate text-[17px] font-semibold tabular-nums text-ink">{value}</div>
      {sub && <div className="text-[11.5px] text-muted">{sub}</div>}
    </div>
  );
}

export function KpiBar({ state }: { state: FlowState }) {
  const a = accounting(state);
  const bal = balanceStatus(state);
  const leakPct = a.inflow && a.leakage !== null ? (a.leakage / a.inflow) * 100 : null;
  const gap = num(state.supplyBalanceDaily);
  return (
    <div className="grid grid-cols-2 gap-2 sm:grid-cols-3 xl:grid-cols-6" aria-label={tr("Key results (conceptual simulation)")} role="group">
      <Kpi label={tr("Total inflow")} value={`${fmtVolume(a.inflow, "m³/day")}`} sub={tr("pumped into the network")} testId="kpi-inflow" />
      <Kpi label={tr("Delivered (outflow)")} value={`${fmtVolume(a.delivered, "m³/day")}`} sub={tr("reaching the four zones")} testId="kpi-delivered" />
      <Kpi label={tr("Leakage")} value={`${fmtVolume(a.leakage, "m³/day")}`} sub={leakPct === null ? tr("no flow") : tr("{pct} % of inflow", { pct: fmt(leakPct, 1) })} testId="kpi-leakage" />
      <Kpi label={tr("Water balance")} value={<StatusText status={bal} />} testId="kpi-balance"
           sub={gap === null ? tr("supply vs demand") : tr("{gap} vs demand", { gap: `${gap >= 0 ? "+" : "−"}${fmtVolume(Math.abs(gap), "m³/day")}` })} />
      <Kpi label={tr("Efficiency")} value={num(state.efficiency) === null ? "—" : `${fmt(num(state.efficiency), 1)} %`} sub={tr("delivered ÷ inflow")} testId="kpi-efficiency" />
      <Kpi label={tr("Pump utilization")} value={`${fmt(num(state.pumpUtilization), 1)} %`} sub={tr("flow ÷ capacity")} testId="kpi-pump" />
      <p className="col-span-full text-[11.5px] text-muted">
        {gap === null ? tr("Supply vs demand: —") : tr(gap >= 0 ? "Supply vs demand: {gap} above the hypothetical demand of {demand}." : "Supply vs demand: {gap} below the hypothetical demand of {demand}.",
          { gap: fmtVolume(Math.abs(gap), "m³/day"), demand: fmtVolume(num(state.demandDaily), "m³/day") })}{" "}
        {state.limitingFactor ? tr(LIMIT_TEXT[state.limitingFactor]) : ""}
        {" "}{tr("All values: conceptual simulation (data kind “conceptual”), not measurements.")}
      </p>
    </div>
  );
}

export function Legend() {
  const line = (color: string, dashed = false) => (
    <svg width="26" height="10" aria-hidden className="shrink-0"><line x1="1" y1="5" x2="25" y2="5" stroke={color} strokeWidth="4"
      strokeLinecap="round" strokeDasharray={dashed ? "4 4" : undefined} /></svg>
  );
  const items: [ReactNode, string][] = [
    [line("#1E40AF"), tr("Main pipeline (trunk)")],
    [line("#0284C7"), tr("Branch pipeline")],
    [line("#64748B"), tr("Intake (illustrative)")],
    [line("#9CA3AF", true), tr("Closed valve (grey, no flow)")],
    [<span key="p" className="h-2.5 w-2.5 shrink-0 rounded-full border border-[#0284C7] bg-[#E0F7FF]" aria-hidden />, tr("Flow particles (speed ∝ velocity)")],
    [<span key="a" aria-hidden className="text-[12px] leading-none text-[#1E3A8A]">▲</span>, tr("Flow direction")],
    [<span key="l" aria-hidden className="h-3 w-3 shrink-0 rounded-full border-2 border-[#DC2626]" />, tr("⚠ Leak (red ring + value)")],
    [<span key="s" aria-hidden className="h-3 w-3 shrink-0 rounded-full border-2 border-[#F59E0B]" />, tr("Selected (amber ring)")],
    [<span key="h" aria-hidden className="h-3 w-3 shrink-0 rounded-full border-2 border-[#38BDF8]" />, tr("Hovered (sky ring)")],
  ];
  return (
    <div className="flex flex-wrap gap-x-4 gap-y-1.5 text-[12px] text-muted" aria-label={tr("Legend")} role="group">
      {items.map(([icon, label]) => (
        <span key={label} className="inline-flex items-center gap-1.5">{icon}{label}</span>
      ))}
      <span className="inline-flex items-center gap-1.5">{tr("Zone status:")} <StatusText status={DEST_STATUS.served} /> ·
        <StatusText status={DEST_STATUS.under_supplied} /> · <StatusText status={DEST_STATUS.no_supply} /></span>
    </div>
  );
}

function CompareTable({ before, after }: { before: FlowState; after?: FlowState | null }) {
  const rows: [string, (s: FlowState) => Parameters<typeof fmtMeasure>[0]][] = [
    [tr("Pump set-point"), (s) => s.setpoint],
    [tr("Pump flow"), (s) => s.pumpFlow],
    [tr("Delivered (total)"), (s) => s.deliveredTotal],
    [tr("Leakage (total)"), (s) => s.leakTotal],
    [tr("Water loss"), (s) => s.lossPct],
    [tr("Mass-balance error"), (s) => s.massBalanceError],
  ];
  return (
    <table className="w-full text-[12.5px]">
      <thead className="text-left text-muted"><tr className="border-b border-border"><th className="py-1 font-medium">{tr("Result")}</th>
        <th className="text-right font-medium">{tr("Current")}</th>{after && <th className="text-right font-medium">{tr("Optimized")}</th>}</tr></thead>
      <tbody>
        {rows.map(([label, f]) => (
          <tr key={label} className="border-b border-border/60">
            <td className="py-1">{label}</td>
            <td className="text-right tabular-nums">{fmtMeasure(f(before))}</td>
            {after && <td className="text-right font-medium tabular-nums text-primary">{fmtMeasure(f(after))}</td>}
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export function ResultsPanel({ state, res }: { state: FlowState; res: FlowResponse | null }) {
  const a = accounting(state);
  const bal = balanceStatus(state);
  const ids = state.destinations.map((d) => d.id as DestId);
  return (
    <div className="space-y-4">
      <section aria-labelledby="flow-identity">
        <h3 id="flow-identity" className="mb-1.5 text-[13px] font-semibold text-ink">{tr("Water balance (network boundary)")}</h3>
        <table className="w-full text-[12.5px]">
          <tbody>
            <tr className="border-b border-border/60"><th scope="row" className="py-1 text-left font-medium">{tr("Total inflow (pump)")}</th><td className="text-right tabular-nums">{fmtVolume(a.inflow, "m³/day")}</td></tr>
            <tr className="border-b border-border/60"><th scope="row" className="py-1 text-left font-normal">= Delivered to zones</th><td className="text-right tabular-nums">{fmtVolume(a.delivered, "m³/day")}</td></tr>
            <tr className="border-b border-border/60"><th scope="row" className="py-1 text-left font-normal">{tr("+ Leakage")}</th><td className="text-right tabular-nums">{fmtVolume(a.leakage, "m³/day")}</td></tr>
            <tr className="border-b border-border/60"><th scope="row" className="py-1 text-left font-normal">{tr("+ Storage change")}</th><td className="text-right text-muted">{tr("Not modelled (steady state)")}</td></tr>
            <tr><th scope="row" className="py-1 text-left font-normal">{tr("+ Other / unaccounted")}</th><td className="text-right tabular-nums">{a.residual === null ? "—" : `${fmtVolume(Math.abs(a.residual) < 0.5 ? 0 : a.residual, "m³/day")}`}</td></tr>
          </tbody>
        </table>
        <div className="mt-2 flex flex-wrap items-center gap-2 text-[12px]">
          <StatusPill status={bal} />
          <span className="text-muted">{a.valid ? tr("The identity closes; status compares supply with the hypothetical demand.") : tr("The identity does not close: results are not valid.")}</span>
        </div>
      </section>

      <section aria-labelledby="flow-zones">
        <h3 id="flow-zones" className="mb-1.5 text-[13px] font-semibold text-ink">{tr("Allocation and delivery by zone")}</h3>
        <ul className="divide-y divide-border/70 text-[12.5px]" data-testid="zone-results">
          {state.destinations.map((d) => (
            <li key={d.id} className="py-1.5">
              <div className="flex flex-wrap items-center justify-between gap-x-2">
                <span className="font-medium text-ink">{tr(DEST_LABEL[d.id as DestId]) ?? d.id}</span>
                <StatusText status={DEST_STATUS[d.status] ?? { label: d.status, tone: "off" }} className="text-[12px]" />
              </div>
              <div className="text-[12px] text-muted">{tr("Delivered")} <span className="tabular-nums text-ink">{num(d.deliveredDaily) === null ? "—" : fmtNumber(volumeValue(num(d.deliveredDaily), "m³/day")!)}</span> {tr("of")}{" "}
                <span className="tabular-nums">{num(d.demandDaily) === null ? "—" : fmtNumber(volumeValue(num(d.demandDaily), "m³/day")!)}</span> {displayUnit("m³/day")} {tr("demand")}
                {num(d.supply) !== null && <> ({fmt(num(d.supply), 1)} %)</>} · {tr("share")} {fmt(num(d.share), 1)} %
                (<span className="tabular-nums">{num(d.allocatedDaily) === null ? "—" : fmtNumber(volumeValue(num(d.allocatedDaily), "m³/day")!)}</span> {displayUnit("m³/day")} {tr("allocated")})
              </div>
            </li>
          ))}
        </ul>
        <p className="mt-1 text-[11.5px] text-muted">Demand is hypothetical; supply = delivered ÷ demand.</p>
      </section>

      <Plot filename="flow-zones" volumeUnit="m³/day" ariaLabel={tr("Hypothetical demand and simulated delivery per zone")} height={230}
        data={[
          { type: "bar", name: tr("Demand (hypothetical)"), x: ids.map((i) => tr(DEST_LABEL[i])), y: state.destinations.map((d) => num(d.demandDaily)), marker: { color: SERIES[1] }, hovertemplate: "%{y:,.0f} m³/day<extra>Demand</extra>" },
          { type: "bar", name: tr("Delivered (simulated)"), x: ids.map((i) => tr(DEST_LABEL[i])), y: state.destinations.map((d) => num(d.deliveredDaily)), marker: { color: SERIES[0] }, hovertemplate: "%{y:,.0f} m³/day<extra>Delivered</extra>" },
        ]}
        layout={baseLayout({ barmode: "group", bargap: 0.3, bargroupgap: 0.08, margin: { l: 52, r: 8, t: 8, b: 40 },
          legend: { orientation: "h", y: -0.25 }, yaxis: { ...(baseLayout().yaxis as object), title: axisTitle("m³/day") } })} />

      {res && (
        <section aria-labelledby="flow-compare">
          <h3 id="flow-compare" className="mb-1.5 text-[13px] font-semibold text-ink">{res.optimized ? tr("Current vs optimized") : tr("Current")}</h3>
          <p className="mb-1 text-[11.5px] text-muted">{res.optimizationNote ?? tr("Steady-state solution")}</p>
          <CompareTable before={res.state} after={res.optimized} />
          {res.savings && (
            <div className="mt-3 grid grid-cols-2 gap-2 text-[12.5px]">
              {Object.entries(res.savings).map(([k, m]) => (
                <div key={k} className="rounded-lg bg-primary-soft p-2">
                  <div className="text-muted">{tr(SAVING_LABEL[k] ?? k)}</div>
                  <div className="font-semibold text-ink">{fmtMeasure(m)}</div>
                </div>
              ))}
            </div>
          )}
        </section>
      )}
    </div>
  );
}
