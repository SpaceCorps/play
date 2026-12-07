// The status page's second chart: how many different pilots played each day, as a 7-day rolling
// average or day by day. The numbers come from the SpaceCorps status service
// (https://spacecorps.tech/api/status/daily, read-only, no cookies; see data-endpoint in index.html),
// which keeps the game's own count. Plain SVG, no library. All text from the API goes in with textContent.
import {
  dailyModel,
  dayLabel,
  dayTicks,
  fmtNum,
  nearest,
  pathOf,
  yScale,
} from "./status-chart.js?v=daily1";

const root = document.getElementById("daily");
const ENDPOINT = root.dataset.endpoint;
const SVG = "http://www.w3.org/2000/svg";
const LOCALE = undefined; // the visitor's own
const CAPTION = {
  week: "Last 7 days",
  month: "Last 30 days",
  quarter: "Last 3 months",
  year: "Last year",
  all: "Since the very beginning",
};
const MODE_NAME = { avg: "7-day average", day: "per day" };

const el = (name, attrs = {}, text) => {
  const e = document.createElementNS(SVG, name);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (text !== undefined) e.textContent = text;
  return e;
};
const h = (tag, cls, text) => {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text !== undefined) e.textContent = text;
  return e;
};

const nowEl = root.querySelector("#dy-now");
const plot = root.querySelector("#dy-plot");
const caption = root.querySelector("#dy-caption");
const note = root.querySelector("#dy-note");
const tableBox = root.querySelector("#dy-table");
const details = root.querySelector("details");
const rangeButtons = [...root.querySelectorAll("[data-range]")];
const modeButtons = [...root.querySelectorAll("[data-mode]")];

let range = "month";
let mode = "avg"; // "avg": the 7-day rolling average; "day": the pilots of each day
let data = null;
let model = null;
let cursor = -1;
const cache = new Map(); // range -> the last answer

const longDate = (t) =>
  new Date(t * 1000).toLocaleDateString(LOCALE, { dateStyle: "medium", timeZone: "UTC" });

/* ---- data ---- */
async function load(r, { quiet = false } = {}) {
  if (!quiet && r === range) plot.classList.add("busy");
  try {
    // (no answer in 15 s counts as a failure: the page must never stay on "Loading")
    const res = await fetch(`${ENDPOINT}?range=${r}`, {
      headers: { accept: "application/json" },
      signal: AbortSignal.timeout(15_000),
    });
    if (!res.ok) throw new Error(String(res.status));
    const json = await res.json();
    cache.set(r, json);
    if (r === range) show(json);
  } catch {
    if (r === range && !cache.has(r)) fail();
  } finally {
    if (r === range) plot.classList.remove("busy");
  }
}

function selectRange(r) {
  range = r;
  for (const b of rangeButtons) b.setAttribute("aria-pressed", String(b.dataset.range === r));
  if (cache.has(r)) show(cache.get(r));
  load(r);
}

function selectMode(m) {
  mode = m;
  for (const b of modeButtons) b.setAttribute("aria-pressed", String(b.dataset.mode === m));
  if (data) show(data);
}

function fail() {
  plot.replaceChildren(
    h("p", "st-msg", "The pilots per day are not available right now. Try again in a minute."),
  );
  caption.textContent = "";
  nowEl.replaceChildren();
}

/* ---- the numbers now ---- */
function tile(name, value, state) {
  const t = h("div", "st-tile");
  t.append(
    h("span", "st-name", name),
    h("span", "st-value", value),
    h("span", "st-state plain", state),
  );
  return t;
}

function renderNow() {
  const all = model.all;
  const today = all.find((p) => p.today);
  const done = all.filter((p) => !p.today);
  const last = done[done.length - 1];
  const lastAvg = [...done].reverse().find((p) => p.avg !== null);
  const tiles = [];
  if (lastAvg) tiles.push(tile("7-day average", fmtNum(lastAvg.avg), `to ${longDate(lastAvg.t)}`));
  if (last) tiles.push(tile("Yesterday", String(last.pilots), longDate(last.t)));
  if (today) tiles.push(tile("Today so far", String(today.pilots), "since 00:00 UTC"));
  nowEl.replaceChildren(...tiles);
}

