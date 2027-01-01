import { getIndex, getModule, getSolutionCode, getExtra } from "./data.js";
import * as store from "./store.js";
import * as cloud from "./cloud.js";
import { moHopEmail, xuLyLinkDatLai } from "./mat-khau.js";
import { grade, summarize } from "./cham.js";
import { runPython, available as pythonAvailable } from "./chay-python.js";

const main = document.getElementById("main");
const accountBox = document.getElementById("account");

const LEVELS = { nhan_biet: "Nhận biết", van_dung: "Vận dụng", mo_rong: "Mở rộng" };
const TYPES = { code: "Lập trình", tinh_toan: "Tính toán", ly_thuyet: "Lý thuyết" };
const SUP = { "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "ⁿ": "n" };

let syncStatus = "";
let pushTimer = null;

/* ---------- tiện ích dựng DOM ---------- */

function el(tag, attrs, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs || {})) {
    if (value === false || value == null) continue;
    if (key === "class") node.className = value;
    else if (key.startsWith("on")) node.addEventListener(key.slice(2), value);
    else if (value === true) node.setAttribute(key, "");
    else node.setAttribute(key, value);
  }
  for (const child of children.flat(Infinity)) {
    if (child == null || child === false) continue;
    node.append(child.nodeType ? child : document.createTextNode(String(child)));
  }
  return node;
}

// Chữ số mũ Unicode được đổi sang <sup> để mọi chữ số mũ dùng cùng một font.
function rich(text) {
  const frag = document.createDocumentFragment();
  let plain = "";
  let sup = "";
  const flush = () => {
    if (plain) { frag.append(plain); plain = ""; }
    if (sup) { frag.append(el("sup", null, sup)); sup = ""; }
  };
  for (const ch of String(text)) {
    if (SUP[ch] !== undefined) {
      if (plain) { frag.append(plain); plain = ""; }
      sup += SUP[ch];
    } else {
      if (sup) { frag.append(el("sup", null, sup)); sup = ""; }
      plain += ch;
    }
  }
  flush();
  return frag;
}

const num = (value) => Number(value).toLocaleString("vi-VN", { maximumFractionDigits: 1 });
const pct = (ratio) => `${Math.round(ratio * 100)}%`;

// Báo "mở tab mới" cho trình đọc màn hình qua aria-describedby, không thêm chữ lên trang.
function extLink(url, label) {
  return el("a", { href: url, target: "_blank", rel: "noopener noreferrer", "aria-describedby": "tab-moi" }, label);
}

const wordCount = (text) => String(text).trim().split(/\s+/).filter(Boolean).length;

// Phần dài gập sẵn: bấm tiêu đề để mở.
function folded(summary, ...children) {
  return el("details", { class: "fold" }, el("summary", null, summary), ...children);
}

