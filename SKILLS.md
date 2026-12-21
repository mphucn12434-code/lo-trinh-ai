# SKILLS.md: khảo sát Agent Skill thiết kế trên GitHub

Ngày xem: 21/12/2026 (số sao lấy lúc 16:34 giờ Việt Nam). Dữ liệu thô: `research/skills-candidates.json` (1.880 repo gom từ các truy vấn), `research/skills-meta.json` (số liệu của 33 repo được xét kỹ). Script: `tools/skill_survey.py`, `tools/skill_scan.py`.

## 1. Cách làm và giới hạn

- **Tìm ứng viên:** 40 truy vấn `search/repositories` (xếp theo sao, 50 kết quả mỗi truy vấn) và 8 truy vấn `search/code` với `filename:SKILL.md`, cộng hai bài tổng hợp trên web để đối chiếu tên repo. GitHub không cho liệt kê toàn bộ repo có SKILL.md, nên "10 ứng viên nhiều sao nhất" nghĩa là nhiều sao nhất **trong tập đã tìm thấy**.
- **Số sao và giấy phép:** từ `GET /search/repositories?q=repo:<owner>/<name>`. Endpoint `/repos/<owner>/<name>` bị proxy của phiên làm việc chặn.
- **Commit gần nhất:** ngày commit ở HEAD nhánh mặc định của bản sao `git clone --depth 1` lấy ngày 21/12/2026.
- **Đọc nội dung:** đọc SKILL.md của từng ứng viên (mức độ ghi ở từng mục). Script đi kèm: quét toàn bộ bằng mẫu (gọi tiến trình con, gọi mạng, trình cài, biến môi trường, ghi ngoài thư mục, hook) rồi đọc trực tiếp các file trúng mẫu. **Tôi không đọc từng dòng mọi script**: taste-skill có 515 file mã, open-design có 565 SKILL.md.
- **Bản sao để đọc** nằm ở `/tmp/skill-review` của workspace, ngoài thư mục dự án. Lý do: một số repo chứa `.claude/`, `CLAUDE.md`, hook; đặt trong thư mục dự án thì chúng có thể bị nạp như cấu hình. Không script nào của bên thứ ba được chạy.
- **Lệnh cài** chép từ README ở commit đã ghi. Mọi lệnh `npx ...` đều tải và chạy mã từ npm trên máy người cài.

## 2. Mười ứng viên nhiều sao nhất có SKILL.md thật về thiết kế

Điều kiện tính: repo có ít nhất một SKILL.md bàn về typography, màu, bố cục, khoảng cách, chuyển động, câu chữ giao diện hoặc chống dấu hiệu AI. Ba repo đánh dấu **đa chủ đề** có số sao của cả repo, không riêng phần thiết kế.

### 1. anthropics/skills (đa chủ đề)
- URL: https://github.com/anthropics/skills
- Sao: 210.378 (21/12/2026). Commit gần nhất trên `main`: 04/12/2026 (`c82f95b`).
- Giấy phép: GitHub không nhận diện giấy phép cấp repo. Từng skill có `LICENSE.txt`; `frontend-design`, `canvas-design`, `theme-factory`, `brand-guidelines` là Apache-2.0.
- SKILL.md: `skills/frontend-design/SKILL.md` (kèm `skills/canvas-design`, `skills/theme-factory`, `skills/brand-guidelines`).
- Thay đổi ở giao diện: buộc chọn hướng thẩm mỹ riêng cho từng đề bài, tránh font, màu và bố cục mặc định của mô hình.
- Lệnh cài (README): `/plugin marketplace add anthropics/skills`, rồi `/plugin install example-skills@anthropic-agent-skills`. Đoạn README đã đọc không nêu `frontend-design` thuộc plugin nào.
- Shell, mạng, quyền: `frontend-design` chỉ có SKILL.md và LICENSE.txt, không script.
- Trùng: trùng hoàn toàn với `frontend-design` bạn đã có. Nội dung trong repo khác bản đang cài ở phiên này, tức là hai phiên bản của cùng một skill.
- Mức đọc: so sánh toàn văn với bản đang cài; không đọc ba skill còn lại.