/* ---- the chart ---- */
function show(json) {
  data = json;
  model = dailyModel(json, mode);
  plot.setAttribute(
    "aria-label",
    `${mode === "avg" ? "Line" : "Bar"} chart of different pilots ${MODE_NAME[mode]}. Use the left and right arrow keys to read values, or open the table below.`,
  );
  renderNow();
  renderChart();
  renderTable();
  caption.textContent = `${CAPTION[json.range] ?? CAPTION.month} · ${MODE_NAME[mode]} · days in UTC`;
  const parts = [];
  if (json.since)
    parts.push(
      `The count begins on ${longDate(json.since)}${range === "all" || json.from <= json.since ? ", so this range starts there" : ""}.`,
    );
  parts.push(
    "A pilot counts once a day, however long or often they play. The 7-day average is the mean of a day and the six before it; today is not over, so it has no average yet.",
  );
  note.textContent = parts.join(" ");
}

function geometry() {
  const w = Math.max(280, Math.floor(plot.clientWidth));
  const hgt = w < 520 ? 240 : 300;
  return { w, h: hgt, l: w < 520 ? 34 : 42, r: 12, t: 14, b: 28 };
}

function renderChart() {
  if (!model) return;
  const pts = model.points;
  if (!pts.length) {
    plot.replaceChildren(
      h(
        "p",
        "st-msg",
        model.all.length
          ? "Not enough days yet for a 7-day average. Switch to Per day to see each day."
          : "No days recorded yet.",
      ),
    );
    return;
  }
  const g = geometry();
  const days = model.all; // every day of the window, one slot each, so bars and line share the axis
  const n = days.length;
  const slot = (g.w - g.l - g.r) / n;
  const index = new Map(days.map((p, i) => [p.t, i]));
  const x = (t) => g.l + (index.get(t) + 0.5) * slot;
  const peak = Math.max(1, ...pts.map((p) => p.value));
  const ys = yScale(peak);
  const y = (v) => g.t + (1 - v / ys.top) * (g.h - g.t - g.b);

  const svg = el("svg", {
    viewBox: `0 0 ${g.w} ${g.h}`,
    width: g.w,
    height: g.h,
    "aria-hidden": "true",
  });
  for (const v of ys.ticks) {
    svg.append(
      el("line", { x1: g.l, x2: g.w - g.r, y1: y(v), y2: y(v), class: v === 0 ? "axis" : "grid" }),
    );
    svg.append(
      el("text", { x: g.l - 8, y: y(v) + 4, class: "tick", "text-anchor": "end" }, String(v)),
    );
  }
  const withYear = days[n - 1].t - days[0].t > 300 * 86400;
  for (const i of dayTicks(n, g.w < 520 ? 4 : 6)) {
    const px = g.l + (i + 0.5) * slot;
    svg.append(el("line", { x1: px, x2: px, y1: g.h - g.b, y2: g.h - g.b + 4, class: "axis" }));
    svg.append(
      el(
        "text",
        {
          x: px,
          y: g.h - 8,
          class: "tick",
          "text-anchor": px < g.l + 24 ? "start" : px > g.w - g.r - 24 ? "end" : "middle",
        },
        dayLabel(days[i].t, withYear, LOCALE),
      ),
    );
  }
  if (mode === "day") {
    const bw = Math.max(1, slot * (n > 60 ? 0.9 : 0.7));
    for (const p of pts)
      svg.append(
        el("rect", {
          x: x(p.t) - bw / 2,
          y: y(p.value),
          width: bw,
          height: Math.max(0, y(0) - y(p.value)),
          rx: Math.min(2, bw / 4),
          class: p.today ? "bar today" : "bar",
        }),
      );
  } else {
    // runs of consecutive days that have an average
    const runs = [];
    let run = [];
    let prev = -2;
    for (const p of pts) {
      const i = index.get(p.t);
      if (i !== prev + 1 && run.length) {
        runs.push(run);
        run = [];
      }
      run.push([x(p.t), y(p.value)]);
      prev = i;
    }
    if (run.length) runs.push(run);
    for (const r of runs) {
      if (r.length === 1) {
        svg.append(el("circle", { cx: r[0][0], cy: r[0][1], r: 2.5, class: "avg-dot" }));
        continue;
      }
      svg.append(
        el("path", {
          d: `${pathOf(r)}L${r[r.length - 1][0].toFixed(1)} ${y(0)}L${r[0][0].toFixed(1)} ${y(0)}Z`,
          class: "area",
        }),
      );
      svg.append(el("path", { d: pathOf(r), class: "line avg" }));
    }
  }
  const cross = el("line", { y1: g.t, y2: g.h - g.b, class: "cross", visibility: "hidden" });
  const dot = el("circle", { r: 4, class: "dot avg-dot", visibility: "hidden" });
  svg.append(cross, dot);
  plot.replaceChildren(svg, tip);

  const times = days.map((p) => p.t);
  const place = (idx) => {
    cursor = idx;
    const p = days[idx];
    const px = x(p.t);
    cross.setAttribute("x1", px);
    cross.setAttribute("x2", px);
    cross.setAttribute("visibility", "visible");
    if (mode === "avg" && p.value !== null) {
      dot.setAttribute("cx", px);
      dot.setAttribute("cy", y(p.value));
      dot.setAttribute("visibility", "visible");
    } else dot.setAttribute("visibility", "hidden");
    fillTip(p);
    tip.hidden = false;
    const tw = tip.offsetWidth;
    tip.style.left = `${Math.min(Math.max(px + 14 > g.w - tw ? px - tw - 14 : px + 14, 4), g.w - tw - 4)}px`;
    tip.style.top = `${g.t + 4}px`;
  };
  const hide = () => {
    cursor = -1;
    cross.setAttribute("visibility", "hidden");
    dot.setAttribute("visibility", "hidden");
    tip.hidden = true;
  };
  plot.onpointermove = (e) => {
    const r = svg.getBoundingClientRect();
    const i = Math.floor((e.clientX - r.left - g.l) / slot);
    place(nearest(times, times[Math.min(n - 1, Math.max(0, i))]));
  };
  plot.onpointerleave = hide;
  plot.onfocus = () => place(cursor >= 0 ? cursor : n - 1);
  plot.onblur = hide;
  plot.onkeydown = (e) => {
    if (e.key === "ArrowLeft") place(Math.max(0, (cursor < 0 ? n - 1 : cursor) - 1));
    else if (e.key === "ArrowRight") place(Math.min(n - 1, (cursor < 0 ? n - 1 : cursor) + 1));
    else if (e.key === "Escape") hide();
    else return;
    e.preventDefault();
  };
  if (cursor >= 0 && cursor < n) place(cursor);
}

