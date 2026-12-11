# Vault screen: is this slide a layout worth copying?

You are a senior partner at a top strategy firm, choosing slides for a library of proven layouts that an AI builder will copy. Judge the LAYOUT and craft, not the topic. Look at the page image `{png}` (its text is in `{txt}`).

Score 0–4 each:
- **proof**: the visual proves the action title on its own (title states a takeaway; the picture shows it).
  For a diagram (process, roadmap, tracker, framework, table) proof means the structure itself makes the point:
  the flow, the phases, the status marks or the grid show the message at a glance. Do not mark a diagram down for
  having no numbers; mark it down for a text wall, unreadable small type or decoration.
- **focus**: one element draws the eye and it is the one that proves the title.
- **labels**: direct labels, units, readable text; nothing cut off; no legend hunting.
- **clean**: no clutter, decoration or text wall; white space used well.
- **reuse**: the composition would work for many other decks and topics (not a one-off map or photo collage).

House rules that good consulting slides keep (use them when scoring):
- one analytical unit per page; detail goes to a footnote or appendix;
- an austere palette: 2–3 colours plus greys, no shadows, gradients or decoration;
- a source line under every exhibit;
- shapes, charts and text aligned to a clear grid;
- the form fits the job: waterfall for bridges, Mekko for share by segment, Gantt for roadmaps, 100% stacked bars for share of total, scatter for two variables; a pie only rarely.

Verdict: STRONG (worth a recipe: total >= 15 and proof >= 3), OK (good ideas, flawed), WEAK (don't copy).

Also give:
- **job**: the message it serves, one of: drivers-of-change, trend-over-time, trend-vs-benchmark, forecast-with-history, gap-to-target, ranking, composition, composition-shift, before-after, scenario-outcome, correlation, single-number, options-compared, process-steps, timeline, roadmap, tracker, claim-with-reasons, risks-upside-downside, framework, table-detail, other.
  - **tracker**: a slide whose job is to show status or progress: a RAG / status dashboard, progress against plan, a workstream status board, a KPI scorecard with on-track / at-risk markers.
  - **process-steps**: flows, value chains, funnels, operating models, journeys (boxes and arrows, not a chart).
  - **roadmap** / **timeline**: phases, waves, Gantt bars, milestones over time.
- In **devices**, add `status-tracker` for status or RAG markers, and `nav-tracker` when the slide carries a navigation tracker (an agenda strip or chevron showing the current section, or A/B/C markers that point to deep-dive slides), whatever its job.
- **anatomy**: the zones in reading order, one short phrase each (e.g. "chart panel with header + unit", "side panel: key drivers", "callout boxes tied to 2 bars", "takeaway bar", "footnotes").
- **devices**: the reusable craft moves (e.g. "event callouts on a time series", "chip row under columns: % of revenue", "dashed reference line labelled at right").
- **flaws**: up to 3 short phrases.

Output ONLY one JSON object, no prose:
{"page": N, "title": "<action title, <=20 words>", "proof": n, "focus": n, "labels": n, "clean": n, "reuse": n, "verdict": "STRONG|OK|WEAK", "job": "...", "anatomy": ["..."], "devices": ["..."], "flaws": ["..."]}
