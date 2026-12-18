# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

*   **Họ tên:** Trần Việt Anh
*   **Lớp:** CNTT3

## 1\. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
| --- | --- | --- | --- | --- |
| Hàng xe chờ (FR-01, FR-05) | Hai LinkedQueue (hang\_uu\_tien, hang\_thuong) | enqueue O(1), dequeue O(1), kiểm tra trùng khi xe đến O(n) | Xe đến trước phải được gọi trước (FIFO); danh sách liên kết có tail nên thêm cuối và lấy đầu đều O(1) | list + pop(0): lấy đầu O(n), dịch cả mảng. deque: nhanh nhưng đề (C-02) yêu cầu tự cài bằng Node |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai hàng trên + biến đếm \_lien\_tiep | goi\_xe O(1): chỉ xét đầu hai hàng và so sánh bộ đếm | Giữ FIFO trong mỗi hàng, bộ đếm bảo đảm sau 3 xe ưu tiên thì có 1 xe thường nên xe thường không bị bỏ quên | Một hàng duy nhất xếp theo mức pin: chèn O(n), ưu tiên tuyệt đối làm xe thường bị bỏ quên. Heap: O(log n), khó giữ FIFO giữa các xe cùng mức |
| Xe rời hàng chờ (FR-07) | LinkedQueue.roi\_hang: duyệt từ head, nối node trước với node sau | O(n) (tìm node), nối lại O(1) | Xe có thể ở giữa hàng; duyệt một lần là đủ và giữ nguyên thứ tự những xe còn lại | Danh sách liên kết đôi + tra cứu bằng dict để O(1): đề cấm dict làm công cụ tra cứu (C-03). list.remove: không đáp ứng C-02 |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list ds\_lich + hai LinkedStack (\_lich\_su, \_lam\_lai) | push/pop O(1); dat\_lich O(n) (kiểm tra trùng); huy\_lich O(n) | Hoàn tác lấy thao tác gần nhất trước nên cần LIFO; thao tác vừa hoàn tác sang ngăn xếp thứ hai để làm lại | Hàng đợi: lấy thao tác cũ nhất, sai thứ tự hoàn tác. Lưu bản sao cả ds\_lich ở mỗi bước: mỗi thao tác O(n) và tốn bộ nhớ |
| Danh sách 5 xe vừa gọi (FR-06) | deque(maxlen=5) | append O(1), tự bỏ phần tử cũ nhất khi đầy | Cần cửa sổ trượt kích thước cố định, maxlen làm việc đó sẵn | list + pop(0) hoặc cắt lát: O(n) và phải tự kiểm tra độ dài. LinkedQueue tự quản lý kích thước: nhiều mã hơn mà không lợi gì |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc giá \[(số kWh, đơn giá), ...\] | O(b) lần gọi, b = số bậc (b = 3) | Mỗi lần xử lý một bậc rồi gọi lại với phần kWh còn lại và các bậc sau; đúng với mọi bảng giá | Vòng lặp: đề cấm. if/elif cố định theo 10 và 20 kWh: sai khi đổi bảng giá |

## 2\. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
| --- | --- | --- |
| LinkedQueue.enqueue | O(1) | Có sẵn con trỏ tail nên nối node mới vào cuối không phải duyệt. |
| LinkedQueue.dequeue | O(1) | Chỉ đổi head sang node kế tiếp. |
| LinkedQueue.roi\_hang | O(n) | Phải duyệt từ head để tìm node đầu tiên có giá trị cần bỏ, xấu nhất là ở cuối hoặc không có. |
| LichSac.huy\_lich | O(n) | Tìm biển số trong ds\_lich (in, index) và xoá làm dịch các phần tử sau, đều tuyến tính. |
| LichSac.hoan\_tac (thao tác huỷ) | O(n) | Pop ngăn xếp O(1) nhưng insert lại đúng vị trí trong list phải dịch các phần tử phía sau. |
| TramSac.xe\_den | O(n) | Kiểm tra trùng phải duyệt cả hai hàng; sau đó enqueue chỉ O(1). |
| TramSac.goi\_xe | O(1) | Chỉ xem đầu hai hàng, so sánh bộ đếm và dequeue/append đều O(1). |

## 3\. Số đo hiệu năng (chức năng 10 trên máy của bạn)

  
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)  
20000 | 27.1 | 1.9 | 0.5  
40000 | 114.4 | 3.8 | 0.9  
80000 | 463.3 | 6.9 | 1.7

Nhận xét: khi n gấp đôi, thời gian của list.pop(0) tăng khoảng 4 lần (27 → 114 → 463 ms), còn LinkedQueue và deque chỉ tăng khoảng 2 lần. Lý do: mỗi lần pop(0) phải dịch toàn bộ phần tử còn lại nên lấy hết n phần tử tốn O(n²), trong khi dequeue và popleft mỗi lần O(1) nên tổng O(n). deque nhanh nhất vì cài bằng C, LinkedQueue chậm hơn vài lần do chạy bằng mã Python thuần nhưng cùng tốc độ tăng. Kết luận: VoltGo không nên dùng list.pop(0) cho hàng chờ lớn; dùng LinkedQueue (theo yêu cầu tự cài của đề), còn nếu không bị ràng buộc thì dùng deque.

## 4\. Phân tích mã do AI sinh (ai\_thong\_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
| --- | --- | --- | --- |
| ai\_tong\_kwh | Đúng | O(n) | Duyệt một lần cộng dồn kwh; danh sách rỗng trả 0 đúng. Dữ liệu thử: \[\] → 0; phiên 10, 5, 7 → 22. |
| ai\_bo\_phien\_xong | Sai | O(n²) | Gọi remove trong lúc duyệt chính list đó nên bỏ sót phần tử đứng liền sau phần tử bị xoá; lại sửa trực tiếp ds\_phien (đề cấm) và trả về chính list đầu vào. Thử \[xong A, xong B, dang\_sac C\] trả \[B, C\] thay vì \[C\], và đầu vào bị mất A. Mỗi remove O(n) nên tổng O(n²). |
| ai\_dem\_luot | Đúng về kết quả | O(n²) | Thứ tự xuất hiện đầu tiên đúng, không sửa đầu vào: \["B","A","B","C","A","B"\] → \[("B",3),("A",2),("C",1)\], \[\] → \[\]. Nhưng với mỗi biển số lại dựng list kiểm tra in và gọi count (đều O(n)); thử 20.000 lượt mất khoảng 0,44 s. Với số lượt sạc của một trạm trong ngày thì chấp nhận được. |