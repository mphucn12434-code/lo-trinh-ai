// Chấm bài tập bằng mã, không dùng AI.
// Dữ liệu chấm (content/checks.json, sinh từ rubric và lời giải) gồm: tiêu chí kèm điểm, đáp số, từ khoá, tên hàm.
// Cách chấm: đối chiếu đáp số và từ khoá trong bài làm (và trong kết quả chạy mã), kiểm tên hàm đã định nghĩa.
// Đây là chấm hình thức. Tiêu chí không đo được bằng mã được đánh dấu "tự xác nhận" để người học đối chiếu lời giải rồi tick.

export function boDau(s) {
  return String(s).normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d").replace(/Đ/g, "D").toLowerCase();
}

// Chuẩn hoá văn bản để so khớp: bỏ dấu, dấu phẩy thập phân thành chấm, gộp khoảng trắng.
function norm(text) {
  return boDau(text).replace(/(\d),(\d)/g, "$1.$2").replace(/\s+/g, " ");
}

function hasNumber(hay, value) {
  const v = String(value).replace(",", ".");
  const esc = v.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  if (new RegExp(`(^|[^\\d.])${esc}(?![\\d])`).test(hay)) return true;
  // Chấp nhận số đã làm tròn: 3.1416 khớp 3.14; 0.30000000000000004 khớp 0.3.
  if (v.includes(".")) {
    const short = v.replace(/0+$/, "");
    const re = new RegExp(`(^|[^\\d.])${short.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}\\d*(?![\\d])`);
    return re.test(hay);
  }
  return false;
}

function hasTerm(hay, term) {
  return hay.includes(term.k);
}

export function definedNames(code) {
  const names = new Set();
  for (const m of String(code).matchAll(/^\s*(?:async\s+)?def\s+([A-Za-z_]\w*)/gm)) names.add(m[1]);
  for (const m of String(code).matchAll(/^\s*class\s+([A-Za-z_]\w*)/gm)) names.add(m[1]);
  for (const m of String(code).matchAll(/^\s*([A-Za-z_]\w*)\s*=\s*(?:lambda|def)\b/gm)) names.add(m[1]);
  return names;
}

/**
 * Chấm một bài.
 * @param check dữ liệu chấm của bài (checks.json)
 * @param answer bài làm (văn bản hoặc mã)
 * @param run kết quả chạy mã: { stdout, stderr, error } hoặc null
 * @param confirmed mảng chỉ số tiêu chí người học đã tự xác nhận đạt
 * @returns { score, total, pass, passed, items: [{i, text, points, got, status, detail}], notes: [] }
 *   status: "dat" | "chua" | "tu_xac_nhan" | "xac_nhan"
 */