### 2. nextlevelbuilder/ui-ux-pro-max-skill
- URL: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Sao: 166.235 (21/12/2026). Commit gần nhất: 21/12/2026 (`b8226e2`). Giấy phép: MIT.
- SKILL.md: `.claude/skills/ui-ux-pro-max/SKILL.md`. Cùng repo còn `design`, `design-system`, `ui-styling`, `brand`, `banner-design`, `slides`.
- Thay đổi ở giao diện: tra dữ liệu CSV cục bộ (style, bảng màu theo loại sản phẩm, cặp font, quy tắc UX) để sinh một design system cho dự án trước khi viết mã.
- Lệnh cài (README): `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` rồi `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`. Hoặc `npm install -g ui-ux-pro-max-cli` rồi `uipro init --ai claude`.
- Shell, mạng, quyền: skill chính chạy `python scripts/search.py ...` (Python thuần, không phụ thuộc ngoài); tuỳ chọn `--persist` ghi file design system vào dự án. Quét không thấy gọi mạng hay trình cài trong skill chính. **Skill khác cùng repo thì có:** `design` gọi Gemini API và đọc khoá từ file `.env`; `ui-styling` chạy `npx shadcn@latest add`.
- Trùng: trùng phần chọn font với `anti-ai-type` và phần bảng màu với `anti-ai-color`. Có xung đột: `data/typography.csv` (74 cặp font) nhắc Inter ở 13 dòng, Roboto 5, Space Grotesk 5, Playfair 4, Poppins 2; đây là các font `anti-ai-type` xếp vào nhóm cấm hoặc bão hoà.
- Mức đọc: frontmatter, phần lệnh trong SKILL.md, quét toàn bộ script.

### 3. garrytan/gstack (đa chủ đề)
- URL: https://github.com/garrytan/gstack
- Sao: 145.194 (21/12/2026). Commit gần nhất: 21/12/2026 (`e22938f`). Giấy phép: MIT.
- SKILL.md: `design-review/SKILL.md`, `design-consultation/SKILL.md`, `design-taste/SKILL.md`, `design-html/SKILL.md`, `design-shotgun/SKILL.md`, `design-motion/SKILL.md`, `plan-design-review/SKILL.md` (repo có 77 SKILL.md, phần lớn về quy trình kỹ thuật).
- Thay đổi ở giao diện: rà giao diện đang chạy bằng ảnh chụp và sửa lỗi khoảng cách, thứ bậc; tư vấn hướng thiết kế trước khi dựng.
- Lệnh cài (README): `git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack && cd ~/.claude/skills/gstack && ./setup`
- Shell, mạng, quyền: **có, ngoài phạm vi thiết kế.** SKILL.md tự chạy lệnh shell khi nạp (`!` + `~/.claude/skills/gstack/bin/gstack-skill-load ...`), khai báo `allowed-tools: Bash`, phần mở đầu nhắc các bước telemetry và onboarding, phải chạy `./setup` (README nhắc tới Bun); cài vào thư mục home.
- Trùng: cùng mục tiêu rà và tư vấn thiết kế với `frontend-design`.
- Mức đọc: 60 dòng đầu `design-review/SKILL.md` và README; không đọc các skill thiết kế còn lại.

### 4. Leonxlnx/taste-skill
- URL: https://github.com/Leonxlnx/taste-skill
- Sao: 131.841 (21/12/2026). Commit gần nhất trên `main`: 17/12/2026 (`bada7b7`). Giấy phép: MIT.
- SKILL.md: `skills/taste-skill/SKILL.md` (tên cài `design-taste-frontend`), `skills/taste-copywriting/SKILL.md`, cùng 15 sub-skill trong `skills/taste-skill/subskills/`.
- Thay đổi ở giao diện: rút một hướng nghệ thuật từ đề bài, cấm eyebrow, số thứ tự 01/02, bộ ba thẻ, glow, tím và neon dựng sẵn; kiểm bản dựng trong trình duyệt cục bộ. `taste-copywriting` viết câu chữ giao diện bằng lời thường.
- Lệnh cài (README): `npx skills add Leonxlnx/taste-skill --skill design-taste-frontend`. Dạng plugin: `/plugin marketplace add Leonxlnx/taste-skill` rồi `/plugin install taste-skill@taste-skill`.
- Shell, mạng, quyền: **có.** Frontmatter của SKILL.md đăng ký **hook `Stop`** tự chạy `node .../scripts/gate.mjs --hook claude` (timeout 600 giây) mỗi khi agent dừng. Skill chạy nhiều script Node (`style.mjs`, `look.mjs`, ...) và mở Chrome hoặc Edge cục bộ. Một file gọi `child_process` (`scripts/lib/proc.mjs`). Quét không thấy trình cài hay tải mã; URL ngoài xuất hiện trong script gồm Google Fonts, jsDelivr, Wikimedia. Thư mục skill nặng 122 MB.
- Trùng: phần chữ đã được `anti-ai-type` rút từ `references/layout-v4.md` § 5; quy tắc chống lối mòn trùng một phần với `frontend-design`.
- Mức đọc: toàn văn `skills/taste-skill/SKILL.md` và `taste-copywriting/SKILL.md`; script chỉ quét mẫu.

