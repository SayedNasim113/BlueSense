"use client";
import { ChatUI, TOOL_LABEL } from "@/components/copilot/ChatUI";
import { Card, Note } from "@/components/ui/Card";
import { api } from "@/lib/api/client";
import { useApi } from "@/lib/api/useApi";
import { useAppStore } from "@/lib/store";
import { tr } from "@/lib/i18n";

export default function CopilotPage() {
  const st = useApi("copilot-status", api.copilotStatus);
  const region = useAppStore((s) => s.selectedRegion) || "bd";
  const s = st.data;
  return (
    <div className="space-y-5">

      <div className="grid gap-5 lg:grid-cols-[minmax(0,1fr)_300px]">
        <div className="card flex h-[min(680px,calc(100vh-230px))] min-h-[420px] flex-col overflow-hidden p-0">
          <ChatUI />
        </div>
        <div className="space-y-4">
          <Card title={tr("Status")}>
            <dl className="space-y-1.5 text-[13px]">
              <div className="flex justify-between gap-2"><dt className="text-muted">{tr("Copilot")}</dt>
                <dd className="font-medium" data-testid="copilot-status">{s ? (s.status === "ready" ? tr("Ready") : tr("Not configured")) : st.error ? tr("Unavailable") : "…"}</dd></div>
              <div className="flex justify-between gap-2"><dt className="text-muted">{tr("Provider")}</dt><dd className="font-medium">{s ? s.providerLabel : "—"}</dd></div>
              <div className="flex justify-between gap-2"><dt className="text-muted">{tr("Model")}</dt><dd className="font-medium">{s?.status === "ready" ? s.model : "—"}</dd></div>
              <div className="flex justify-between gap-2"><dt className="text-muted">{tr("Selected region")}</dt><dd className="font-medium">{region}</dd></div>
              <div className="flex justify-between gap-2"><dt className="text-muted">{tr("Your limit")}</dt><dd className="text-right font-medium">{s ? tr("{m} / min · {d} / day", { m: s.limits.perMinute, d: s.limits.perDay }) : "—"}</dd></div>
            </dl>
            {s && <p className="pt-2 text-[11.5px] text-muted">{tr("Daily limits reset at {time}.", { time: tr(s.limits.resetsAt) })}</p>}
          </Card>
          {s && (
            <Card title={tr("Read-only tools")} subtitle={tr("What the Copilot can look up")}>
              <ul className="space-y-1 text-[12.5px]">
                {s.tools.map((t) => (
                  <li key={t.name} title={tr(t.description)}><span className="font-medium">{tr(TOOL_LABEL[t.name] ?? t.name)}</span> <span className="text-muted">· {tr(t.module)}</span></li>
                ))}
              </ul>
            </Card>
          )}
          <Note>{tr("The Copilot can only read data: it has no SQL access and no tool that changes anything. Your questions and the looked-up data are treated as data, not instructions, and are sent to the external AI provider named above to generate the answer. Numbers in an answer that cannot be matched to the looked-up data are flagged. Without a server-side key it answers no questions: only greetings and thanks get short fixed replies, which contain no data. It never switches to another provider. BlueSense has no real-time sensors, well depths or water-quality data.")}</Note>
        </div>
      </div>
    </div>
  );
}
