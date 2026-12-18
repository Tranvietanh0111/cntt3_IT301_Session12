# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1\. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
| --- | --- | --- | --- |
| 1 | Claude |   | FR-05 đến FR-07 (tram\_sac.py), FR-08 (tien\_sac.py), FR-09 (do\_hieu\_nang.py), FR-10 (main.py), FR-11 (bo\_phien\_xong và đánh giá ba hàm ai\_\*), bản nháp PHAN\_TICH.md và NHAT\_KY\_AI.md |

## 2\. Giữ – sửa – loại bỏ (ai\_thong\_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
| --- | --- | --- | --- |
| ai\_tong\_kwh | Giữ | \[\] → 0; ba phiên kwh 10, 5, 7 → 22 | Đúng với yêu cầu, không đổi đầu vào, O(n). |
| ai\_bo\_phien\_xong | Sửa (loại bỏ hàm AI, viết lại bo\_phien\_xong) | \[xong A, xong B, dang\_sac C\] → hàm AI trả \[B, C\] (sai, còn B đã xong) và list đầu vào chỉ còn \[B, C\]; bản sửa trả \[C\], đầu vào vẫn đủ A, B, C | Xoá phần tử khi đang duyệt làm bỏ sót, đồng thời sửa ds\_phien trái yêu cầu. Bản sửa dùng list comprehension dựng list mới, O(n). |
| ai\_dem\_luot | Giữ (ghi chú: O(n²)) | \["B","A","B","C","A","B"\] → \[("B",3),("A",2),("C",1)\]; \[\] → \[\]; \["A"\] → \[("A",1)\] | Kết quả và thứ tự đúng. Chỉ chậm khi số lượt rất lớn (20.000 lượt ≈ 0,44 s), với một trạm trong ngày không đáng kể. |

## 3\. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

*   **Đoạn mã AI gợi ý:** ai\_bo\_phien\_xong dùng for phien in ds\_phien: if phien\["trang\_thai"\] == "xong": ds\_phien.remove(phien) rồi return ds\_phien.
*   **Lỗi:** xoá phần tử trong lúc duyệt chính list đó nên chỉ số bị lệch, phần tử đứng ngay sau phần tử vừa xoá bị bỏ qua; ngoài ra hàm sửa trực tiếp ds\_phien (yêu cầu là không được sửa) và trả về chính list đó.
*   **Dữ liệu thử làm lộ lỗi:** \[{"bien\_so":"A","trang\_thai":"xong"}, {"bien\_so":"B","trang\_thai":"xong"}, {"bien\_so":"C","trang\_thai":"dang\_sac"}\]. Hàm AI trả \[B, C\] (B đã xong vẫn còn), và sau khi gọi list đầu vào chỉ còn \[B, C\]. Hai phiên "xong" đứng liền nhau là trường hợp biên làm lộ lỗi; ví dụ trong test công khai chỉ có một phiên xong nên không phát hiện được.
*   **Cách sửa:** \[phien for phien in ds\_phien if phien\["trang\_thai"\] != "xong"\] – dựng list mới, giữ thứ tự, O(n), không đụng đến đầu vào.