### 5. pbakaus/impeccable
- URL: https://github.com/pbakaus/impeccable
- Sao: 129.028 (21/12/2026). Commit gần nhất: 21/12/2026 (`509ebf4`). Giấy phép: Apache-2.0.
- SKILL.md: `.claude/skills/impeccable/SKILL.md` (bản plugin: `plugin/skills/impeccable/SKILL.md`), 45 file trong `reference/`.
- Thay đổi ở giao diện: một skill với các lệnh con (`audit`, `critique`, `typeset`, `colorize`, `layout`, `animate`, `polish`, ...) và bộ dò lối mòn chạy sau mỗi lần sửa file giao diện.
- Lệnh cài (README): `npx impeccable install`. Claude Code: `/plugin marketplace add pbakaus/impeccable`, rồi mở `/plugin` và cài Impeccable. Chép tay: `mkdir -p your-project/.claude/skills && cp -r .claude/skills/impeccable your-project/.claude/skills/`.
- Shell, mạng, quyền: **có, gồm tải mã từ mạng.** Launcher `scripts/impeccable` tải binary engine từ GitHub Releases (đối chiếu SHA-256 ghim trong `engine-checksums.txt`) rồi chạy nó; SKILL.md yêu cầu chạy `impeccable context` mỗi phiên. README nêu skill tải danh mục hướng thiết kế từ impeccable.style, kiểm tra cập nhật hằng ngày và có telemetry tuỳ chọn (tắt bằng `IMPECCABLE_OFFLINE=1`, `IMPECCABLE_NO_UPDATE_CHECK=1`, `DO_NOT_TRACK=1`). Trình cài đề nghị thêm hook `SessionStart`, `PostToolUse` (Edit|Write) và `Stop`.
- Trùng: `anti-ai-type` đã rút từ `reference/typeset.md`, `anti-ai-color` đã rút từ `reference/colorize.md`.
- Mức đọc: 25 dòng đầu SKILL.md, README phần cài và telemetry, launcher, `hooks.json`.

### 6. addyosmani/agent-skills (đa chủ đề)
- URL: https://github.com/addyosmani/agent-skills
- Sao: 125.996 (21/12/2026). Commit gần nhất: 19/12/2026 (`6d9652e`). Giấy phép: MIT.
- SKILL.md: `skills/frontend-ui-engineering/SKILL.md` (1 trong 26 skill kỹ thuật).
- Thay đổi ở giao diện: quy tắc dựng UI thiên kỹ thuật (component, responsive, WCAG) và một mục "Avoid the AI Aesthetic" (tím/indigo khắp nơi, gradient thừa, hero chung chung).
- Lệnh cài (README): `npx skills add addyosmani/agent-skills` (cả 26 skill). Dạng plugin: `/plugin marketplace add addyosmani/agent-skills` rồi `/plugin install agent-skills@addy-agent-skills`.
- Shell, mạng, quyền: skill này chỉ có markdown. Script Node trong `scripts/` là công cụ kiểm tra của người bảo trì repo.
- Trùng: trùng một phần với `frontend-design`.
- Mức đọc: frontmatter và mục "Avoid the AI Aesthetic".

