# Rà soát bản rework trên CVAT local · Nhóm 53

## Nguồn và phiên bản

- CVAT local `2.82.0` tại `http://localhost:8080`; task tái tạo từ Data-VF local và `r2_L{1,2,3,4}_K2.csv`: `L1 #36`, `L2 #37`, `L3 #38`, `L4 #35` (job tương ứng cùng số).
- Mỗi task có 6 frame và 30 Shape cuboid sau khi nạp. Tọa độ CVAT làm tròn đến 2 chữ số thập phân; bản gốc v1 vẫn nằm nguyên trong `snapshots/r2_L*_K2.csv`.
- Snapshot sau sửa: `snapshots/rework_L{1,2,3,4}_K2.csv`, xuất từ trạng thái task CVAT sau các thao tác dưới đây. ID hộp trong bản rework là **CVAT shape ID**, khác ID hộp `#1–#5` của v1.
- SHA256 ghép tên tệp và nội dung bốn CSV, theo thứ tự L1–L4: `88341c578a2460d5e47570bd09cb7945d3ef93ca2a9bb594582d7b59edfaa699`.

## Sửa nhãn và đối chiếu

| Task | Hộp v1 | CVAT shape ID | Quan sát | Thao tác |
| --- | --- | ---: | --- | --- |
| L1 #36 | `s01f30 #5` Cyclist | 4021 | 23 điểm chiếu vào bụi cây; camera không cho thấy người đi xe tại vùng hộp | Xóa hộp Cyclist nghi hộp ma |
| L3 #38 | `s03f35 #2` Bus | 4078 | 593 điểm trong hộp chiếu lên dải cây bụi ở `cam05/cam09`, không có Bus tại đó | Xóa hộp Bus ma |
| L4 #35 | `s05f24 #4` Truck | 3995 | 296 điểm chiếu lên vùng bụi cây và ô tô con; khung dài `9,43 m`, cao `2,89 m` không khớp xe con | Xóa hộp Truck sai vật và sai hình học |
| L4 #35 | `s05f24` Car mới | 4092 | Ô tô con thấy ở `cam05/cam09`; vùng hộp mới có 81 điểm LiDAR, đáy `-1,65 m`, kích thước `4,50 × 1,85 × 1,70 m` | Tạo Shape Car mới tại `(21,35; 33,50; -0,80)`, yaw `1,53 rad`; qua cổng `checks.py` nhưng cần xác nhận hình học bằng Gold |

Các ảnh camera/BEV chỉ được xem trên máy local và không đưa vào fork Public. Hộp Car mới được dựng riêng theo cụm điểm và hai camera, không đổi lớp trên khung Truck dài `9,43 m` cũ. Việc xóa L1 và L4 cùng hình học Car mới vẫn cần kiểm lại trên view 3D và đối chiếu Gold trước khi khóa bản rework.

## Cờ còn lại sau khi chạy `checks.py`

| Phần việc | Số hộp | Cờ | Trạng thái |
| --- | ---: | --- | --- |
| L1 | 29 | 0 | Cần quét E5 trên frame, nhất là `s01f30` |
| L2 | 30 | 2 trên `s02f04`, CVAT #4034: `E2/R_DAY`, `E7/R_CENTER_OFFSET` | Chưa chỉnh z/tâm; ước lượng nền ngoài hộp có thể thuộc vật khác. Ảnh là xe thân kín, trong khi bảng Gold lịch sử ghi Truck; cần phân xử lớp và hình học |
| L3 | 29 | 1 trên `s03f54`, CVAT #4088: `E7/R_CENTER_OFFSET` | Camera thấy Bus bị cây bụi che một phần; chưa đủ căn cứ dời hộp. `s03f06 #1` (Cyclist) cũng cần kiểm thủ công dù script không gắn cờ |
| L4 | 30 | 1 trên `s04f28`, CVAT #3982: `E1/R_YAW_PCA` | Hộp Cyclist chiếu lên vùng ô tô ở nhiều camera, nhưng vật thật và góc nhìn còn mơ hồ; cần kiểm lớp, tâm và hướng trong 3D. Car mới ở `s05f24` không có cờ script |

Tổng `118` hộp, `4` cờ script trên `3` hộp. Cờ script không thay cho kết quả QC5. Mẫu `qc5.csv` và chữ ký Rework trong `decision.md` thuộc **snapshot v1 120 hộp**; không dùng `4/64` hay Gold lịch sử làm điểm của snapshot rework. Để ký Release cho bản này phải hoàn tất phân xử, quét E5, lấy mẫu QC5 mới đủ hạn ngạch và đối chiếu Gold cùng phiên bản.
