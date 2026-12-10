# Rà soát bản rework trên CVAT local · Nhóm 53

## Nguồn và phiên bản

- CVAT local `2.82.0` tại `http://localhost:8080`; task tái tạo từ Data-VF local và `r2_L{1,2,3,4}_K2.csv`: `L1 #36`, `L2 #37`, `L3 #38`, `L4 #35` (job tương ứng cùng số).
- Mỗi task có 6 frame và 30 Shape cuboid sau khi nạp. Tọa độ CVAT làm tròn đến 2 chữ số thập phân; bản gốc v1 vẫn nằm nguyên trong `snapshots/r2_L*_K2.csv`.
- Snapshot sau sửa: `snapshots/rework_L{1,2,3,4}_K2.csv`, xuất từ trạng thái task CVAT sau các thao tác dưới đây. ID hộp trong bản rework là **CVAT shape ID**, khác ID hộp `#1–#5` của v1.
- SHA256 ghép tên tệp và nội dung bốn CSV, theo thứ tự L1–L4: `5f53cf5b040f15525b5cf6027aa283f370d85f79c4b72cfd75a9c38eea2147e1`.

## Sửa nhãn và đối chiếu

| Task | Hộp v1 | CVAT shape ID | Quan sát | Thao tác |
| --- | --- | ---: | --- | --- |
| L1 #36 | `s01f30 #5` Cyclist | 4021 | 23 điểm chiếu vào bụi cây; camera không cho thấy người đi xe tại vùng hộp | Xóa hộp Cyclist nghi hộp ma |
| L2 #37 | `s02f04 #3` Car | 4034 | Đáy cũ `-1,975 m`, nền vành ngoài ước lượng `-2,509 m`, lệch `0,534 m` | Hạ nguyên hộp từ `z=-1,00` xuống `-1,53 m`, giữ `h=1,95 m`; cờ `E2` hết, cờ `E7` còn |
| L3 #38 | `s03f06 #1` Cyclist | 4062 | 21 điểm trong hộp chiếu vào bụi cây ở `cam08/cam09`; không thấy Cyclist tại vùng chiếu | Xóa hộp ma; sửa phân loại QC-033 của snapshot v1 từ `E7` sang `E6` |
| L3 #38 | `s03f35 #2` Bus | 4078 | 593 điểm trong hộp chiếu lên dải cây bụi ở `cam05/cam09`, không có Bus tại đó | Xóa hộp Bus ma |
| L4 #35 | `s04f28 #1` Cyclist | 3982 | 565 điểm LiDAR trong hộp chiếu lên SUV xám ở `cam01/cam07`; BEV cho thấy cụm điểm xe dài hơn khung Cyclist | Đổi thành Car, khung `4,20 × 1,90 × 1,80 m`, tâm `(-6,60; -12,80; -0,80)`, yaw `1,57 rad`, `occluded=1` vì xe đỏ che một phần; cờ `E1` hết |
| L4 #35 | `s05f24 #4` Truck | 3995 | 296 điểm chiếu lên vùng bụi cây và ô tô con; khung dài `9,43 m`, cao `2,89 m` không khớp xe con | Xóa hộp Truck sai vật và sai hình học |
| L4 #35 | `s05f24` Car mới | 4092 | Ô tô con thấy ở `cam05/cam09`; vùng hộp mới có 81 điểm LiDAR, đáy `-1,65 m`, kích thước `4,50 × 1,85 × 1,70 m` | Tạo Shape Car mới tại `(21,35; 33,50; -0,80)`, yaw `1,53 rad`; qua cổng `checks.py` nhưng cần xác nhận hình học bằng Gold |

Các ảnh camera/BEV chỉ được xem trên máy local và không đưa vào fork Public. Hộp Car mới được dựng riêng theo cụm điểm và hai camera, không đổi lớp trên khung Truck dài `9,43 m` cũ. Việc xóa L1 và L4 cùng hình học Car mới vẫn cần kiểm lại trên view 3D và đối chiếu Gold trước khi khóa bản rework.

## Cờ còn lại sau khi chạy `checks.py`

| Phần việc | Số hộp | Cờ | Trạng thái |
| --- | ---: | --- | --- |
| L1 | 29 | 0 | Cần quét E5 trên frame, nhất là `s01f30` |
| L2 | 30 | 1 trên `s02f04`, CVAT #4034: `E7/R_CENTER_OFFSET` | Đáy đã sửa theo nền ước lượng. Chỉ 55 điểm còn trong hộp sau khi hạ; vùng chiếu hợp lệ ở `cam06` bị xe thân kín gần camera che, các camera khác không nhìn thấy. Chưa đủ căn cứ dời tâm hay đổi lớp theo bảng Gold lịch sử |
| L3 | 28 | 1 trên `s03f54`, CVAT #4088: `E7/R_CENTER_OFFSET` | **Ngoại lệ đã phân xử:** `cam05/cam06` cho thấy khung ôm thân Bus sau dải cây; điểm LiDAR trong hộp gồm nhiều điểm cây phía trước, khiến trung điểm bao điểm lệch `0,466 m`. Giữ hình học |
| L4 | 30 | 1 trên `s04f28`, CVAT #3982: `E7/R_CENTER_OFFSET` | **Ngoại lệ đã phân xử:** hộp đã đổi thành Car SUV, chứa 719 điểm; phần xe quan sát được lệch một phía do xe đỏ phía trước che, làm trung điểm bao điểm lệch khoảng `0,48 m`. Giữ khung dựng theo cụm xe và camera; cần đối chiếu Gold để xác nhận sai số hình học cuối cùng |

Tổng `117` hộp, `3` cờ script trên `3` hộp: `2` cờ đã phân xử là ngoại lệ do che khuất, `1` cờ vẫn cần xác minh. Cờ script không thay cho kết quả QC5. Mẫu `qc5.csv` và chữ ký Rework trong `decision.md` thuộc **snapshot v1 120 hộp**; không dùng `4/64` hay Gold lịch sử làm điểm của snapshot rework. Để ký Release cho bản này phải hoàn tất phân xử, quét E5, lấy mẫu QC5 mới đủ hạn ngạch và đối chiếu Gold cùng phiên bản.
