# Bài 2 — Tra lịch khám theo bác sĩ

Bản tham khảo có sử dụng Codex. Đề ghi AI-0.

Dữ liệu vào là danh sách lượt khám đã sắp theo mã bác sĩ và giờ. Người dùng nhập mã để xem lịch, hoặc nhập mã, giờ và tên bệnh nhân để thêm. Kết quả tra là các lượt đúng mã theo thứ tự giờ. Mã sai, giờ sai và lượt trùng giờ của cùng bác sĩ được báo lỗi. Lịch rỗng hoặc bác sĩ chưa có lượt cho kết quả rỗng.

Chương trình hiển thị menu, kiểm tra đầu vào, xử lý lựa chọn rồi quay về menu. Tìm kiếm nhị phân cho hai biên trên đoạn nửa mở [lo, hi). Biên đầu tìm mã đầu tiên >= mã cần tra, còn biên sau tìm mã đầu tiên > mã cần tra. Khi mã ở giữa bằng mã đích, tìm biên đầu kéo hi về giữa, tìm biên sau đẩy lo qua giữa.

| Mã | Biên đầu | Biên sau |
| --- | --- | --- |
| BS104 | mid 4 → hi 4, mid 2 → hi 2, mid 1 → lo 2, trả 2 | mid 4 → lo 5, mid 6 → hi 6, mid 5 → hi 5, trả 5 |
| BS105 | mid 4 → lo 5, mid 6 → hi 6, mid 5 → hi 5, trả 5 | mid 4 → lo 5, mid 6 → hi 6, mid 5 → hi 5, trả 5 |

BS104 có ba lượt ở [2, 5). BS105 có hai biên trùng nên không có lượt. Mỗi biên tốn O(log n), lấy k dòng tốn thêm O(k). Tìm một điểm rồi quét sang hai bên tốn O(log n + k) để xác định cả đoạn. Thêm lượt dùng tìm kiếm nhị phân theo giờ trong đoạn của bác sĩ, rồi chèn vào list với chi phí dịch phần tử O(n).
