# ===================================================
# CẤU HÌNH GIÁ TRỊ GÁN SẴN CHO CÁC BÀI TẬP
# ===================================================
# Bài 1: Gán số nguyên dương để tính giai thừa
SO_N_GIAI_THUA = 7

# Bài 2: Gán dãy số doanh thu (Ví dụ: Doanh thu 4 quý trong năm)
DAY_SO_DOANH_THU = [12.5, 15.0, 20.2, 18.1]

# Bài 3: Gán số tiền gốc và lãi suất năm để tính lãi kép
TIEN_GOC_BAN_DAU = 100000000  # 100 triệu VNĐ
LAI_SUAT_NAM = 6.0            # 6% / năm


# ===================================================
# ĐỊNH NGHĨA CÁC HÀM XỬ LÝ LOGIC
# ===================================================

def chay_bai_1(n):
    print("--- [BÀI 1] TÍNH GIAI THỪA ---")
    print(f"Giá trị đầu vào đã gán: n = {n}")
    
    if n < 0:
        print("==> Không tính được giai thừa cho số âm!\n")
        return
        
    giai_thua = 1
    for i in range(2, n + 1):
        giai_thua *= i
        
    print(f"==> Kết quả {n}! là: {giai_thua}\n")


def chay_bai_2(day_so):
    print("--- [BÀI 2] TÍNH DOANH THU TRUNG BÌNH ---")
    print(f"Dãy doanh thu đã gán: {day_so}")
    
    if len(day_so) == 0:
        print("==> Dãy số trống, không thể tính trung bình!\n")
        return
        
    tong_doanh_thu = sum(day_so)
    so_thang = len(day_so)
    trung_binh = tong_doanh_thu / so_thang
    
    print(f"-> Tổng doanh thu: {tong_doanh_thu:,.2f}")
    print(f"==> Doanh thu trung bình ({so_thang} phần tử): {trung_binh:,.2f}\n")


def chay_bai_3(so_tien_goc, lai_suat_nam):
    print("--- [BÀI 3] DỰ PHÓNG TIỀN GỬI LÃI KÉP (12 THÁNG) ---")
    print(f"Số tiền gốc: {so_tien_goc:,.0f} VNĐ | Lãi suất: {lai_suat_nam}%/năm")
    
    lai_suat_thang = (lai_suat_nam / 100) / 12
    tien_hien_tai = so_tien_goc
    
    print(f"\n{'Tháng':<8}{'Tiền gốc đầu tháng':<22}{'Tiền lãi trong tháng':<22}{'Tổng tiền cuối tháng':<22}")
    print("-" * 74)
    
    for thang in range(1, 13):
        tien_goc_dau_thang = tien_hien_tai
        tien_lai_trong_thang = tien_goc_dau_thang * lai_suat_thang
        tien_hien_tai = tien_goc_dau_thang + tien_lai_trong_thang
        print(f"{thang:<8}{tien_goc_dau_thang:<22,.0f}{tien_lai_trong_thang:<22,.0f}{tien_hien_tai:<22,.0f}")
        
    loi_nhuan = tien_hien_tai - so_tien_goc
    print("-" * 74)
    print(f"==> Tiền lãi thu được sau 12 tháng: {loi_nhuan:,.0f} VNĐ")
    print(f"==> Tổng số tiền rút ra (Gốc + Lãi): {tien_hien_tai:,.0f} VNĐ\n")


# ===================================================
# CHẠY TỰ ĐỘNG TOÀN BỘ CÁC BÀI TẬP
# ===================================================
if __name__ == "__main__":
    print("===================================================")
    print("   KẾT QUẢ CHẠY TỰ ĐỘNG CÁC BÀI TẬP (GIÁ TRỊ GÁN SẴN)")
    print("===================================================\n")
    
    chay_bai_1(SO_N_GIAI_THUA)
    chay_bai_2(DAY_SO_DOANH_THU)
    chay_bai_3(TIEN_GOC_BAN_DAU, LAI_SUAT_NAM)
    
    print("===================================================")
    print("Chương trình kết thúc hoàn thànn nhiệm vụ!")