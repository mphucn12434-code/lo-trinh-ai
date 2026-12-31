import subprocess
import tempfile
from pathlib import Path

LOI = r"""
#include <stdio.h>
#include <string.h>
void luu_ten(const char *vao) { char ten[16]; strcpy(ten, vao); printf("xin chao %s\n", ten); }
int main(void) { char dong[256]; if (!fgets(dong, sizeof dong, stdin)) return 1; dong[strcspn(dong, "\n")] = 0; luu_ten(dong); return 0; }
"""
SUA = r"""
#include <stdio.h>
#include <string.h>
void luu_ten(const char *vao) { char ten[16]; snprintf(ten, sizeof ten, "%s", vao); if (strlen(vao) >= sizeof ten) fprintf(stderr, "canh bao: ten bi cat con %zu ky tu\n", sizeof ten - 1); printf("xin chao %s\n", ten); }
int main(void) { char dong[256]; if (!fgets(dong, sizeof dong, stdin)) return 1; dong[strcspn(dong, "\n")] = 0; luu_ten(dong); return 0; }
"""


def bien_dich(ma, duong):
    src = duong.with_suffix(".c"); src.write_text(ma)
    r = subprocess.run(["gcc", "-fsanitize=address", "-g", "-O0", "-o", str(duong), str(src)], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)


def chay(duong, dau_vao):
    r = subprocess.run([str(duong)], input=dau_vao + "\n", capture_output=True, text=True, timeout=20, env={"ASAN_OPTIONS": "detect_leaks=0"})
    return r.returncode, r.stdout, r.stderr


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); bien_dich(LOI, d / "loi"); bien_dich(SUA, d / "sua"); dai = "A" * 40
        kq = {"lỗi": chay(d / "loi", dai), "sửa": chay(d / "sua", dai), "sửa, ngắn": chay(d / "sua", "An")}
        print("| bản | mã thoát | sanitizer báo | stdout |\n|---|---|---|---|")
        for ten, (rc, out, err) in kq.items():
            print(f"| {ten} | {rc} | {'có' if 'AddressSanitizer' in err else 'không'} | {out.strip()[:40]} |")
        rc, out, err = kq["lỗi"]; assert rc != 0 and "AddressSanitizer" in err and "luu_ten" in err
        rc, out, err = kq["sửa"]; assert rc == 0 and "AddressSanitizer" not in err and out.strip() == "xin chao " + "A" * 15 and "bi cat" in err
        assert kq["sửa, ngắn"][1].strip() == "xin chao An"
    print("OK")
