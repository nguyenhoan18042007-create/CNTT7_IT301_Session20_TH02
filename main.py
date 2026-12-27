"""Chương trình menu dòng lệnh lịch khám Bệnh viện Tâm Anh. Chạy: python main.py"""
from lich_kham import make_visits, check_doctor, visits_of, add_visit


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")
    print("1. Xem lịch khám")
    print("2. Tra lượt khám của bác sĩ")
    print("3. Thêm lượt khám")
    print("4. Thoát")


def show_rows(rows, start):
    """Có sẵn. In từng dòng "2. BS104 | 08:30 | BN2002" với vị trí bắt đầu start."""
    for k, (doctor, time, patient) in enumerate(rows, start):
        print("%d. %s | %s | %s" % (k, doctor, time, patient))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    visits = make_visits()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                show_rows(visits, 0)
            elif choice == "2":
                doctor = check_doctor(input("Mã bác sĩ: "))
                start, rows = visits_of(visits, doctor)
                if rows:
                    show_rows(rows, start)
                    print(f"{doctor}: {len(rows)} lượt khám, từ vị trí {start} đến {start + len(rows) - 1}")
                else:
                    print(f"{doctor}: chưa có lượt khám (vị trí chèn {start})")
            elif choice == "3":
                doctor = input("Mã bác sĩ: ")
                time = input("Giờ khám: ")
                patient = input("Mã bệnh nhân: ")
                position = add_visit(visits, doctor, time, patient)
                code, time, _ = visits[position]
                print(f"Đã thêm {code} lúc {time} ở vị trí {position}")
            elif choice == "4":
                print(f"Lịch có {len(visits)} lượt khám. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