### 7. nexu-io/open-design
- URL: https://github.com/nexu-io/open-design
- Sao: 112.970 (21/12/2026). Commit gần nhất: 19/12/2026 (`7f5c0c0`). Giấy phép: Apache-2.0.
- SKILL.md: 565 file, ví dụ `design-templates/critique/SKILL.md`.
- Thay đổi ở giao diện: đây là một ứng dụng thiết kế chạy cục bộ (daemon, app desktop, Docker), các SKILL.md là mẫu thiết kế cho chính ứng dụng đó.
- Lệnh cài (README): bảng agent hỗ trợ ghi `od mcp install claude` cho Claude Code.
- Shell, mạng, quyền: **ngoài phạm vi thiết kế.** Phải chạy daemon và CLI `od`; README quảng cáo gói trả phí "OpenDesign Go".
- Trùng: không xác định.
- Mức đọc: chỉ README và danh sách file. **Chưa rà 565 SKILL.md và mã ứng dụng.**

### 8. blader/humanizer
- URL: https://github.com/blader/humanizer
- Sao: 83.046 (21/12/2026). Commit gần nhất: 20/12/2026 (`772ddef`). Giấy phép: MIT.
- SKILL.md: `SKILL.md` ở gốc và `skills/humanizer/SKILL.md`.
- Thay đổi ở giao diện: không đụng tới hình thức; viết lại văn bản để bỏ dấu hiệu văn AI (tương phản "không phải X mà là Y", bộ ba gượng, câu chốt một dòng).
- Lệnh cài (README): `npx skills add blader/humanizer`. Dạng plugin: `/plugin marketplace add blader/humanizer` rồi `/plugin install humanizer@humanizer`.
- Shell, mạng, quyền: không. `scripts/validate-package.py` là công cụ của người bảo trì.
- Trùng: trùng một phần với mục viết trong `frontend-design`. Các mẫu nhận diện là của văn tiếng Anh.
- Mức đọc: frontmatter và README.

### 9. Nutlope/hallmark
- URL: https://github.com/Nutlope/hallmark
- Sao: 71.761 (21/12/2026). Commit gần nhất: 11/11/2026 (`04977e1`). Giấy phép: MIT.
- SKILL.md: `skills/hallmark/SKILL.md`; thư mục skill có 101 file markdown.
- Thay đổi ở giao diện: đặt một "Floor" 16 điều không được miễn (mọi màu và font qua token, không eyebrow, không chữ hoa giãn làm nhãn, không gradient tím sang xanh, không thẻ trong thẻ, có `:focus-visible` và `prefers-reduced-motion`) và chia theme để các lần dựng không giống nhau.
- Lệnh cài (README): `npx skills add nutlope/hallmark -g`. Dạng plugin: `/plugin marketplace add nutlope/hallmark`, then `/plugin install hallmark@hallmark`.
- Shell, mạng, quyền: có, chỉ khi agent gọi. Script Node: `sloplint.mjs` (lint), `theme.mjs`, `capture.mjs` (cần `puppeteer-core`). `theme.mjs` tải ảnh từ upload.wikimedia.org. `imagegen.mjs` gọi api.together.xyz bằng `TOGETHER_API_KEY`, **là dịch vụ trả phí**. `install-hook.mjs` chỉ ghi hook vào `.claude/settings.json` khi được chạy. Frontmatter không có hook.
- Trùng: `anti-ai-type` đã rút từ `references/fonts.md` và `craft.md`; `anti-ai-color` đã rút từ `craft.md`, `gates.md`, `dark-mode.md`, `data-viz.md`.
- Mức đọc: 54 dòng đầu SKILL.md (toàn bộ Floor và Flow), quét script, đọc đầu `install-hook.mjs`.

### 10. emilkowalski/skills
- URL: https://github.com/emilkowalski/skills
- Sao: 67.075 (21/12/2026). Commit gần nhất: 17/12/2026 (`82d613b`). Giấy phép: MIT.
- SKILL.md: 23 skill, ví dụ `skills/emil-design-eng/SKILL.md`, `skills/animate/SKILL.md`, `skills/review-animations/SKILL.md`.
- Thay đổi ở giao diện: quyết định có animate hay không theo tần suất dùng, chọn easing và thời lượng (UI dưới 300 ms, không dùng `ease-in`), chỉ animate `transform` và `opacity`.
- Lệnh cài (README): `npx skills@latest add emilkowalski/skills`. Dạng plugin: `/plugin marketplace add emilkowalski/skills` rồi `/plugin install emil@emilkowalski`.
- Shell, mạng, quyền: không. Repo chỉ có 36 file markdown và 2 file JSON.
- Trùng: không trùng ba skill đã có, trừ một đoạn ngắn về motion trong `frontend-design`.
- Mức đọc: `emil-design-eng/SKILL.md` dòng 52–135, frontmatter của ba skill, quét toàn repo.