// Tách câu: cắt sau . ! ? khi theo sau là khoảng trắng rồi chữ hoa hoặc mở ngoặc. Ghép lại các phần luôn ra đúng chuỗi gốc.
// Sau dấu chấm: câu mới khi theo sau là chữ hoặc "(" (đề có câu bắt đầu bằng tên biến viết thường).
// Sau ? và !: chỉ khi theo sau là chữ hoa, vì tên mục tiếng Anh như "What is the shell?" nằm giữa câu.
const sentences = (text) => String(text).trim().split(/(?<=\.)\s+(?=[\p{L}(])|(?<=[!?])\s+(?=[\p{Lu}(])/u);

// Tách đoạn dài: giữ `keep` câu đầu (tối đa 2), phần còn lại gập.
function shortPara(text, label = "Chi tiết", keep = 2) {
  const parts = sentences(text);
  if (parts.length <= keep) return el("p", null, rich(text));
  return [el("p", null, rich(parts.slice(0, keep).join(" "))), folded(label, ...paras(parts.slice(keep).join(" ")))];
}

// Mỗi đoạn tối đa 2 câu; không gập, không bỏ chữ nào.
function paras(text) {
  const parts = sentences(text);
  const out = [];
  for (let i = 0; i < parts.length; i += 2) out.push(el("p", null, rich(parts.slice(i, i + 2).join(" "))));
  return out;
}

// Đề bài tập: giữ nguyên chữ, tách các ý (a), (b), (c) thành danh sách và chia đoạn tối đa 2 câu.
function promptBlock(text) {
  const pieces = String(text).split(/\s(?=\([a-h]\)\s)/);
  if (pieces.length < 2) return paras(text);
  return [paras(pieces[0]), el("ol", { class: "sub-items", type: "a" },
    pieces.slice(1).map((x) => el("li", null, rich(x.replace(/^\([a-h]\)\s*/, "")))))];
}

function bar(ratio, label) {
  return el("span", { class: "bar", role: "img", "aria-label": `${label}: ${pct(ratio)}` },
    el("span", { style: `width:${Math.round(ratio * 100)}%` }));
}

function setPage(title, navKey, nodes) {
  document.title = title ? `${title} | Lộ trình AI 15 tháng` : "Lộ trình AI 15 tháng";
  for (const link of document.querySelectorAll("[data-nav]")) {
    if (link.dataset.nav === navKey) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
  main.replaceChildren(...nodes.flat(Infinity).filter((node) => node != null && node !== false));
}

function crumbs(...items) {
  const nav = el("nav", { class: "crumbs", "aria-label": "Vị trí" });
  items.forEach((item, i) => {
    if (i) nav.append(" / ");
    nav.append(item.href ? el("a", { href: item.href }, item.label) : el("span", { "aria-current": "page" }, item.label));
  });
  return nav;
}

/* ---------- tính tiến độ ---------- */

function moduleProgress(mod) {
  let done = 0, hours = 0, doneHours = 0;
  for (const lesson of mod.lessons) {
    hours += lesson.hours;
    if (store.isOn("lessons", lesson.id)) { done += 1; doneHours += lesson.hours; }
  }
  return { total: mod.lessons.length, done, hours, doneHours, ratio: hours ? doneHours / hours : 0 };
}

const inScope = (mod) => mod.type === "core" || store.isOn("branches", mod.id);

function overallProgress(index) {
  let hours = 0, doneHours = 0, lessons = 0, doneLessons = 0;
  for (const mod of index.modules) {
    if (!inScope(mod)) continue;
    const p = moduleProgress(mod);
    hours += p.hours; doneHours += p.doneHours; lessons += p.total; doneLessons += p.done;
  }
  return { hours, doneHours, lessons, doneLessons, ratio: hours ? doneHours / hours : 0 };
}

function findLessonInIndex(index, lessonId) {
  for (const mod of index.modules) {
    const i = mod.lessons.findIndex((l) => l.id === lessonId);
    if (i >= 0) return { mod, i };
  }
  return null;
}

function nextStep(index) {
  for (const mod of index.modules) {
    if (!inScope(mod) || mod.status !== "soan_xong") continue;
    const lesson = mod.lessons.find((l) => !store.isOn("lessons", l.id));
    if (lesson) return { mod, lesson };
  }
  return null;
}

/* ---------- Lộ trình chung ---------- */

function monthKey(months) {
  const m = /(\d{2})\/(\d{4})\s*$/.exec(months || "");
  return m ? `${m[2]}-${m[1]}` : null;
}

const byId = (index, id) => index.modules.find((m) => m.id === id);

// Các module phải học trước (kể cả chính nó), xếp theo thứ tự trong mục lục.
function closure(index, ids) {
  const seen = new Set();
  const visit = (id) => {
    const mod = byId(index, id);
    if (!mod || seen.has(id)) return;
    seen.add(id);
    mod.prerequisites.forEach(visit);
  };
  (ids || []).forEach(visit);
  return index.modules.filter((m) => seen.has(m.id));
}

function stopRow(mod, branches) {
  const p = moduleProgress(mod);
  const classes = ["core"];
  if (p.done && p.done === p.total) classes.push("is-done");
  else if (p.done) classes.push("is-started");
  const title = el("h2", { class: "stop-title" },
    el("a", { href: `#/module/${mod.id}` }, el("span", { class: "code-id" }, mod.id), mod.title));
  const facts = [mod.months, `${num(mod.hours)} giờ`, `${mod.lessons.length} bài`].join(" · ");
  const opens = branches.filter((b) => b.prerequisites[0] === mod.id);
  const body = el("div", null, title,
    el("p", { class: "meta" }, facts, mod.status === "du_kien" ? [" ", el("span", { class: "tag tag-pencil" }, "chưa soạn")] : null),
    el("p", null, "Sản phẩm: ", mod.final_project),
    opens.length
      ? el("p", { class: "meta" }, "Mở nhánh ", opens.map((b, i) => [i ? ", " : "", el("a", { href: `#/module/${b.id}`, title: b.title, "aria-label": `${b.id} ${b.title}` }, b.id)]))
      : null);
  const side = el("div", { class: "stop-side" },
    `${p.done}/${p.total}`,
    bar(p.ratio, `Tiến độ ${mod.id}`));
  return el("li", { class: classes.join(" ") }, el("div", { class: "rail" }, el("span", { class: "node" })), el("div", { class: "stop" }, body, side));
}

function milestoneRow(m) {
  return el("li", { class: "milestone" },
    el("div", { class: "rail" }, el("span", { class: "node" })),
    el("div", { class: "stop" }, el("p", null, el("strong", null, "Mốc thi: ", m.title), `, ${m.when}`)));
}

// Mọi khối lõi đều bắt buộc, nên trang Lộ trình chỉ dẫn sang mục Cuộc thi.
function coverageTable(index, contestData) {
  if (!contestData) return null;
  return el("p", null, el("a", { class: "btn btn-line", href: "#/cuoc-thi" }, "Chọn cuộc thi"));
}

async function renderRoadmap() {
  const index = await getIndex();
  const contestData = await getExtra("contests");
  const cores = index.modules.filter((m) => m.type === "core");
  const branches = index.modules.filter((m) => m.type === "branch");
  const all = overallProgress(index);
  const next = nextStep(index);

  const rows = [];
  const placed = new Set();
  cores.forEach((core) => {
    rows.push(stopRow(core, branches));
    const end = monthKey(core.months);
    for (const m of index.milestones) {
      if (!placed.has(m.id) && end && m.sort.slice(0, 7) <= end) { rows.push(milestoneRow(m)); placed.add(m.id); }
    }
  });
  for (const m of index.milestones) if (!placed.has(m.id)) rows.push(milestoneRow(m));
  // Module không phải lõi cũng không phải nhánh của cuộc thi nào (ví dụ module mới thêm bằng file JSON) vẫn phải tới được từ đây.
  const chosen = contestData ? contestData.contests.filter((c) => store.isOn("contests", c.id)).length : 0;
  const coreHours = cores.reduce((sum, m) => sum + m.hours, 0);

  setPage("", "lo-trinh", [
    el("div", { class: "page-head" },
      el("h1", null, "Lộ trình chung"),
      el("p", { class: "lede" }, `${cores.length} khối lõi · ${num(coreHours)} giờ · 01/2027–03/2028`)),
    el("dl", { class: "summary" },
      el("div", null, el("dt", null, "Đã hoàn thành"), el("dd", null, pct(all.ratio), " ", el("small", null, `${num(all.doneHours)}/${num(all.hours)} giờ`))),
      el("div", null, el("dt", null, "Bài đã học"), el("dd", null, `${all.doneLessons}`, " ", el("small", null, `trên ${all.lessons} bài`))),
      el("div", null, el("dt", null, "Cuộc thi đã chọn"), el("dd", null, el("a", { href: "#/cuoc-thi" }, `${chosen}`)))),
    next
      ? el("p", { class: "row-actions" }, el("a", { class: "btn", href: `#/bai/${next.lesson.id}` }, "Học tiếp"), el("span", { class: "meta" }, `${next.mod.id} · ${next.lesson.title}`))
      : null,
    el("ol", { class: "route" }, rows),
    coverageTable(index, contestData),
  ]);
}

/* ---------- Cuộc thi ---------- */

const SRC = { trang: "trang đã mở 21/12/2026", khao_sat: "bản khảo sát 21/12/2026" };

function contestScope(index, contest) {
  const listed = Array.isArray(contest.core) ? contest.core : [];
  const core = index.modules.filter((m) => listed.includes(m.id));
  // Khối không được cuộc thi đòi nhưng nằm trước trên đường học tuần tự.
  const onTheWay = closure(index, listed).filter((m) => !listed.includes(m.id));
  const branches = contest.branches.map((id) => byId(index, id)).filter(Boolean);
  return { core, onTheWay, branches, all: [...core, ...branches] };
}

function scopeProgress(mods) {
  let hours = 0, doneHours = 0;
  for (const mod of mods) { const p = moduleProgress(mod); hours += p.hours; doneHours += p.doneHours; }
  return { hours, doneHours, ratio: hours ? doneHours / hours : 0 };
}

function setContest(index, data, contest, on) {
  store.setOn("contests", contest.id, on);
  if (on) {
    for (const id of contest.branches) store.setOn("branches", id, true);
    return;
  }
  // Bỏ chọn: chỉ tắt nhánh không còn cuộc thi đã chọn nào khác cần tới.
  const stillNeeded = new Set(data.contests.filter((c) => c.id !== contest.id && store.isOn("contests", c.id)).flatMap((c) => c.branches));
  for (const id of contest.branches) if (!stillNeeded.has(id)) store.setOn("branches", id, false);
}

// Một dòng cho một nhánh: tên, giờ, số bài, ô "Học nhánh này".
function branchLine(b, onToggle, key) {
  const p = moduleProgress(b);
  const id = `chon-${b.id}${key ? "-" + key : ""}`;
  return el("li", { class: "branch-line" },
    el("a", { class: "branch-name", href: `#/module/${b.id}` }, el("span", { class: "code-id" }, b.id), " ", b.title),
    el("span", { class: "meta" }, `${num(b.hours)} giờ, ${p.done}/${p.total} bài`),
    el("label", { class: "check", for: id },
      el("input", { type: "checkbox", id, "data-branch": b.id, "data-focus": id, checked: store.isOn("branches", b.id),
        onchange: (event) => { store.setOn("branches", b.id, event.target.checked); onToggle(id); } }),
      "Học nhánh này"));
}

async function renderContests(focusId) {
  const index = await getIndex();
  const data = await getExtra("contests");
  if (!data) return renderMissing("Chưa có file content/contests.json.");

  const row = (c) => {
    const scope = contestScope(index, c);
    const p = scopeProgress(scope.branches);
    const picked = store.isOn("contests", c.id);
    return el("li", { class: picked ? "contest is-picked" : "contest" },
      el("a", { class: "contest-name", href: `#/cuoc-thi/${c.id}` }, c.title),
      el("span", { class: "contest-when" }, c.earliest),
      el("span", { class: "contest-side" },
        el("span", { class: "tag" }, c.level || "chưa xếp"),
        scope.branches.length ? scope.branches.map((b) => el("span", { class: "tag tag-pencil" }, b.id)) : el("span", { class: "tag" }, "không cần nhánh"),
        picked ? el("span", { class: "tag tag-mark" }, "đã chọn") : null,
        scope.branches.length ? el("span", { class: "meta" }, pct(p.ratio)) : null));
  };

  setPage("Cuộc thi", "cuoc-thi", [
    el("div", { class: "page-head" }, el("h1", null, "Cuộc thi"),
      el("p", { class: "lede" }, "Bấm tên cuộc thi để xem nhánh cần học thêm. Tám khối lõi học chung cho mọi cuộc.")),
    data.groups.map((group) => [
      el("h2", null, group.title),
      el("ol", { class: "contest-list" }, data.contests.filter((c) => c.group === group.id).map(row)),
    ]),
  ]);
  if (focusId) document.querySelector(`[data-focus="${focusId}"]`)?.focus();
}

async function renderContest(id, focus) {
  const index = await getIndex();
  const data = await getExtra("contests");
  const contest = data && data.contests.find((c) => c.id === id);
  if (!contest) return renderMissing(`Không có cuộc thi ${id}.`, "#/cuoc-thi", "Không tìm thấy cuộc thi");
  const scope = contestScope(index, contest);
  const p = scopeProgress(scope.branches);
  const picked = store.isOn("contests", contest.id);

  let next = null;
  for (const mod of scope.branches) {
    if (mod.status !== "soan_xong") continue;
    const lesson = mod.lessons.find((l) => !store.isOn("lessons", l.id));
    if (lesson) { next = { mod, lesson }; break; }
  }

  const pickBtn = el("button", { class: picked ? "btn btn-done" : "btn", type: "button", "aria-pressed": String(picked), "data-focus": "chon-cuoc-thi",
    onclick: () => { setContest(index, data, contest, !picked); renderContest(id, true); } },
    picked ? "Bỏ chọn" : "Chọn cuộc này");

  setPage(contest.title, "cuoc-thi", [
    crumbs({ href: "#/cuoc-thi", label: "Cuộc thi" }, { label: contest.title }),
    el("div", { class: "page-head" }, el("h1", null, contest.title),
      el("p", { class: "lede" }, `${contest.level ? "Mức " + contest.level.toLowerCase() : "Chưa xếp mức"}, nên dự ${contest.earliest.charAt(0).toLowerCase()}${contest.earliest.slice(1)}`)),
    el("div", { class: "row-actions" }, pickBtn,
      next ? el("a", { class: "btn btn-line", href: `#/bai/${next.lesson.id}`, "aria-label": `Học tiếp: ${next.mod.id}, bài ${next.lesson.order}` }, "Học tiếp") : null),

    el("h2", null, scope.branches.length ? "Nhánh cần học thêm" : "Không cần nhánh riêng"),
    scope.branches.length
      ? [el("ul", { class: "branch-lines" }, scope.branches.map((b) => branchLine(b, () => renderContest(id, false), contest.id))),
         el("p", { class: "meta" }, `Đã học ${num(p.doneHours)}/${num(p.hours)} giờ của các nhánh này, ${pct(p.ratio)}.`)]
      : el("p", null, "Học xong tám khối lõi là đủ cho cuộc này."),
    scope.branches.map((b) => [
      el("h3", null, el("a", { href: `#/module/${b.id}` }, `${b.id} ${b.title}`)),
      el("p", { class: "meta" }, `Sản phẩm: ${b.final_project}`),
      lessonTable(b, b.status === "soan_xong"),
    ]),

    el("h2", null, "Về cuộc thi"),
    el("dl", { class: "facts" },
      el("dt", null, "Mỗi đội"), el("dd", null, contest.team),
      el("dt", null, "Các mùa"), el("dd", null, contest.seasons),
      contest.deeper ? [el("dt", null, "Vì sao học nhánh"), el("dd", null, contest.deeper)] : null),
    contest.facts.length ? el("ul", null, contest.facts.map((f) => el("li", null, f.text))) : null,

    el("h2", null, "Kênh theo dõi"),
    contest.channels.length
      ? el("ul", null, contest.channels.map((ch) => el("li", null, extLink(ch.url, ch.title),
          ch.verified ? null : [" ", el("span", { class: "tag tag-pencil" }, "Link chưa xác minh")],
          ch.note ? el("span", { class: "meta" }, ` ${ch.note}`) : null)))
      : el("p", null, "Chưa có kênh nào mở được; theo dõi trang của ban tổ chức."),
  ]);
  if (focus) document.querySelector('[data-focus="chon-cuoc-thi"]')?.focus();
}

/* ---------- Hướng dẫn học ---------- */

function paceTable(index) {
  const rows = index.modules.filter((m) => m.type === "core").map((mod) => {
    const m = /^(\d{2})(?:–(\d{2}))?\/(\d{4})$/.exec(mod.months || "");
    const months = m ? (m[2] ? Number(m[2]) - Number(m[1]) + 1 : 1) : null;
    const weeks = months ? months * 52 / 12 : null;
    return el("tr", null,
      el("td", null, el("a", { href: `#/module/${mod.id}` }, el("span", { class: "code-id" }, mod.id), " ", mod.title)),
      el("td", null, mod.months),
      el("td", { class: "n" }, `${num(mod.hours)}`),
      el("td", { class: "n" }, weeks ? `${Math.round(weeks)}` : ""),
      el("td", { class: "n" }, weeks ? `${num(Math.round(mod.hours / weeks * 10) / 10)}` : ""));
  });
  return el("div", { class: "table-scroll" }, el("table", { class: "ruled" },
    el("thead", null, el("tr", null, el("th", { scope: "col" }, "Khối"), el("th", { scope: "col" }, "Tháng"), el("th", { class: "n", scope: "col" }, "Giờ"),
      el("th", { class: "n", scope: "col" }, "Số tuần"), el("th", { class: "n", scope: "col" }, "Giờ mỗi tuần"))),
    el("tbody", null, rows)));
}

async function renderGuide() {
  const index = await getIndex();
  const guide = await getExtra("guide");
  if (!guide) return renderMissing("Chưa có file content/guide.json.");
  const next = nextStep(index);
  const block = (b) => {
    if (b.p) return el("p", null, rich(b.p));
    if (b.steps) return el("ol", null, b.steps.map((t) => el("li", null, rich(t))));
    if (b.points) return el("ul", null, b.points.map((t) => el("li", null, rich(t))));
    if (b.widget === "pace") return paceTable(index);
    if (b.links) return el("p", { class: "row-actions" }, b.links.map((l) => el("a", { class: "btn btn-plain", href: l.href }, l.label)));
    return null;
  };
  // Mỗi mục là một khối gập; #/huong-dan/<mục> mở sẵn mục đó.
  const want = (/^#\/huong-dan\/([\w-]+)$/.exec(location.hash) || [])[1];
  const section = (s) => el("details", { class: "fold guide-part", id: s.id, open: s.id === want },
    el("summary", null, el("h2", null, s.title)), s.blocks.map(block));
  setPage(guide.title, "huong-dan", [
    el("div", { class: "page-head" }, el("h1", null, guide.title)),
    next ? el("p", { class: "row-actions" }, el("a", { class: "btn", href: `#/bai/${next.lesson.id}` }, "Học tiếp"), el("span", { class: "meta" }, `${next.mod.id} · ${next.lesson.title}`)) : null,
    guide.sections.map(section),
    guide.note ? folded("Ghi chú", el("p", { class: "meta" }, guide.note)) : null,
  ]);
}

/* ---------- Module ---------- */

function lessonTable(mod, linked) {
  const body = mod.lessons.map((lesson) => {
    const done = store.isOn("lessons", lesson.id);
    return el("tr", { class: done ? "is-done" : null },
      el("td", { class: "n" }, lesson.order),
      el("td", null, linked ? el("a", { href: `#/bai/${lesson.id}` }, lesson.title) : lesson.title),
      el("td", { class: "n" }, num(lesson.hours)),
      el("td", null, done ? el("span", { class: "done-mark", "aria-label": "Đã học" }, "✓") : ""));
  });
  return el("div", { class: "table-scroll" }, el("table", { class: "ruled" },
    el("thead", null, el("tr", null, el("th", { class: "n", scope: "col" }, "Bài"), el("th", { scope: "col" }, "Nội dung"), el("th", { class: "n", scope: "col" }, "Giờ"), el("th", { scope: "col" }, "Đã học"))),
    el("tbody", null, body)));
}

function quizSection(mod) {
  const saved = store.getState().quizzes[mod.id];
  const form = el("form", { class: "quiz", novalidate: true });
  const result = el("div", { "aria-live": "polite" });
  if (saved) result.append(el("p", { class: "meta" }, `Lần chấm gần nhất: ${saved.score}/${saved.total} câu.`));

  const sets = mod.quiz.map((q, qi) => {
    const choices = q.choices.map((choice, ci) => {
      const id = `q${qi}-c${ci}`;
      return el("label", { for: id }, el("input", { type: "radio", name: `q${qi}`, id, value: String(ci) }), el("span", null, rich(choice)));
    });
    return el("fieldset", null, el("legend", null, `Câu ${qi + 1}. `, rich(q.question)), el("div", { class: "choices" }, choices));
  });
  const submit = el("button", { class: "btn", type: "submit" }, "Chấm điểm");
  const redo = el("button", { class: "btn btn-plain", type: "button", hidden: true, onclick: () => { form.replaceWith(quizSection(mod).querySelector("form")); } }, "Làm lại");
  form.append(...sets, el("div", { class: "row-actions" }, submit, redo), result);

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = new FormData(form);
    const missing = mod.quiz.filter((_, qi) => data.get(`q${qi}`) === null).length;
    if (missing) {
      result.replaceChildren(el("p", { class: "verdict bad" }, `Còn ${missing} câu chưa trả lời.`));
      return;
    }
    let score = 0;
    mod.quiz.forEach((q, qi) => {
      const picked = Number(data.get(`q${qi}`));
      const right = q.choices.indexOf(q.answer);
      const ok = picked === right;
      if (ok) score += 1;
      const set = sets[qi];
      set.querySelectorAll("label").forEach((label, ci) => {
        label.classList.toggle("is-right", ci === right);
        label.classList.toggle("is-wrong", ci === picked && !ok);
        label.querySelector("input").disabled = true;
      });
      set.querySelector(".explain")?.remove();
      set.append(el("p", { class: "explain" }, el("span", { class: ok ? "verdict" : "verdict bad" }, ok ? "Đúng. " : "Sai. "), rich(q.explanation)));
    });
    store.setQuiz(mod.id, score, mod.quiz.length);
    submit.hidden = true;
    redo.hidden = false;
    result.replaceChildren(el("p", { class: "score" }, `${score}/${mod.quiz.length}`, " ", el("small", null, "câu đúng")));
    result.scrollIntoView({ block: "nearest" });
  });

  return el("details", { class: "fold", id: "kiem-tra", open: location.hash.endsWith("/kiem-tra") },
    el("summary", null, el("h2", null, `Bài kiểm tra (${mod.quiz.length} câu)`)),
    form);
}

async function renderModule(id) {
  const index = await getIndex();
  const entry = index.modules.find((m) => m.id === id);
  if (!entry) return renderMissing(`Không có module ${id}.`);
  const mod = entry.status === "soan_xong" ? await getModule(id) : null;
  const p = moduleProgress(entry);
  const isBranch = entry.type === "branch";
  const prereq = entry.prerequisites.map((pid, i) => [i ? ", " : "", el("a", { href: `#/module/${pid}` }, pid)]);
  const hoursText = entry.lesson_hours !== entry.hours
    ? `${num(entry.hours)} giờ (các bài cộng ${num(entry.lesson_hours)}) · ${entry.lessons.length} bài`
    : `${num(entry.hours)} giờ · ${entry.lessons.length} bài`;

  const nodes = [
    crumbs(isBranch ? { href: "#/cuoc-thi", label: "Cuộc thi" } : { href: "#/", label: "Lộ trình" }, { label: entry.id }),
    el("div", { class: "page-head" }, el("h1", null, el("span", { class: "code-id" }, entry.id), " ", entry.title),
      mod ? el("p", { class: "lede" }, rich(mod.goal)) : null),
    el("dl", { class: "facts" },
      el("dt", null, "Thời gian"), el("dd", { class: "num" }, `${entry.months} · ${hoursText}`),
      prereq.length ? [el("dt", null, "Học trước"), el("dd", null, prereq)] : null,
      el("dt", null, "Phục vụ"), el("dd", null, entry.for_contests.length
        ? folded(`${entry.for_contests.length} cuộc thi`, el("p", null, entry.for_contests.join("; ")))
        : "Chưa gắn cuộc thi"),
      el("dt", null, "Nguồn"), el("dd", null, entry.sources.join("; ")),
      el("dt", null, "Tiến độ"), el("dd", { class: "num" }, `${p.done}/${p.total} · ${pct(p.ratio)}`, bar(p.ratio, "Tiến độ module"))),
  ];

  if (mod) {
    nodes.push(
      el("h2", null, "Sản phẩm cuối module"),
      shortPara(mod.final_project, "Yêu cầu chi tiết", 1),
      el("details", null, el("summary", null, "Rubric chấm sản phẩm"), el("ul", null, mod.project_rubric.map((r) => el("li", null, rich(r))))),
      el("details", null, el("summary", null, "Điều kiện qua module"), el("ul", null, mod.pass_criteria.map((r) => el("li", null, rich(r))))),
      el("h2", null, "Các bài học"),
      lessonTable(entry, true),
      quizSection(mod));
  } else {
    nodes.push(
      el("h2", null, "Dàn bài dự kiến"),
      el("div", { class: "notice" },
        el("p", null, "Chưa soạn. Dàn bài dựa trên mục lục nguồn chính."),
        entry.outline_note ? shortPara(entry.outline_note, "Ghi chú dàn bài", 1) : null),
      el("p", null, "Sản phẩm: ", entry.final_project),
      lessonTable(entry, false));
  }
  setPage(`${entry.id} ${entry.title}`, isBranch ? "cuoc-thi" : "lo-trinh", nodes);
}

/* ---------- Bài học ---------- */

// Video bài giảng nhúng thẳng từ YouTube bằng mã video mà trang nguồn dùng. Mọi phần khác của bài giữ nguyên.
function videoBlock(src) {
  const frame = el("div", { class: "video-frame" },
    el("iframe", {
      src: `https://www.youtube-nocookie.com/embed/${encodeURIComponent(src.youtube_id)}?rel=0`,
      title: `Video: ${src.title}`, loading: "lazy", allowfullscreen: true,
      referrerpolicy: "strict-origin-when-cross-origin",
      allow: "accelerometer; autoplay; clipboard-write; encrypted-media; fullscreen; gyroscope; picture-in-picture; web-share",
    }));
  // Nút toàn màn hình của trang: phóng khung video (iframe bên trong tự lấp đầy), không rời trang, không mở YouTube.
  const full = el("button", { type: "button", class: "btn btn-line", onclick: () => {
    const req = frame.requestFullscreen || frame.webkitRequestFullscreen;
    if (req) req.call(frame).catch(() => {});
  } }, "Toàn màn hình");
  if (!document.fullscreenEnabled && !document.webkitFullscreenEnabled) full.hidden = true;
  return el("figure", { class: "video" }, frame,
    el("figcaption", { class: "meta video-actions" }, full,
      extLink(`https://www.youtube.com/watch?v=${encodeURIComponent(src.youtube_id)}`, "Mở trên YouTube")));
}

// "Phần cần học": hai câu đầu đi cùng nhãn, phần còn lại chia đoạn tối đa 2 câu (không gập, không bỏ chữ).
function partBlock(text) {
  const parts = sentences(text);
  return [el("p", null, el("strong", null, "Phần cần học: "), rich(parts.slice(0, 2).join(" "))),
    parts.length > 2 ? paras(parts.slice(2).join(" ")) : null];
}

function sourceBlock(src) {
  const tags = [];
  if (src.requires_account) tags.push(el("span", { class: "tag" }, "Cần tài khoản miễn phí"));
  if (!src.verified) tags.push(el("span", { class: "tag tag-pencil" }, "Link chưa xác minh"));
  return el("div", { class: "source" },
    el("div", { class: "title" }, extLink(src.url, src.title)),
    el("p", { class: "meta" }, [src.provider, src.language].filter(Boolean).join(", ")),
    partBlock(src.part),
    src.youtube_id ? videoBlock(src) : null,
    src.note ? folded("Ghi chú nguồn", el("p", { class: "meta" }, src.note)) : null,
    tags.length ? el("div", { class: "tags" }, tags) : null);
}

function steps(text) {
  const parts = String(text).split(/Bước \d+:\s*/).map((s) => s.trim()).filter(Boolean);
  if (parts.length < 2) return el("p", null, rich(text));
  return el("ol", { class: "steps" }, parts.map((part, i) => el("li", null, el("strong", null, `Bước ${i + 1}: `), rich(part))));
}

function exerciseBlock(ex, n, check) {
  const hintBox = el("div", { hidden: true });
  const solutionBox = el("div", { hidden: true });
  let codeLoaded = false;

  const toggle = (button, box, showLabel, hideLabel, fill) => {
    const open = box.hidden;
    if (open) fill();
    box.hidden = !open;
    button.textContent = open ? hideLabel : showLabel;
    button.setAttribute("aria-expanded", String(open));
  };

  const hintBtn = el("button", { class: "btn btn-plain", type: "button", "aria-expanded": "false" }, "Xem gợi ý");
  hintBtn.addEventListener("click", () => toggle(hintBtn, hintBox, "Xem gợi ý", "Ẩn gợi ý", () => {
    if (!hintBox.firstChild) hintBox.append(el("div", { class: "reveal" }, el("h4", null, "Gợi ý"), el("p", null, rich(ex.hint))));
  }));

  const solBtn = el("button", { class: "btn btn-line", type: "button", "aria-expanded": "false" }, "Xem lời giải");
  solBtn.addEventListener("click", () => toggle(solBtn, solutionBox, "Xem lời giải", "Ẩn lời giải", () => {
    if (!solutionBox.firstChild) {
      const codeSlot = el("div");
      solutionBox.append(el("div", { class: "reveal" },
        el("h4", null, "Lời giải từng bước"), steps(ex.solution),
        el("h4", null, "Tiêu chí chấm"), el("p", null, rich(ex.rubric)),
        codeSlot));
      if (ex.solution_file && !codeLoaded) {
        codeLoaded = true;
        getSolutionCode(ex.solution_file).then((code) => {
          if (code === null) { codeSlot.append(el("p", { class: "meta" }, `Không đọc được file ${ex.solution_file}.`)); return; }
          codeSlot.append(
            el("h4", null, ex.type === "code" ? "Mã lời giải" : "Mã kiểm tra đáp số"),
            el("p", { class: "meta" }, ex.solution_file, ex.tested ? ". Đã chạy thử, kết quả đúng." : ". Chưa chạy thử."),
            el("pre", { tabindex: "0" }, el("code", null, code)));
        });
      }
    }
  }));

  const checkId = `xong-${ex.id}`;
  const doneBox = el("input", { type: "checkbox", id: checkId, checked: store.isOn("exercises", ex.id), onchange: (e) => store.setOn("exercises", ex.id, e.target.checked) });

  return el("article", { class: "exercise", id: `bt-${ex.id}` },
    el("div", { class: "exercise-head" }, el("h3", null, `Bài tập ${n}`), el("span", { class: "tag" }, LEVELS[ex.level] || ex.level), el("span", { class: "tag" }, TYPES[ex.type] || ex.type)),
    promptBlock(ex.prompt),
    answerBlock(ex, check, doneBox),
    el("div", { class: "row-actions" }, hintBtn, solBtn,
      el("label", { class: "check", for: checkId }, doneBox, "Đã làm")),
    hintBox, solutionBox);
}

// Ô làm bài ngay trên trang + chấm bằng mã. Bài làm tự lưu (localStorage, đồng bộ lên tài khoản khi đăng nhập).
function answerBlock(ex, check, doneBox) {
  const isCode = ex.type === "code";
  const areaId = `bai-lam-${ex.id}`;
  const area = el("textarea", { id: areaId, class: isCode ? "answer code" : "answer", rows: isCode ? 12 : 7, spellcheck: isCode ? "false" : "true",
    placeholder: isCode ? "# Dán hoặc gõ mã Python của bạn vào đây" : "Viết bài làm của bạn vào đây" });
  area.value = store.getAnswer(ex.id);
  let saveTimer = null;
  const savedNote = el("span", { class: "meta", "aria-live": "polite" }, area.value ? "Đã lưu." : "");
  area.addEventListener("input", () => {
    clearTimeout(saveTimer);
    savedNote.textContent = "Đang lưu…";
    saveTimer = setTimeout(() => { store.setAnswer(ex.id, area.value); savedNote.textContent = "Đã lưu."; }, 500);
  });
  area.addEventListener("blur", () => { clearTimeout(saveTimer); store.setAnswer(ex.id, area.value); savedNote.textContent = area.value ? "Đã lưu." : ""; });
  // Tab trong ô mã: thụt 4 khoảng trắng thay vì nhảy tiêu điểm.
  if (isCode) area.addEventListener("keydown", (e) => {
    if (e.key === "Tab" && !e.shiftKey) { e.preventDefault(); const a = area.selectionStart, b = area.selectionEnd; area.setRangeText("    ", a, b, "end"); area.dispatchEvent(new Event("input")); }
  });

  const outBox = el("div", { class: "run-out", hidden: true });
  const resultBox = el("div", { class: "grade", "aria-live": "polite" });
  let lastRun = null;
  const saved = store.getGrade(ex.id);
  const confirmed = new Set(saved ? saved.ok : []);
  if (saved) resultBox.append(el("p", { class: "meta" }, `Lần chấm gần nhất: ${saved.score}/${saved.total} điểm${saved.score >= saved.pass ? ", đạt" : ""}.`));

  const showRun = (run) => {
    outBox.hidden = false;
    outBox.replaceChildren(...[
      el("h4", null, "Kết quả chạy"),
      run.stdout ? el("pre", { tabindex: "0" }, el("code", null, run.stdout)) : el("p", { class: "meta" }, "Không in gì."),
      run.error ? el("pre", { class: "err", tabindex: "0" }, el("code", null, run.error)) : null,
      run.stderr && !run.error ? el("pre", { class: "err", tabindex: "0" }, el("code", null, run.stderr)) : null].filter(Boolean));
  };

  const runBtn = isCode && pythonAvailable() ? el("button", { class: "btn btn-line", type: "button" }, "Chạy mã") : null;
  const status = el("span", { class: "meta", "aria-live": "polite" });
  if (runBtn) runBtn.addEventListener("click", async () => {
    store.setAnswer(ex.id, area.value);
    runBtn.disabled = true;
    lastRun = await runPython(area.value, "", (t) => { status.textContent = t; });
    status.textContent = "";
    runBtn.disabled = false;
    showRun(lastRun);
  });

  const gradeBtn = el("button", { class: "btn", type: "button" }, "Chấm bài");
  const render = (result) => {
    const rows = result.items.map((it) => {
      const cls = it.status === "dat" || it.status === "xac_nhan" ? "ok" : (it.status === "chua" ? "bad" : "ask");
      const mark = it.status === "dat" ? "✓" : it.status === "xac_nhan" ? "✓" : it.status === "chua" ? "✗" : "?";
      const confirmId = `xn-${ex.id}-${it.i}`;
      const canConfirm = it.status !== "dat";
      return el("li", { class: `crit ${cls}` },
        el("span", { class: "mark", "aria-hidden": "true" }, mark),
        el("div", null,
          el("div", null, rich(it.text), el("span", { class: "meta" }, ` ${it.got}/${it.points} điểm`)),
          it.detail ? el("div", { class: "meta" }, it.detail) : null,
          canConfirm ? el("label", { class: "check small", for: confirmId },
            el("input", { type: "checkbox", id: confirmId, checked: confirmed.has(it.i), onchange: (e) => { if (e.target.checked) confirmed.add(it.i); else confirmed.delete(it.i); doGrade(); } }),
            "Đã đối chiếu, đạt") : null));
    });
    const [verdict, ...more] = summarize(result);
    const notes = [...more, ...result.notes];
    resultBox.replaceChildren(...[
      el("p", { class: result.passed ? "verdict" : "verdict bad" }, verdict),
      notes.length ? el("ul", { class: "notes" }, notes.map((t) => el("li", null, t))) : null,
      rows.length ? el("ol", { class: "crits" }, rows) : null,
      el("p", { class: "meta" }, "Chấm bằng mã: đối chiếu đáp số, từ khoá, kết quả chạy; không đánh giá lập luận. Tiêu chí dấu ? cần bạn đối chiếu lời giải.")].filter(Boolean));
  };
  const doGrade = () => {
    if (!check) { resultBox.replaceChildren(el("p", { class: "meta" }, "Bài này chưa có dữ liệu chấm.")); return; }
    store.setAnswer(ex.id, area.value);
    const result = grade(check, area.value, lastRun, [...confirmed]);
    render(result);
    if (!result.empty) {
      store.setGrade(ex.id, { score: result.score, total: result.total, pass: result.pass, ok: [...confirmed] });
      if (result.passed && !store.isOn("exercises", ex.id)) { store.setOn("exercises", ex.id, true); doneBox.checked = true; }
    }
  };
  gradeBtn.addEventListener("click", async () => {
    if (isCode && runBtn && !lastRun && area.value.trim()) {
      runBtn.disabled = true; gradeBtn.disabled = true;
      lastRun = await runPython(area.value, "", (t) => { status.textContent = t; });
      status.textContent = ""; runBtn.disabled = false; gradeBtn.disabled = false;
      showRun(lastRun);
    }
    doGrade();
  });

  return el("div", { class: "answer-wrap" },
    el("label", { class: "answer-label", for: areaId }, isCode ? "Mã của bạn" : "Bài làm của bạn"),
    area,
    el("div", { class: "row-actions" }, runBtn, gradeBtn, status, savedNote),
    outBox, resultBox);
}

async function renderLesson(lessonId) {
  const index = await getIndex();
  const found = findLessonInIndex(index, lessonId);
  if (!found) return renderMissing(`Không có bài ${lessonId}.`);
  const mod = found.mod.status === "soan_xong" ? await getModule(found.mod.id) : null;
  const lesson = mod ? mod.lessons.find((l) => l.id === lessonId) : null;
  if (!lesson) return renderMissing(`Bài ${lessonId} nằm trong dàn bài dự kiến của ${found.mod.id}, chưa có nội dung.`, `#/module/${found.mod.id}`, "Bài này chưa soạn");
  store.setLast(lessonId);
  const checksData = await getExtra("checks");
  const checks = checksData ? checksData.checks : null;

  const doneBtn = el("button", { class: "btn", type: "button" });
  const paintDone = () => {
    const done = store.isOn("lessons", lessonId);
    doneBtn.textContent = done ? "Đã học" : "Học xong";
    doneBtn.className = done ? "btn btn-done" : "btn";
    doneBtn.setAttribute("aria-pressed", String(done));
  };
  doneBtn.addEventListener("click", () => { store.setOn("lessons", lessonId, !store.isOn("lessons", lessonId)); paintDone(); });
  paintDone();

  const nextLesson = found.mod.lessons[found.i + 1];
  const nextLink = nextLesson
    ? el("a", { class: "btn btn-line", href: `#/bai/${nextLesson.id}`, "aria-label": `Bài sau: ${nextLesson.title}`, title: nextLesson.title }, "Bài sau")
    : el("a", { class: "btn btn-line", href: `#/module/${found.mod.id}/kiem-tra` }, "Bài kiểm tra");

  const prereqs = lesson.prerequisite_lessons.map((pid, i) => [i ? ", " : "", el("a", { href: `#/bai/${pid}` }, pid)]);

  setPage(lesson.title, "lo-trinh", [
    crumbs({ href: "#/", label: "Lộ trình" }, { href: `#/module/${found.mod.id}`, label: found.mod.id }, { label: `Bài ${lesson.order}` }),
    el("div", { class: "page-head" },
      el("h1", null, lesson.title),
      el("p", { class: "meta" }, `Bài ${lesson.order}/${found.mod.lessons.length} · ${num(lesson.hours)} giờ`, prereqs.length ? [" · Học trước: ", prereqs] : null),
      el("p", { class: "lede" }, rich(lesson.objective))),
    el("h2", null, "Các ý cần học"),
    el("ul", null, lesson.key_points.map((k) => el("li", null, rich(k)))),
    el("h2", null, "Nguồn chính"),
    sourceBlock(lesson.primary_source),
    folded(`Đọc mở rộng (${lesson.further_reading.length})`,
    el("ul", { class: "source-list" }, lesson.further_reading.map((f) => el("li", null, el("div", { class: "source" },
      el("div", { class: "title" }, extLink(f.url, f.title)),
      el("p", null, el("strong", null, "Phần nên đọc: "), rich(f.part)),
      el("p", null, rich(f.why)),
      f.verified ? null : el("div", { class: "tags" }, el("span", { class: "tag tag-pencil" }, "Link chưa xác minh"))))))),
    el("h2", null, "Bài tập của nguồn"),
    lesson.source_exercises.length
      ? el("ul", { class: "src-ex" }, lesson.source_exercises.map((s) => el("li", null,
          el("div", null, extLink(s.url, s.title), wordCount(s.part) <= 12 ? [": ", rich(s.part)] : null),
          wordCount(s.part) > 12 ? (s.picks && s.picks.length ? el("p", { class: "meta" }, rich(s.part)) : folded("Mô tả", el("p", null, rich(s.part)))) : null,
          // Bài chọn lọc: 3–4 bài của nguồn, tóm tắt yêu cầu bằng lời của người soạn; đề gốc xem theo link.
          s.picks && s.picks.length ? el("ol", { class: "picks" }, s.picks.map((pk) => el("li", null, el("strong", null, pk.label, ". "), rich(pk.task)))) : null)))
      : el("p", null, "Nguồn không có bài tập riêng."),
    el("h2", null, "Bài tập tự soạn"),
    lesson.exercises.map((ex, i) => exerciseBlock(ex, i + 1, checks ? checks[ex.id] : null)),
    el("h2", null, "Tự kiểm tra"),
    el("ul", null, lesson.self_check.map((q) => el("li", null, rich(q)))),
    el("div", { class: "next" }, doneBtn, nextLink),
  ]);
}

/* ---------- Tiến độ ---------- */

function accountNotice() {
  if (!cloud.configured) {
    return el("div", { class: "notice" },
      el("p", null, "Tiến độ chỉ lưu trên trình duyệt này."),
      el("p", null, el("button", { class: "btn", type: "button", onclick: () => openLoginDialog() }, "Đăng nhập")));
  }
  const u = cloud.user();
  if (!u) {
    return el("div", { class: "notice" },
      el("p", null, "Tiến độ chỉ lưu trên trình duyệt này."),
      el("p", { class: "row-actions" },
        el("button", { class: "btn", type: "button", onclick: doSignIn }, "Đăng nhập Google"),
        el("button", { class: "btn btn-plain", type: "button", onclick: openEmail }, "Dùng email")));
  }
  const text = { dang: "Đang đồng bộ…", xong: "Đã đồng bộ với tài khoản.", loi: "Đồng bộ lỗi. Tiến độ vẫn được giữ trên máy này; thử lại khi có mạng." }[syncStatus] || "";
  return el("div", { class: "notice" },
    el("p", null, `${u.name}${u.email ? ` (${u.email})` : ""}`),
    el("p", { "aria-live": "polite" }, text),
    el("p", null, el("button", { class: "btn btn-plain", type: "button", onclick: () => doPush() }, "Đồng bộ ngay")));
}

async function renderProgress() {
  const index = await getIndex();
  const all = overallProgress(index);
  const state = store.getState();
  const exDone = Object.values(state.exercises).filter((e) => e[0]).length;
  const next = nextStep(index);

  const row = (mod) => {
    const p = moduleProgress(mod);
    const quiz = state.quizzes[mod.id];
    return el("tr", { class: p.done && p.done === p.total ? "is-done" : null },
      el("td", null, el("a", { href: `#/module/${mod.id}` }, el("span", { class: "code-id" }, mod.id), " ", mod.title)),
      el("td", { class: "n" }, `${p.done}/${p.total}`),
      el("td", { class: "n" }, `${num(p.doneHours)}/${num(p.hours)}`),
      el("td", { class: "n" }, pct(p.ratio)),
      el("td", { class: "n" }, quiz ? `${quiz.score}/${quiz.total}` : mod.status === "soan_xong" ? "–" : "chưa soạn"));
  };
  const table = (mods) => el("div", { class: "table-scroll" }, el("table", { class: "ruled" },
    el("thead", null, el("tr", null, el("th", { scope: "col" }, "Module"), el("th", { class: "n", scope: "col" }, "Bài"), el("th", { class: "n", scope: "col" }, "Giờ"), el("th", { class: "n", scope: "col" }, "Xong"), el("th", { class: "n", scope: "col" }, "Kiểm tra"))),
    el("tbody", null, mods.map(row))));
  const chosen = index.modules.filter(inScope);
  const others = index.modules.filter((m) => !inScope(m));

  const fileInput = el("input", { type: "file", accept: "application/json,.json", hidden: true, id: "nap-file", "aria-label": "Chọn file sao lưu" });
  const message = el("p", { class: "meta", "aria-live": "polite" });
  fileInput.addEventListener("change", async () => {
    const file = fileInput.files[0];
    if (!file) return;
    try { store.importJson(await file.text()); message.textContent = "Đã gộp bản sao lưu vào tiến độ hiện tại."; renderProgress(); }
    catch (e) { message.textContent = `Không nạp được: ${e.message}`; }
    fileInput.value = "";
  });
  const download = () => {
    const url = URL.createObjectURL(new Blob([store.exportJson()], { type: "application/json" }));
    const a = el("a", { href: url, download: `tien-do-lo-trinh-ai-${new Date().toISOString().slice(0, 10)}.json` });
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  };
  const wipe = () => {
    const where = cloud.user() ? "trên máy này và trên tài khoản" : "trên máy này";
    if (confirm(`Xoá toàn bộ tiến độ ${where}? Không hoàn tác được.`)) { store.clearAll(); renderProgress(); }
  };

  setPage("Tiến độ", "tien-do", [
    el("div", { class: "page-head" }, el("h1", null, "Tiến độ"),
),
    el("dl", { class: "summary" },
      el("div", null, el("dt", null, "Đã hoàn thành"), el("dd", null, pct(all.ratio), " ", el("small", null, `${num(all.doneHours)}/${num(all.hours)} giờ`))),
      el("div", null, el("dt", null, "Bài đã học"), el("dd", null, `${all.doneLessons}`, " ", el("small", null, `trên ${all.lessons} bài`))),
      el("div", null, el("dt", null, "Bài tập đã làm"), el("dd", null, `${exDone}`))),
    bar(all.ratio, "Tiến độ toàn lộ trình"),
    next ? el("p", { class: "row-actions" }, el("a", { class: "btn", href: `#/bai/${next.lesson.id}` }, "Học tiếp"), el("span", { class: "meta" }, `${next.mod.id} · ${next.lesson.title}`)) : null,
    el("h2", null, "Theo module"),
    table(chosen),
    others.length ? folded(`Nhánh chưa chọn (${others.length})`, table(others)) : null,
    el("h2", null, "Tài khoản"),
    accountNotice(),
    el("div", { class: "row-actions" },
      el("button", { class: "btn btn-plain", type: "button", onclick: download }, "Tải sao lưu"),
      el("button", { class: "btn btn-plain", type: "button", onclick: () => fileInput.click() }, "Nạp sao lưu"), fileInput,
      el("button", { class: "btn btn-plain", type: "button", onclick: wipe }, "Xoá tiến độ")),
    message,
  ]);
}

/* ---------- Tìm kiếm ---------- */

const fold = (text) => String(text).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");

async function renderSearch(params) {
  const index = await getIndex();
  const q = (params.get("q") || "").trim();
  const scope = params.get("trong") || "all";
  document.getElementById("search-input").value = q;

  const drafted = new Map();
  await Promise.all(index.modules.filter((m) => m.status === "soan_xong").map(async (m) => { const d = await getModule(m.id); if (d) drafted.set(m.id, d); }));

  const needle = fold(q);
  const hits = [];
  if (needle) {
    for (const mod of index.modules) {
      if (scope === "core" && mod.type !== "core") continue;
      if (scope === "branch" && mod.type !== "branch") continue;
      if (!["all", "core", "branch"].includes(scope) && mod.id !== scope) continue;
      const full = drafted.get(mod.id);
      for (const item of mod.lessons) {
        const lesson = full ? full.lessons.find((l) => l.id === item.id) : null;
        const hay = fold([item.title, lesson ? lesson.objective : "", lesson ? lesson.key_points.join(" ") : ""].join(" "));
        if (hay.includes(needle)) hits.push({ mod, item, lesson });
      }
    }
  }

  const select = el("select", { id: "tim-trong", onchange: (e) => { location.hash = `#/tim?q=${encodeURIComponent(q)}&trong=${encodeURIComponent(e.target.value)}`; } },
    el("option", { value: "all" }, "Toàn bộ lộ trình"), el("option", { value: "core" }, "Chỉ khối lõi"), el("option", { value: "branch" }, "Chỉ các nhánh"),
    index.modules.map((m) => el("option", { value: m.id }, `${m.id} ${m.title}`)));
  select.value = scope;

  setPage(q ? `Tìm "${q}"` : "Tìm bài học", "", [
    el("div", { class: "page-head" }, el("h1", null, q ? `Kết quả cho "${q}"` : "Tìm bài học")),
    el("div", { class: "filters" }, el("label", { class: "label", for: "tim-trong" }, "Tìm trong"), select),
    !q ? el("p", { class: "empty" }, "Gõ từ khoá vào ô tìm ở thanh trên, ví dụ: đệ quy, dict, CSV.")
      : hits.length === 0 ? el("p", { class: "empty" }, "Không có bài nào khớp. Thử từ ngắn hơn hoặc thuật ngữ tiếng Anh, ví dụ recursion.")
      : [el("p", { class: "meta" }, `${hits.length} bài`),
         el("div", { class: "table-scroll" }, el("table", { class: "ruled" },
           el("thead", null, el("tr", null, el("th", { scope: "col" }, "Module"), el("th", { scope: "col" }, "Bài"), el("th", { class: "n", scope: "col" }, "Thời lượng"))),
           el("tbody", null, hits.map(({ mod, item, lesson }) => el("tr", { class: store.isOn("lessons", item.id) ? "is-done" : null },
             el("td", null, el("a", { href: `#/module/${mod.id}` }, el("span", { class: "code-id" }, mod.id))),
             el("td", null, lesson ? el("a", { href: `#/bai/${item.id}` }, item.title) : [item.title, " ", el("span", { class: "tag tag-pencil" }, "chưa soạn")],
               lesson ? el("div", { class: "meta" }, lesson.objective) : null),
             el("td", { class: "n" }, `${num(item.hours)} giờ`))))))],
  ]);
}

function renderMissing(message, href, title) {
  setPage(title || "Không tìm thấy", "", [
    el("div", { class: "page-head" }, el("h1", null, title || "Không tìm thấy trang")),
    el("p", null, message),
    el("p", null, el("a", { class: "btn", href: href || "#/" }, href ? "Mở trang module" : "Về trang Lộ trình")),
  ]);
}

/* ---------- Tài khoản và đồng bộ ---------- */

function setSync(status) {
  syncStatus = status;
  renderAccount();
}

function renderAccount() {
  const u = cloud.user();
  if (!cloud.configured) {
    accountBox.replaceChildren(el("button", { class: "btn btn-plain", type: "button", onclick: () => openLoginDialog() }, "Đăng nhập"));
  } else if (!u) {
    accountBox.replaceChildren(
      el("button", { class: "btn", type: "button", onclick: doSignIn }, "Đăng nhập Google"),
      el("button", { class: "btn btn-plain", type: "button", onclick: openEmail }, "Dùng email"));
  } else {
    const label = { dang: "đang đồng bộ", xong: "đã đồng bộ", loi: "đồng bộ lỗi" }[syncStatus] || "";
    accountBox.replaceChildren(
      el("span", { class: "who", title: u.email }, u.name, label ? `, ${label}` : ""),
      el("button", { class: "btn btn-plain", type: "button", onclick: () => cloud.signOut() }, "Đăng xuất"));
  }
}

// Nút phụ: đăng nhập, tạo tài khoản, quên mật khẩu bằng email (site/js/mat-khau.js).
function openEmail() {
  const s = cloud.sdk();
  if (!cloud.webOrigin || !s.auth) return openLoginDialog(cloud.webOrigin ? signInMessage(cloud.error() || { message: "chưa nạp được Firebase." }) : null);
  moHopEmail(s);
}

async function doSignIn() {
  if (!cloud.webOrigin) return openLoginDialog();
  try { await cloud.signIn(); }
  catch (e) { openLoginDialog(signInMessage(e)); }
}

function signInMessage(e) {
  const code = (e && e.code) || "";
  if (code === "auth/unauthorized-domain")
    return `Firebase chưa cho phép địa chỉ ${location.hostname}. Vào Firebase console, Authentication, Settings, Authorized domains, thêm ${location.hostname} rồi thử lại.`;
  if (code === "auth/operation-not-allowed")
    return "Project Firebase chưa bật cách đăng nhập Google. Vào Authentication, Sign-in method, bật Google rồi thử lại.";
  if (code === "auth/invalid-api-key" || code === "auth/api-key-not-valid.-please-pass-a-valid-api-key.")
    return "apiKey trong cấu hình không đúng. Dán lại cấu hình của web app từ Firebase console.";
  if (code === "auth/network-request-failed") return "Không kết nối được tới Google. Kiểm tra mạng rồi thử lại.";
  return `Không đăng nhập được: ${(e && e.message) || e}`;
}

const FIRESTORE_RULES = `rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /progress/{uid} {
      allow read, write: if request.auth != null && request.auth.uid == uid;
    }
    match /answers/{uid} {
      allow read, write: if request.auth != null && request.auth.uid == uid;
    }
  }
}`;

// Hộp thoại đăng nhập: giải thích vì sao chưa đăng nhập được và cho dán cấu hình Firebase ngay trên trang.
function openLoginDialog(errorText) {
  document.getElementById("login-dialog")?.remove();
  const status = el("p", { class: "dialog-error", role: "alert", hidden: !errorText }, errorText || "");
  const area = el("textarea", { id: "firebase-config", rows: 8, spellcheck: "false",
    placeholder: 'const firebaseConfig = {\n  apiKey: "...",\n  authDomain: "....firebaseapp.com",\n  projectId: "...",\n  appId: "..."\n};' });
  const dlg = el("dialog", { id: "login-dialog", class: "dialog", "aria-labelledby": "login-title" });
  const close = () => { dlg.close(); dlg.remove(); };
  const save = () => {
    try {
      const cfg = cloud.parseConfig(area.value);
      cloud.saveConfig(cfg);
      location.reload();
    } catch (e) {
      status.textContent = e.message;
      status.hidden = false;
      area.focus();
    }
  };
  const fileNote = !cloud.webOrigin
    ? el("p", { class: "dialog-error" }, "Trang đang mở trực tiếp từ file trên máy. Google chỉ cho đăng nhập khi trang mở qua một địa chỉ web (https://..., hoặc http://localhost khi chạy python -m http.server trong thư mục dự án). Bản trên mạng sẽ đăng nhập được.")
    : null;
  let body;
  if (cloud.configured) {
    body = [
      el("p", null, cloud.configSource === "browser"
        ? "Trang đang dùng cấu hình Firebase đã dán trên trình duyệt này."
        : "Trang đang dùng cấu hình Firebase trong site/config.js."),
      cloud.configSource === "browser"
        ? el("p", null, el("button", { class: "btn btn-plain", type: "button", onclick: () => { cloud.clearConfig(); location.reload(); } }, "Xoá cấu hình"))
        : null,
      el("p", null, "Muốn đổi sang project khác thì dán cấu hình mới vào ô dưới."),
    ];
  } else {
    body = [
      el("p", null, "Đăng nhập Google cần một project Firebase miễn phí làm nơi lưu tiến độ. Trang chưa có project này nên chưa đăng nhập được. Làm một lần, khoảng 5 phút:"),
      el("ol", null,
        el("li", null, "Mở ", extLink("https://console.firebase.google.com/", "Firebase console"), ", đăng nhập Google, tạo project mới (không cần bật Google Analytics)."),
        el("li", null, "Build, Authentication, Get started, tab Sign-in method: bật Google, và bật Email/Password nếu muốn có nút Dùng email."),
        el("li", null, "Build, Firestore Database, Create database. Vào tab Rules, thay toàn bộ bằng đoạn dưới rồi bấm Publish, để mỗi người chỉ đọc và ghi được tiến độ của chính mình:",
          el("pre", null, el("code", null, FIRESTORE_RULES))),
        el("li", null, "Project settings, mục Your apps, bấm biểu tượng </> để thêm web app, rồi copy đoạn firebaseConfig."),
        el("li", null, "Authentication, Settings, Authorized domains: thêm địa chỉ của trang (ví dụ lo-trinh-ai-15-thang.netlify.app)."),
        el("li", null, "Dán đoạn firebaseConfig vào ô dưới rồi bấm Lưu. Trang tải lại và hiện nút Đăng nhập Google.")),
    ];
  }
  dlg.append(...[
    el("h2", { id: "login-title" }, "Đăng nhập Google"),
    fileNote, ...body,
    el("label", { for: "firebase-config" }, "Cấu hình firebaseConfig"),
    area, status,
    el("p", { class: "row-actions" },
      el("button", { class: "btn", type: "button", onclick: save }, "Lưu cấu hình"),
      el("button", { class: "btn btn-plain", type: "button", onclick: close }, "Đóng")),
    el("p", { class: "meta" }, "Cấu hình Firebase là định danh công khai của project, không phải mật khẩu; nó chỉ được lưu trên trình duyệt này. Không có cấu hình thì tiến độ vẫn lưu trên máy như bình thường."),
  ].filter(Boolean));
  dlg.addEventListener("cancel", (ev) => { ev.preventDefault(); close(); });
  document.body.append(dlg);
  dlg.showModal();
  (errorText || cloud.configured ? area : dlg.querySelector("a, button")).focus();
}

async function doPush() {
  if (!cloud.user()) return;
  setSync("dang");
  try { await cloud.push(store.getState()); setSync("xong"); }
  catch { setSync("loi"); }
}

async function onUser(u) {
  renderAccount();
  if (u) {
    setSync("dang");
    try {
      const remote = await cloud.pull();
      if (remote) store.mergeIn(remote, "cloud");
      await cloud.push(store.getState());
      setSync("xong");
    } catch { setSync("loi"); }
  } else {
    syncStatus = "";
  }
  route();
}

store.onChange((state, origin) => {
  if (origin === "cloud" || !cloud.user()) return;
  clearTimeout(pushTimer);
  pushTimer = setTimeout(doPush, 1500);
});

/* ---------- Điều hướng ---------- */

// Các lượt vẽ chạy nối tiếp: đổi địa chỉ khi trang trước còn đang chờ dữ liệu thì lượt mới đợi lượt cũ xong,
// nên trang vẽ sau cùng luôn là địa chỉ hiện tại.
let routing = Promise.resolve();
function route() {
  const run = routing.then(() => routeNow());
  routing = run.catch(() => {});
  return run;
}

async function routeNow() {
  const raw = location.hash.replace(/^#\/?/, "");
  const [path, query = ""] = raw.split("?");
  const parts = path.split("/").filter(Boolean).map(decodeURIComponent);
  const params = new URLSearchParams(query);
  try {
    if (parts.length === 0) await renderRoadmap();
    else if (parts[0] === "module" && parts[1]) await renderModule(parts[1]);
    else if (parts[0] === "bai" && parts[1]) await renderLesson(parts[1]);
    else if (parts[0] === "cuoc-thi") await (parts[1] ? renderContest(parts[1]) : renderContests());
    else if (parts[0] === "huong-dan") await renderGuide();
    else if (parts[0] === "tien-do") await renderProgress();
    else if (parts[0] === "tim") await renderSearch(params);
    else renderMissing("Địa chỉ này không ứng với trang nào.");
  } catch (e) {
    setPage("Lỗi", "", [el("div", { class: "page-head" }, el("h1", null, "Không tải được dữ liệu")), el("p", null, e.message || String(e))]);
  }
}

function settle() {
  // #/huong-dan/<mục>: cuộn tới mục đó; các trang khác về đầu trang.
  const m = /^#\/(?:huong-dan\/([\w-]+)|module\/[\w-]+\/(kiem-tra))$/.exec(location.hash);
  const target = m && document.getElementById(m[1] || m[2]);
  if (target) target.scrollIntoView();
  else window.scrollTo(0, 0);
}

window.addEventListener("hashchange", async () => {
  await route();
  settle();
  main.focus({ preventScroll: true });
});

document.getElementById("search-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const q = document.getElementById("search-input").value.trim();
  location.hash = `#/tim?q=${encodeURIComponent(q)}`;
});

renderAccount();
route().then(settle);
cloud.init(onUser).then((ok) => ok && xuLyLinkDatLai(cloud.sdk()));
