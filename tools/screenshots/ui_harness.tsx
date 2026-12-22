// NEXUSWAVE - shows the chain view component of NEXUSWAVE-UI with example stages, only to take its picture.
// Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
// capture_programs.py copies it into NEXUSWAVE-UI and bundles it there.

import { createRoot } from "react-dom/client";
import { ChainView, LANGUAGES, type Stage } from "./src/index";

const healthy: Stage[] = [
  { nodeId: "audio-dsp-sim", role: "AUDIO-DSP", status: "ok" },
  { nodeId: "ip-mpx-sim", role: "IP-MPX", status: "ok" },
];
const troubled: Stage[] = [
  { nodeId: "audio-dsp-sim", role: "AUDIO-DSP", status: "ok" },
  { nodeId: "ip-mpx-sim", role: "IP-MPX", status: "degraded" },
  { nodeId: "rds-sim", role: "RDS", status: "fault" },
  { nodeId: "monitor-sim", role: "MONITOR", status: "unknown" },
];

createRoot(document.getElementById("root") as HTMLElement).render(
  <>
    <ChainView stages={healthy} texts={LANGUAGES.en} />
    <ChainView stages={troubled} texts={LANGUAGES.en} />
  </>,
);
