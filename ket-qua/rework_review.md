# Rà soát bản rework trên CVAT local · Nhóm 53

## Nguồn và phiên bản

- CVAT local `2.82.0` tại `http://localhost:8080`; task tái tạo từ Data-VF local và `r2_L{1,2,3,4}_K2.csv`: `L1 #36`, `L2 #37`, `L3 #38`, `L4 #35` (job tương ứng cùng số).
- Mỗi task có 6 frame và 30 Shape cuboid sau khi nạp. Tọa độ CVAT làm tròn đến 2 chữ số thập phân; bản gốc v1 vẫn nằm nguyên trong `snapshots/r2_L*_K2.csv`.
- Snapshot sau sửa: `snapshots/rework_L{1,2,3,4}_K2.csv`, xuất từ trạng thái task CVAT sau các thao tác dưới đây. ID hộp trong bản rework là **CVAT shape ID**, khác ID hộp `#1–#5` của v1.
- SHA256 ghép tên tệp và nội dung bốn CSV, theo thứ tự L1–L4: `81f977f57dca7b6d84f819f8f49bf8f32220803b3fd16a90696203d39d7803fd`.

## Sửa nhãn và đối chiếu

| Task | Hộp v1 | CVAT shape ID | Quan sát | Thao tác |
| --- | --- | ---: | --- | --- |
| L1 #36 | `s01f30 #5` Cyclist | 4021 | 23 điểm chiếu vào bụi cây; camera không cho thấy người đi xe tại vùng hộp | Xóa hộp Cyclist nghi hộp ma |
| L3 #38 | `s03f35 #2` Bus | 4078 | 593 điểm trong hộp chiếu lên dải cây bụi ở `cam05/cam09`, không có Bus tại đó | Xóa hộp Bus ma |
| L4 #35 | `s05f24 #4` Truck | 3995 | 296 điểm chiếu lên vùng bụi cây và ô tô con; khung dài `9,43 m`, cao `2,89 m` không khớp xe con | Xóa hộp Truck sai vật và sai hình học; cần kiểm khả năng thiếu Car trong frame |

Các ảnh camera/BEV chỉ được xem trên máy local và không đưa vào fork Public. Việc xóa L1 và L4 là kết quả rà soát hiện tại; cần kiểm lại bằng view 3D và đối chiếu Gold trước khi khóa bản rework. Không tự thêm hộp Car vào L4 từ khung Truck cũ vì LiDAR của bụi cây và xe nằm chung vùng chiếu, chưa đo được tâm, kích thước và đáy của Car.

## Cờ còn lại sau khi chạy `checks.py`

| Phần việc | Số hộp | Cờ | Trạng thái |
| --- | ---: | --- | --- |
| L1 | 29 | 0 | Cần quét E5 trên frame, nhất là `s01f30` |
| L2 | 30 | 2 trên `s02f04`, CVAT #4034: `E2/R_DAY`, `E7/R_CENTER_OFFSET` | Chưa chỉnh z/tâm; ước lượng nền ngoài hộp có thể thuộc vật khác. Ảnh là xe thân kín, trong khi bảng Gold lịch sử ghi Truck; cần phân xử lớp và hình học |
| L3 | 29 | 1 trên `s03f54`, CVAT #4088: `E7/R_CENTER_OFFSET` | Camera thấy Bus bị cây bụi che một phần; chưa đủ căn cứ dời hộp. `s03f06 #1` (Cyclist) cũng cần kiểm thủ công dù script không gắn cờ |
| L4 | 29 | 1 trên `s04f28`, CVAT #3982: `E1/R_YAW_PCA` | PCA không phân biệt góc đảo 180°; cần xem đầu xe trên camera. Kiểm E5 cho ô tô ở `s05f24` |

Tổng `117` hộp, `4` cờ script trên `3` hộp. Cờ script không thay cho kết quả QC5. Mẫu `qc5.csv` và chữ ký Rework trong `decision.md` thuộc **snapshot v1 120 hộp**; không dùng `4/64` hay Gold lịch sử làm điểm của snapshot rework. Để ký Release cho bản này phải hoàn tất phân xử, quét E5, lấy mẫu QC5 mới đủ hạn ngạch và đối chiếu Gold cùng phiên bản.
