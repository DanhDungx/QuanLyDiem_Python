import csv
import os


def doc_du_lieu(duong_dan_file):
    """
    Doc du lieu sinh vien tu file CSV.
    Kiem tra file ton tai va diem hop le.
    """
    danh_sach_sv = []

    if not os.path.exists(duong_dan_file):
        print(f"Loi: Khong tim thay tep '{duong_dan_file}'.")
        return []

    try:
        with open(duong_dan_file, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for dong in reader:
                try:
                    diem_python = float(dong["diem_python"])
                    diem_csdl = float(dong["diem_cSDL"])

                    if not (0 <= diem_python <= 10 and 0 <= diem_csdl <= 10):
                        print(
                            f"Loi du lieu cua sinh vien {dong['ma_sv']}: "
                            "Diem phai nam trong khoang tu 0 den 10."
                        )
                        continue

                    danh_sach_sv.append({
                        "ma_sv": dong["ma_sv"],
                        "ho_ten": dong["ho_ten"],
                        "diem_python": diem_python,
                        "diem_csdl": diem_csdl
                    })

                except ValueError:
                    print(
                        f"Loi du lieu cua sinh vien {dong['ma_sv']}: "
                        "Diem khong hop le."
                    )

    except Exception as e:
        print(f"Co loi khi doc tep: {e}")

    return danh_sach_sv


def tinh_diem_trung_binh(diem_python, diem_csdl):
    """
    Tinh diem trung binh cua sinh vien.
    """
    return (diem_python + diem_csdl) / 2


def xep_loai(diem_tb):
    """
    Xep loai hoc luc dua tren diem trung binh.
    """
    if diem_tb >= 8.0:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


def hien_thi_danh_sach(danh_sach_sv):
    """
    Hien thi danh sach sinh vien cung diem trung binh va xep loai.
    """
    print("\nDANH SACH SINH VIEN")
    print("-" * 90)
    print(
        f"{'Ma SV':<10}"
        f"{'Ho ten':<25}"
        f"{'Python':<10}"
        f"{'CSDL':<10}"
        f"{'TB':<10}"
        f"{'Xep loai':<15}"
    )
    print("-" * 90)

    for sv in danh_sach_sv:
        diem_tb = tinh_diem_trung_binh(
            sv["diem_python"],
            sv["diem_csdl"]
        )

        print(
            f"{sv['ma_sv']:<10}"
            f"{sv['ho_ten']:<25}"
            f"{sv['diem_python']:<10.1f}"
            f"{sv['diem_csdl']:<10.1f}"
            f"{diem_tb:<10.2f}"
            f"{xep_loai(diem_tb):<15}"
        )


def tim_sinh_vien_gioi_nhat(danh_sach_sv):
    """
    Tim sinh vien co diem trung binh cao nhat.
    """
    if not danh_sach_sv:
        return None

    return max(
        danh_sach_sv,
        key=lambda sv: tinh_diem_trung_binh(
            sv["diem_python"],
            sv["diem_csdl"]
        )
    )


def main():
    duong_dan_file = "data/sinhvien.csv"

    danh_sach_sv = doc_du_lieu(duong_dan_file)

    if not danh_sach_sv:
        print("Khong co du lieu sinh vien de xu ly.")
        return

    hien_thi_danh_sach(danh_sach_sv)

    sv_gioi_nhat = tim_sinh_vien_gioi_nhat(danh_sach_sv)

    diem_tb = tinh_diem_trung_binh(
        sv_gioi_nhat["diem_python"],
        sv_gioi_nhat["diem_csdl"]
    )

    print("\nSINH VIEN CO DIEM TRUNG BINH CAO NHAT")
    print("-" * 50)
    print(f"Ma SV: {sv_gioi_nhat['ma_sv']}")
    print(f"Ho ten: {sv_gioi_nhat['ho_ten']}")
    print(f"Diem trung binh: {diem_tb:.2f}")
    print(f"Xep loai: {xep_loai(diem_tb)}")


if __name__ == "__main__":
    main()
