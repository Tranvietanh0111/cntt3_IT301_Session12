"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:           # hết dữ liệu nhập thì thoát êm, không báo lỗi
            break
        if lua_chon == "0":
            print("Tạm biệt!")
            print()
            break
        try:
            xu_ly(lua_chon, tram, lich)
        except ValueError as loi:  # mọi lỗi nghiệp vụ chỉ in ra, chương trình vẫn chạy
            print(f"Lỗi: {loi}")
        except EOFError:           # hết dữ liệu nhập giữa chừng: thoát êm
            break
        print()


def in_lich(lich):
    """In danh sách lịch sạc hiện tại."""
    print("Lịch sạc: " + noi(lich.ds_lich))


def xu_ly(lua_chon, tram, lich):
    """Thực hiện một chức năng của menu. Lỗi ValueError để main() bắt và in."""
    if lua_chon == "1":
        bien_so = input("Biển số: ")
        pin = input("Phần trăm pin: ")
        hang, bs = tram.xe_den(bien_so, pin)
        print(f"Đã xếp {bs} vào hàng {'ưu tiên' if hang == 'uu_tien' else 'thường'}.")
    elif lua_chon == "2":
        bs = tram.goi_xe()
        print(f"Mời xe {bs} vào trụ sạc." if bs else "Không có xe đang chờ.")
    elif lua_chon == "3":
        bien_so = input("Biển số: ")
        bs = chuan_hoa_bien_so(bien_so)
        if tram.roi_hang(bs):
            print(f"Xe {bs} đã rời hàng chờ.")
        else:
            print("Lỗi: Không tìm thấy xe trong hàng chờ")
    elif lua_chon == "4":
        n_uu, n_thuong = tram.so_xe_cho()
        print(f"Ưu tiên ({n_uu}): {noi(tram.hang_uu_tien.to_list())}")
        print(f"Thường ({n_thuong}): {noi(tram.hang_thuong.to_list())}")
        print(f"Vừa gọi: {noi(list(tram.gan_day))}")
    elif lua_chon == "5":
        bs = chuan_hoa_bien_so(input("Biển số: "))
        lich.dat_lich(bs)
        print(f"Đã đặt lịch cho {bs}.")
        in_lich(lich)
    elif lua_chon == "6":
        bs = chuan_hoa_bien_so(input("Biển số: "))
        if lich.huy_lich(bs):
            print(f"Đã huỷ lịch của {bs}.")
        else:
            print("Lỗi: Không có lịch của xe này")
        in_lich(lich)
    elif lua_chon == "7":
        bs = lich.hoan_tac()
        print(f"Đã hoàn tác thao tác của {bs}." if bs else "Không có thao tác để hoàn tác.")
        in_lich(lich)
    elif lua_chon == "8":
        bs = lich.lam_lai()
        print(f"Đã làm lại thao tác của {bs}." if bs else "Không có thao tác để làm lại.")
        in_lich(lich)
    elif lua_chon == "9":
        text = input("Số kWh: ").strip()
        # chỉ nhận chữ số ASCII (loại chữ, số âm, số thập phân, để trống)
        if not (text.isascii() and text.isdigit()) or not 1 <= int(text) <= 200:
            raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
        kwh = int(text)
        print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
    elif lua_chon == "10":
        print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
        for n, ms_list, ms_linked, ms_deque in do_goi_het([20000, 40000, 80000]):
            print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")


if __name__ == "__main__":
    main()
