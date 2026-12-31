import numpy as np

GTC_PER_PPM = 2.12
C0 = 315.0            # ppm năm 1960, kho cân bằng
K = 0.03              # phần dư được hấp thụ mỗi năm (minh hoạ)
D13_KQ, D13_HOA_THACH = -7.0, -28.0   # phần nghìn, minh hoạ

if __name__ == "__main__":
    C, d13 = C0, D13_KQ; tong_phat_thai = 0.0
    for nam in range(1960, 2021):
        E = 2.5 + (nam - 1960) * 0.12        # GtC/năm, tăng tuyến tính (minh hoạ)
        them = E / GTC_PER_PPM; tong_phat_thai += them
        d13 = (C * d13 + them * D13_HOA_THACH) / (C + them)
        C += them
        hap_thu = K * (C - C0); C -= hap_thu   # đại dương và đất hấp thụ phần dư, đồng vị gần như không đổi theo giả định
    tich_luy = C - C0; af = tich_luy / tong_phat_thai
    print(f"CO2 2020 ≈ {C:.0f} ppm (minh hoạ), δ13C {d13:.2f}‰, tích luỹ {tich_luy:.0f} ppm trên tổng phát thải {tong_phat_thai:.0f} ppm, airborne fraction {af:.2f}")
    assert C > C0 and d13 < D13_KQ and 0.4 <= af <= 0.6
    print("Mô hình hộp một kho để minh hoạ dấu hiệu, không thay cho số liệu đo của NOAA hay IPCC."); print("OK")
