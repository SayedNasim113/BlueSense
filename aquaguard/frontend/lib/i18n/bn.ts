/**
 * Bengali interface text, keyed by the English source string, split by area. Plain, everyday Bengali for ordinary
 * readers; terms of art (GRACE, ET0, AQUASTAT, SDG, FAO-56) and units stay as they are. Placeholders `{name}` are kept.
 * Later parts override earlier ones only for identical keys (kept consistent).
 */
import { COMMAND } from "./bn/command";
import { COMMON } from "./bn/common";
import { COPILOT } from "./bn/copilot";
import { EXPLORER } from "./bn/explorer";
import { EXTRA } from "./bn/extra";
import { FLOW } from "./bn/flow";
import { MODULES_BN } from "./bn/modules";
import { PLACES } from "./bn/places";

export const BN: Record<string, string> = { ...COMMON, ...COMMAND, ...EXPLORER, ...FLOW, ...MODULES_BN, ...PLACES, ...EXTRA, ...COPILOT };