export function grade(check, answer, run, confirmed) {
  const text = String(answer || "");
  const out = run ? `${run.stdout || ""}\n${run.stderr || ""}` : "";
  const hay = norm(text + "\n" + out);
  const hayOut = norm(out);
  const isCode = check.type === "code";
  const ok = new Set((confirmed || []).map(Number));
  const items = [];
  const notes = [];
  if (isCode && run === null && text.trim()) notes.push("Chưa chạy mã: kết quả in ra chưa được đối chiếu.");
  let score = 0;

  if (!text.trim()) {
    return { score: 0, total: check.total, pass: check.pass, passed: false, items: [], notes: ["Chưa có bài làm."], empty: true };
  }

  // Tên hàm/lớp đề yêu cầu (bài lập trình).
  let fnMissing = [];
  if (isCode && check.fns && check.fns.length) {
    const defs = definedNames(text);
    fnMissing = check.fns.filter((f) => !defs.has(f) && !new RegExp(`\\b${f}\\b`).test(text));
    if (fnMissing.length) notes.push(`Chưa thấy định nghĩa: ${fnMissing.join(", ")}.`);
  }
  if (run && run.error) notes.push(`Mã chạy lỗi: ${String(run.error).split("\n").filter(Boolean).slice(-1)[0]}`);

  check.criteria.forEach((c, i) => {
    const item = { i, text: c.text, points: c.points, got: 0, status: "chua", detail: "" };
    if (c.manual) {
      if (ok.has(i)) { item.status = "xac_nhan"; item.got = c.points; }
      else { item.status = "tu_xac_nhan"; item.detail = "Mã không đo được tiêu chí này; đối chiếu lời giải rồi xác nhận."; }
    } else if (c.numbers && c.numbers.length) {
      // Bài lập trình: đáp số có thể nằm trong kết quả chạy hoặc ngay trong mã (dữ liệu vào, hằng số).
      const found = c.numbers.filter((n) => hasNumber(hay, n));
      const missing = c.numbers.filter((n) => !hasNumber(hay, n));
      const ratio = found.length / c.numbers.length;
      item.got = Math.round(c.points * ratio * 100) / 100;
      if (missing.length === 0) { item.status = "dat"; item.detail = `Có đủ ${c.numbers.join(", ")}.`; }
      else {
        item.status = ok.has(i) ? "xac_nhan" : "chua";
        if (ok.has(i)) item.got = c.points;
        item.detail = (isCode && !hayOut.trim() ? "Chưa chạy mã nên chưa có kết quả để đối chiếu. " : "") + `Chưa thấy ${missing.join(", ")}.`;
      }
    } else if (c.terms && c.terms.length) {
      const found = c.terms.filter((t) => hasTerm(hay, t));
      const missing = c.terms.filter((t) => !hasTerm(hay, t));
      const need = Math.max(1, Math.ceil(c.terms.length / 2));
      if (found.length >= need) { item.status = "dat"; item.got = c.points; item.detail = `Có nhắc tới ${found.map((t) => t.v).join(", ")}.`; }
      else if (ok.has(i)) { item.status = "xac_nhan"; item.got = c.points; }
      else {
        item.status = "chua";
        item.detail = `Chưa thấy ý này; từ khoá gợi ý: ${missing.map((t) => t.v).join(", ")}.`;
      }
    } else {
      if (ok.has(i)) { item.status = "xac_nhan"; item.got = c.points; }
      else { item.status = "tu_xac_nhan"; item.detail = "Đối chiếu lời giải rồi xác nhận."; }
    }
    score += item.got;
    items.push(item);
  });

  // Đáp số trong lời giải mà bài làm chưa có (chỉ báo, không trừ điểm).
  if (check.values && check.values.length) {
    const missing = check.values.filter((v) => !hasNumber(hay, v));
    if (missing.length && missing.length < check.values.length) notes.push(`Đáp số trong lời giải chưa thấy ở bài bạn: ${missing.join(", ")}.`);
    else if (missing.length === check.values.length) notes.push(`Không thấy đáp số nào của lời giải (${check.values.slice(0, 6).join(", ")}${check.values.length > 6 ? ", …" : ""}).`);
  }

  // Điều kiện đạt (gate) chưa xác nhận thì chưa đạt dù đủ điểm.
  const gateOpen = check.criteria.every((c, i) => !c.gate || ok.has(i) || items[i].status === "dat");
  score = Math.round(score * 100) / 100;
  const passed = score >= check.pass && gateOpen && fnMissing.length === 0;
  if (!gateOpen) notes.push("Còn điều kiện đạt chưa xác nhận.");
  return { score, total: check.total, pass: check.pass, passed, items, notes };
}

// Tóm tắt "chỗ chưa chuẩn" để hiện đầu bảng kết quả.
export function summarize(result) {
  if (result.empty) return ["Chưa có bài làm."];
  const chua = result.items.filter((x) => x.status === "chua");
  const tu = result.items.filter((x) => x.status === "tu_xac_nhan");
  const parts = [];
  if (result.passed) parts.push(`Đạt: ${result.score}/${result.total} điểm.`);
  else parts.push(`Chưa đạt: ${result.score}/${result.total} điểm, cần từ ${result.pass}.`);
  if (chua.length) parts.push(`Chưa chuẩn ở ${chua.length} tiêu chí, xem bên dưới.`);
  if (tu.length) parts.push(`${tu.length} tiêu chí cần bạn đối chiếu lời giải.`);
  return parts;
}
