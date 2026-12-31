#!/usr/bin/env bash
# Quét khoá bí mật trong toàn bộ lịch sử git và trong dist/ bằng gitleaks.
# Cần file gitleaks (https://github.com/gitleaks/gitleaks/releases, đối chiếu checksums.txt).
# Dùng: tools/scan_secrets.sh /đường/dẫn/gitleaks
# firebaseConfig (apiKey dạng AIza...) là định danh công khai của web app Firebase, được phép có;
# nếu gitleaks báo nó, xem tay rồi thêm fingerprint vào .gitleaksignore kèm lý do.
set -euo pipefail
GL="${1:-gitleaks}"
cd "$(dirname "$0")/.."
"$GL" git --no-banner --redact --gitleaks-ignore-path .gitleaksignore .
if [ -d dist ]; then "$GL" dir --no-banner --redact dist; fi
echo "Không thấy khoá bí mật."