const tip = h("div", "st-tip");
tip.hidden = true;
tip.setAttribute("aria-hidden", "true");

function fillTip(p) {
  const row = (name, value) => {
    const r = h("div", "st-tip-row");
    r.append(h("span", "st-tip-name", name), h("strong", "st-tip-val", value));
    return r;
  };
  tip.replaceChildren(
    h("div", "st-tip-time", `${longDate(p.t)} (UTC)`),
    row(p.today ? "Pilots so far" : "Pilots", String(p.pilots)),
    row("7-day average", p.avg === null ? "–" : fmtNum(p.avg)),
  );
}

/* ---- the table view ---- */
function renderTable() {
  if (!details.open || !model) return;
  const table = h("table");
  const head = h("tr");
  head.append(h("th", "", "Day (UTC)"), h("th", "num", "Pilots"), h("th", "num", "7-day average"));
  const thead = h("thead");
  thead.append(head);
  const body = h("tbody");
  for (const p of model.all.slice().reverse()) {
    const tr = h("tr");
    tr.append(
      h("td", "", longDate(p.t) + (p.today ? " (so far)" : "")),
      h("td", "num", String(p.pilots)),
      h("td", "num", p.avg === null ? "–" : fmtNum(p.avg)),
    );
    body.append(tr);
  }
  table.append(thead, body);
  tableBox.replaceChildren(table);
}

/* ---- wiring ---- */
for (const b of rangeButtons) b.addEventListener("click", () => selectRange(b.dataset.range));
for (const b of modeButtons)
  b.addEventListener("click", () => {
    if (b.dataset.mode !== mode) selectMode(b.dataset.mode);
  });
details.addEventListener("toggle", renderTable);
let resizeTimer = 0;
new ResizeObserver(() => {
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(renderChart, 80);
}).observe(plot);
setInterval(() => {
  if (!document.hidden) load(range, { quiet: true });
}, 300_000);
selectRange("month");
