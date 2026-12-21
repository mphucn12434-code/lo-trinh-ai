# Skill bên thứ ba đã chép vào dự án

Chép ngày 21/12/2026 từ bản sao `git clone --depth 1`. Không chạy trình cài hay script nào của các repo này. Lý do chọn và kết quả rà soát: xem `SKILLS.md` ở gốc dự án.

| Thư mục | Nguồn | Commit | Giấy phép | Phần đã chép |
| --- | --- | --- | --- | --- |
| `ui-ux-pro-max/` | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | `b8226e237e5815461b704137c615b7140033b2b7` | MIT | `.claude/skills/ui-ux-pro-max/` và `LICENSE` của repo |
| `hallmark/` | https://github.com/Nutlope/hallmark | `04977e15f3dfd6ee4b74c887dac3eb52665d6c92` | MIT | `skills/hallmark/` (có sẵn `LICENSE`) |
| `emil-design-eng/`, `animate/`, `review-animations/`, `animation-performance/`, `fix-layout-shift/`, `choreograph/`, `pick-ui-library/` | https://github.com/emilkowalski/skills | `82d613b20ae1ef6e8c1951232d8f8edabf784f95` | MIT | 7 trong 23 thư mục dưới `skills/`, mỗi thư mục kèm `LICENSE` của repo |
| `taste-copywriting/` | https://github.com/Leonxlnx/taste-skill | `bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb` | MIT | `skills/taste-copywriting/` và `LICENSE` của repo |

Lưu ý khi dùng:
- `ui-ux-pro-max` chạy `python scripts/search.py` khi được gọi; dữ liệu font và màu của nó có thể trái với `anti-ai-type` và `anti-ai-color`. Khi trái nhau, hai skill đó thắng.
- `hallmark` có script Node chạy khi được gọi. `scripts/imagegen.mjs` cần `TOGETHER_API_KEY` (dịch vụ trả phí): không dùng. `scripts/install-hook.mjs` ghi hook vào `.claude/settings.json`: không chạy khi chưa được người dùng đồng ý.
- Không thư mục nào ở đây khai báo hook trong frontmatter.

Gỡ: xoá thư mục tương ứng.
