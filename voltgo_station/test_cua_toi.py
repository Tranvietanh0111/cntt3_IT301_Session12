"""FR-04: test của tôi cho LinkedQueue, LinkedStack, LichSac (tập trung trường hợp biên).
Kiểm tra ngoại lệ bằng try/except, không dùng pytest.raises."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def bao_loi(ham, *args):
    """Gọi ham(*args); trả (loại lỗi, thông báo) nếu có lỗi, không có thì trả None."""
    try:
        ham(*args)
    except Exception as loi:
        return (type(loi), str(loi))
    return None


# ---------- LinkedQueue ----------
def test_queue_rong():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0
    assert bao_loi(q.dequeue) == (IndexError, "hàng đợi rỗng")
    assert bao_loi(q.peek) == (IndexError, "hàng đợi rỗng")
    assert q.roi_hang("A") is False
    assert q.head is None and q.tail is None


def test_queue_mot_phan_tu_roi_ve_none():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.head is q.tail and q.size() == 1
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.size() == 0


def test_queue_lay_het_roi_them_lai():
    q = LinkedQueue()
    for x in [1, 2, 3]:
        q.enqueue(x)
    for _ in range(3):
        q.dequeue()
    q.enqueue(9)                       # tail phải được dựng lại đúng
    q.enqueue(10)
    assert q.to_list() == [9, 10] and q.size() == 2
    assert q.tail.value == 10 and q.head.value == 9


def test_queue_roi_hang_dau_giua_cuoi():
    q = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True     # đầu
    assert q.head.value == "B"
    assert q.roi_hang("D") is True     # cuối: tail phải lùi về C
    assert q.tail.value == "C" and q.tail.next is None
    assert q.roi_hang("C") is True
    assert q.to_list() == ["B"] and q.size() == 1
    q.enqueue("E")                     # enqueue sau khi bỏ cuối phải nối đúng
    assert q.to_list() == ["B", "E"]


def test_queue_roi_hang_phan_tu_duy_nhat_va_khong_co():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.roi_hang("Z") is False and q.size() == 1
    assert q.roi_hang("A") is True
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("B")
    assert q.to_list() == ["B"]


def test_queue_roi_hang_trung_gia_tri_chi_bo_node_dau_tien():
    q = LinkedQueue()
    for x in ["A", "B", "A"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A"] and q.size() == 2


# ---------- LinkedStack ----------
def test_stack_rong():
    s = LinkedStack()
    assert s.is_empty() and s.size() == 0
    assert bao_loi(s.pop) == (IndexError, "ngăn xếp rỗng")
    assert bao_loi(s.peek) == (IndexError, "ngăn xếp rỗng")


def test_stack_clear_roi_dung_lai():
    s = LinkedStack()
    for x in [1, 2, 3]:
        s.push(x)
    s.clear()
    assert s.is_empty() and s.size() == 0
    assert bao_loi(s.pop) == (IndexError, "ngăn xếp rỗng")
    s.push(7)
    assert s.peek() == 7 and s.size() == 1
    assert s.pop() == 7 and s.is_empty()


# ---------- LichSac ----------
def test_lich_trung_bao_loi_khong_ghi_gi():
    lich = LichSac()
    lich.dat_lich("A")
    assert bao_loi(lich.dat_lich, "A") == (ValueError, "Xe đã có lịch sạc")
    assert lich.ds_lich == ["A"]
    assert lich.hoan_tac() == "A"       # chỉ có 1 thao tác trong lịch sử
    assert lich.hoan_tac() is None


def test_lich_huy_khong_co_tra_false_khong_ghi_lich_su():
    lich = LichSac()
    assert lich.huy_lich("A") is False
    assert lich.hoan_tac() is None and lich.lam_lai() is None


def test_lich_hoan_tac_huy_ve_dung_vi_tri():
    lich = LichSac()
    for x in ["A", "B", "C"]:
        lich.dat_lich(x)
    assert lich.huy_lich("B") is True   # B ở giữa
    assert lich.huy_lich("C") is True
    assert lich.hoan_tac() == "C" and lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B" and lich.ds_lich == ["A", "B", "C"]


def test_lich_hoan_tac_nhieu_lan_va_lam_lai_nhieu_lan():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.huy_lich("A")
    assert lich.hoan_tac() == "A" and lich.hoan_tac() == "B" and lich.hoan_tac() == "A"
    assert lich.ds_lich == [] and lich.hoan_tac() is None
    assert lich.lam_lai() == "A" and lich.lam_lai() == "B" and lich.lam_lai() == "A"
    assert lich.ds_lich == ["B"] and lich.lam_lai() is None


def test_lich_thao_tac_moi_sau_hoan_tac_mat_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    lich.dat_lich("B")                  # thao tác mới: A không còn làm lại được
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]
    lich.hoan_tac()
    lich.huy_lich("Z")                  # huỷ thất bại KHÔNG xoá hàng chờ làm lại
    assert lich.lam_lai() == "B" and lich.ds_lich == ["B"]
    lich.hoan_tac()
    lich.dat_lich("C")                  # đặt thành công mới xoá
    assert lich.lam_lai() is None