## 3. Repo dạng danh sách tổng hợp (để riêng)

| Repo | Sao (21/12/2026) | Giấy phép | Ghi chú |
| --- | --- | --- | --- |
| VoltAgent/awesome-design-md | 143.498 | MIT | Bộ sưu tập file DESIGN.md, không phải SKILL.md |
| ComposioHQ/awesome-claude-skills | 81.989 | GitHub không nhận diện | Danh sách skill |
| hesreallyhim/awesome-claude-code | 60.463 | NOASSERTION | Danh sách tài nguyên Claude Code |
| VoltAgent/awesome-openclaw-skills | 54.372 | MIT | Danh sách skill |
| sickn33/agentic-awesome-skills | 53.087 | MIT | Kho gom skill từ nhiều nguồn |
| VoltAgent/claude-code-skills | 38.380 | MIT | Danh sách skill |
| travisvn/awesome-claude-skills | 16.150 | GitHub không nhận diện | Danh sách skill |
| bergside/awesome-design-skills | 4.126 | MIT | Danh sách DESIGN.md và SKILL.md thiết kế |
| rohitg00/awesome-claude-design | 1.296 | MIT | Thư viện DESIGN.md |

Chỉ lấy số sao và mô tả, không mở từng danh sách.

## 4. Đã xét nhưng không vào mười ứng viên

| Repo | Sao | Lý do |
| --- | --- | --- |
| anthropics/claude-code | 159.954 | Đường dẫn `plugins/frontend-design/...` trên `main` trả 404 ngày 21/12/2026, không xác nhận được SKILL.md thiết kế |
| cathrynlavery/diagram-design | 83.304 | Thiết kế sơ đồ, không phải giao diện web |
| vercel-labs/agent-skills | 36.181 | Dưới ngưỡng. Có `skills/web-design-guidelines/SKILL.md` (markdown, quy tắc đóng gói sẵn, không tải từ mạng). GitHub không nhận diện giấy phép |
| zarazhangrui/frontend-slides | 34.851 | Slide, không phải website |
| alchaincyf/huashu-design | 32.629 | Dưới ngưỡng, chưa rà |
| heydamir/unslop | 32.404 | Dưới ngưỡng. Có `skills/unslop/SKILL.md`, giấy phép CC-BY-4.0 |
| google-labs-code/stitch-skills | 18.606 | Dưới ngưỡng, chưa rà |
| elayadesign/ai-design-skills | 17.823 | Dưới ngưỡng, chưa rà |
| ConardLi/garden-skills | 17.009 | Dưới ngưỡng, chưa rà |
| jakubkrehel/skills | 14.360 | Dưới ngưỡng, chưa rà |
| ibelick/ui-skills | 12.485 | Dưới ngưỡng, chưa rà |
| MengTo/Skills | 11.892 | Dưới ngưỡng, chưa rà |
| miqdadbadjuber/anti-slop | 11.705 | Dưới ngưỡng, chưa rà |

"Chưa rà" nghĩa là chưa mở SKILL.md, chỉ có số sao và mô tả từ search API.

## 5. Trùng chức năng với ba skill đã có

| Skill đã có | Ứng viên trùng | Mức trùng |
| --- | --- | --- |
| frontend-design | anthropics/skills | Cùng một skill, khác phiên bản |
| frontend-design | gstack (design-*), addyosmani (frontend-ui-engineering), taste-skill, hallmark | Cùng mục tiêu chống mặc định; khác cách làm |
| anti-ai-type | taste-skill, impeccable, hallmark | Skill của bạn rút từ chính ba repo này và thêm kiểm tra tiếng Việt mà cả ba không có |
| anti-ai-type | ui-ux-pro-max | Trùng việc chọn cặp font; dữ liệu của nó gồm cả font bị `anti-ai-type` cấm |
| anti-ai-color | hallmark, impeccable | Skill của bạn rút từ hai repo này |
| anti-ai-color | ui-ux-pro-max | Trùng việc chọn bảng màu; nó chọn theo ngành, `anti-ai-color` coi đó là lối mòn |
| (không skill nào) | emilkowalski/skills | Không trùng: chuyển động |
| (không skill nào) | taste-copywriting, humanizer | Trùng một phần với mục viết của `frontend-design` |

