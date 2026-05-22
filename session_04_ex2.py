tong_doanh_thu = 0
so_ngay_dat_muc_tieu = 0

for ngay in range(1, 8):
    doanh_thu = int(input("Nhập doanh thu ngày " + str(ngay) + ": "))
    tong_doanh_thu += doanh_thu

    if doanh_thu >= 5000000:
        so_ngay_dat_muc_tieu += 1

trung_binh = tong_doanh_thu / 7

print("\n--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print("Tổng doanh thu tuần:", tong_doanh_thu, "VND")
print("Doanh thu trung bình mỗi ngày:", trung_binh, "VND")
print("Số ngày đạt mục tiêu:", so_ngay_dat_muc_tieu, "ngày")