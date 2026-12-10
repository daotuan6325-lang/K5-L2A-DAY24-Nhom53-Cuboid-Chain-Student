# Trạng thái hồ sơ nộp bài · Nhóm 53

Kiểm lại ngày 10/12/2026 (UTC+7). Hồ sơ hình thức đã có các tệp yêu cầu trong `SUBMISSION.md`; `present.pdf` gồm 5 slide và có nguồn biên tập `present_source.html`. Bản PDF dùng bảng và chữ, không chứa ảnh camera, BEV hay Gold gốc.

## Exit ticket

Phiếu lưu chung ở [`exit_ticket.md`](exit_ticket.md), liên kết tới ba câu hỏi trong hướng dẫn lab và có dòng trả lời riêng cho cả bốn thành viên. Cả bốn dòng đã có lựa chọn `B/B/B`. Nguyễn Đại xác nhận dòng của mình lúc `2026-12-10 14:27:52 (UTC+7)` và xác nhận thay mặt ba bạn còn lại lúc `14:29:15`; chưa có xác nhận trực tiếp từ ba bạn. Chưa tự tính điểm Exit ticket; Coach chấm và quyết định cách thu bài chính thức theo `SUBMISSION.md`.

## Phạm vi kết quả

| Bộ dữ liệu | Bằng chứng đã có | Kết luận có thể nêu |
| --- | --- | --- |
| Snapshot v1 đã khóa `r2_L{1..4}_K2.csv` | 120 hộp; QC5 64 hộp, 16/phần việc, 25 hộp frame bẫy; 8/8 frame đã quét E5 | `4/64 = 6,25%` lỗi chính, `0` lỗi nặng đã xác minh; **Rework** theo ngưỡng 5%, ký trong `decision.md` |
| Snapshot sau sửa `rework_L{1..4}_K2.csv` | 117 hộp; `checks.py` còn 3 cờ, 2 ngoại lệ đã phân xử, 1 cờ L2 chưa phân xử | Đã sửa và xuất riêng từ CVAT local; **chưa có quyết định Release** |
| Gold | Có bảng tổng hợp lịch sử của v1 trong `gold_report.md`, chưa có Gold gốc để tái tính | Chỉ trình bày như số lịch sử; không dùng F1 0,9918 để chứng nhận bản sau sửa |

## Việc còn cần để nghiệm thu bản sau sửa

1. Xác minh vật thể/hình học của hộp L2 `s02f04` CVAT #4034 và hình học Car mới L4 `s05f24` CVAT #4092 trên CVAT/Gold.
2. Quét lại E5 theo frame và lấy mẫu QC5 mới trên đúng snapshot 117 hộp; ghi quyết định mới với giờ ký thực sau khi có kết quả.
3. Nhờ Coach đối chiếu Gold trên đúng phiên bản được chấm và giải thích mâu thuẫn giữa bảng Gold lịch sử với các hộp sai vật đã xác nhận.
4. Mỗi thành viên điền và xác nhận dòng của mình trong `exit_ticket.md`, nộp URL fork Public trên LMS và hoàn thành cách thu Exit ticket riêng nếu Coach yêu cầu.

Không sửa số Gold, không chuyển chữ ký Rework của v1 sang snapshot mới, không ghi nhận Release khi các điều kiện trên chưa hoàn thành.