## 6. Năm skill được chọn

Theo chỉ đạo ngày 21/12/2026 lúc 16:09: chọn theo số sao, không chờ duyệt. Cách áp dụng: xếp theo sao các repo **chuyên về thiết kế giao diện**. Ba repo đa chủ đề (anthropics/skills, gstack, addyosmani/agent-skills) bị loại khỏi thứ hạng vì số sao của chúng không đo phần thiết kế, và `frontend-design` thì bạn đã có. open-design là ứng dụng, humanizer là skill viết văn.

| Thứ tự | Skill | Sao | Lý do (một câu) | Trạng thái |
| --- | --- | --- | --- | --- |
| 1 | ui-ux-pro-max | 166.235 | Nhiều sao nhất trong nhóm chuyên thiết kế và là skill duy nhất có dữ liệu tra cứu theo loại sản phẩm. | Đã chép vào dự án |
| 2 | taste-skill | 131.841 | Bổ sung quy trình rút hướng nghệ thuật từ đề bài và skill câu chữ giao diện. | Chỉ chép `taste-copywriting`; skill chính chưa cài |
| 3 | impeccable | 129.028 | Có bộ lệnh rà soát và tài liệu tham chiếu sâu nhất về chữ, màu, bố cục. | Chưa cài |
| 4 | hallmark | 71.761 | Có bộ "Floor" kiểm tra được bằng lint, hợp làm tiêu chí nghiệm thu. | Đã chép vào dự án |
| 5 | emilkowalski/skills | 67.075 | Lấp mảng chuyển động mà ba skill đã có không phủ. | Đã chép 7 trong 23 skill |

### Đã chép vào `.claude/skills/` của dự án
Chép file ở commit cố định, kèm LICENSE, không chạy trình cài. Chi tiết ở `.claude/skills/VENDORED.md`.

- `ui-ux-pro-max/` (4,0 MB): chỉ skill chính. Không chép `design` (gọi Gemini API, đọc `.env`) và `ui-styling` (chạy `npx`).
- `hallmark/` (7,2 MB): nguyên thư mục skill. Không dùng `imagegen.mjs` vì đó là dịch vụ trả phí.
- `emil-design-eng/`, `animate/`, `review-animations/`, `animation-performance/`, `fix-layout-shift/`, `choreograph/`, `pick-ui-library/`: các skill motion cho web. Bỏ các skill về Expo, Swift, mobile.
- `taste-copywriting/` (12 KB): một file markdown, không hook.

### Chưa cài, kèm lý do
- **taste-skill (skill chính):** frontmatter đăng ký hook `Stop` tự chạy mã Node sau mỗi lượt, và thư mục nặng 122 MB. Tôi chưa đọc hết 515 file mã nên không tự bật một hook chạy tự động trên máy bạn. Muốn cài: `npx skills add Leonxlnx/taste-skill --skill design-taste-frontend`.
- **impeccable:** launcher tải và chạy binary từ mạng, có kiểm tra cập nhật và gọi impeccable.style. Muốn cài: `npx impeccable install`; nếu không muốn gọi mạng thì đặt `IMPECCABLE_OFFLINE=1`.

Phần hướng dẫn bằng chữ của hai skill này (SKILL.md và thư mục tham chiếu) vẫn được dùng làm nguồn rút nguyên tắc cho BUILD_BRIEF.md, vì đọc tài liệu không cần cài.

## 7. Giả định

- "Nhiều sao nhất" tính trong tập tìm được bằng các truy vấn ở mục 1, không phải toàn GitHub.
- Xếp hạng để chọn chỉ tính repo chuyên thiết kế giao diện. Nếu bạn muốn tính cả repo đa chủ đề thì thứ tự theo sao là: anthropics/skills, ui-ux-pro-max, gstack, taste-skill, impeccable.
- "Cài" nghĩa là chép thư mục skill vào `.claude/skills/` của dự án. Phiên làm việc này chạy trên workspace đám mây nên không cài được vào Claude Code trên máy bạn; khi thư mục dự án được chép về máy, Claude Code sẽ nạp các skill này ở cấp dự án.
