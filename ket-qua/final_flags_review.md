# Rà soát cờ trên snapshot v1 sau K2 · Nhóm 53

> Bảng dưới ghi kết quả trên **snapshot v1 đã khóa**. Sau đó đã tái tạo task CVAT, xóa bốn hộp và xuất bản rework riêng; trạng thái mới và các ca còn mở nằm trong `rework_review.md`. Không đọc cột “Chờ QA” dưới đây như trạng thái của bản rework.

> Rà soát tiếp sau khi tái tạo task: `QC-033` (`s03f06 #1`) được phân loại lại từ `E7` sang `E6` hộp ma sau khi chiếu 21 điểm trong hộp lên bụi cây ở `cam08/cam09`; không thấy Cyclist tại đó. Tổng lỗi chính của mẫu v1 vẫn là `4/64`. CVAT rework đã xóa hộp này; ảnh đối chiếu chỉ lưu local.

Chạy `ket-qua/checks.py` trên bốn snapshot `r2_L{1..4}_K2.csv` với Data-VF local sau khi cập nhật luật v1: **7 cờ trên 6 hộp**. Các số đo dưới đây do script tính lại; hình BEV/Side và ảnh camera chỉ được xem trên máy local, không đưa vào fork Public theo `RULES.md`. Sau rà soát sâu, hai hộp trong mẫu QC5 được xác nhận lỗi chính và đã cập nhật `qc5.csv`; các cờ còn lại chưa được coi là lỗi thật chỉ vì script báo.

| Phần việc · frame · hộp | Trong mẫu QC5 | Cờ và số đo | Bằng chứng cần đối chiếu | Trạng thái |
| --- | --- | --- | --- | --- |
| L1 · `s01f30 #5` · Cyclist | `QC-001` đang ghi đúng | `E7`; 23 điểm trong hộp, trung vị dọc lệch `0,524 m` nhưng trung điểm bao điểm chỉ lệch `0,135 m` | Cụm điểm thưa; kiểm camera `cam05/cam09` và các view LiDAR để phân biệt người đi xe với nền/xe bị che | Chờ QA |
| L2 · `s02f04 #3` · Car | `QC-017` đã ghi `E4` chính | `E2` và `E7`; đáy hộp `-1,972 m`, nền ước lượng `-2,509 m`, lệch `0,537 m`; trung vị dọc lệch `1,898 m` | Xác minh mặt đường sát vật trên Side và lớp trên camera `cam06`; ca này đã có một lỗi chính, nên chỉ tăng số hộp lỗi chính nếu mức mới nặng hơn | Chờ QA |
| L3 · `s03f35 #2` · Bus | `QC-043` đã sửa thành lỗi chính | Cờ `E7`; 593 điểm trong hộp (576 trên nền), điểm phủ `84,3% × 80,3%`, trung điểm bao điểm lệch `0,457 m` | Chiếu chính 593 điểm lên `cam05/cam09`: điểm nằm trên dải cây bụi, không có Bus tại vị trí hộp. Ghi `E6` hộp ma/nhãn sai (`R-N53-04`) vào QC5 | **Đã xác nhận E6; Rework** |
| L3 · `s03f54 #2` · Bus | `QC-039` đang ghi đúng | `E7`; 1.285 điểm trên nền, điểm phủ `80,3% × 83,2%`, trung điểm bao điểm lệch `0,466 m` | Kiểm đường bao xe ở Top/Side và camera `cam06`; cờ có thể chịu ảnh hưởng của che khuất | Chờ QA |
| L4 · `s04f28 #1` · Cyclist | Ngoài 64 hộp mẫu | `E1 / R_YAW_PCA`; đáy sát nền (`0,018 m`) | Xác minh hướng đầu trên camera `cam01/cam03/cam07`; trục PCA không phân biệt được góc đảo `180°` | Chờ QA |
| L4 · `s05f24 #4` · Truck | `QC-054` đã sửa thành lỗi chính | Cờ `E7`; 296 điểm trong hộp (278 trên nền), điểm phủ `81,3% × 80,4%`, trung điểm bao điểm lệch `0,702 m` | Chiếu chính 296 điểm lên `cam05/cam09`: điểm nằm trên ô tô con, không phải Truck. Ghi `E4` sai lớp (`R-N53-05`) vào QC5 | **Đã xác nhận E4; Rework** |

**Tác động đến quyết định:** 5/6 hộp nằm trong mẫu QC5. Hai hộp mới xác nhận lỗi chính làm mẫu tăng từ `2/64` lên **`4/64 = 6,25%`**, vượt ngưỡng `5%`; theo `docs/qc5.html`, quyết định hiện tại là **Rework**. `QC-001`, `QC-017`, `QC-039` và hộp ngoài mẫu `s04f28 #1` vẫn cần kiểm tiếp, nhưng không thể hạ tỷ lệ đã xác nhận xuống dưới ngưỡng.

## Đối chiếu camera và nguồn dữ liệu

Để kiểm cách ghép camera/LiDAR, các góc cuboid **và chính các điểm LiDAR nằm trong hộp** được chiếu từ tọa độ LiDAR sang ảnh theo `calib.json` của từng sequence và đúng chỉ số frame. Trong `s03f35`, một hộp `Cyclist` khác chiếu trúng xe máy ở `cam07/cam08`; trong `s04f28`, hộp Cyclist khác cũng trùng xe máy ở `cam08/cam09`. Đây là kiểm tra chéo cho phép chiếu. Ngoài ra, chạy lại `checks.py` bản đã commit trước khi sửa trên Data-VF local tạo ra JSON đánh giá **giống hệt** bản đã commit ở cả hai vòng; vì thế Data-VF hiện tại rất có khả năng là đúng bộ từng dùng để đo script.

- `s01f30 #5` (`Cyclist`) chiếu vào vùng cây bụi ở `cam05/cam09`; ảnh không cho thấy rõ người đi xe tại vị trí đó.
- `s03f35 #2` (`Bus`): chính 593 điểm trong hộp chiếu vào dải cây bụi ở `cam05/cam09`, không có Bus tại vị trí đó; đã ghi `E6` trong QC5.
- `s03f54 #2` (`Bus`) chiếu lên vùng cây bụi ở `cam06`; một xe buýt có thể thấy ở phía khác của ảnh, nhưng không thể xác nhận thuộc hộp này từ ảnh 2D.
- `s04f28 #1` (`Cyclist`) chiếu chồng lên vùng ô tô ở `cam01/cam03/cam07`; có thể bị che, cần xem chiều sâu và các view trong CVAT.
- `s05f24 #4` (`Truck`): chính 296 điểm trong hộp chiếu lên ô tô con ở `cam05/cam09`; đã ghi `E4` trong QC5.

Hai lỗi đã xác nhận đủ để quyết định **Rework**. Không tự sửa snapshot v1 đã khóa: phải sửa trên task CVAT, xuất snapshot mới rồi chạy lại QC5 và Gold cùng phiên bản. Số Gold trong báo cáo cũ không được áp dụng như kết quả của bản sau sửa.
