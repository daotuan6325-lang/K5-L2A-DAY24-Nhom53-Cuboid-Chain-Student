# Quyết định nghiệm thu lô · Phiếu QC 5 · Nhóm 53

> **KẾT LUẬN RÀ SOÁT HIỆN TẠI: REWORK (SỬA LÔ, KIỂM LẠI).** Mẫu có `4/64` hộp lỗi chính (`6,25%`), vượt ngưỡng `5%` của Phiếu QC 5. Quyết định Release ký ban đầu không còn áp dụng cho bộ snapshot đang rà soát.

## 1. Phạm vi và phiên bản

- **Lô:** `LOT-DAY24-NHOM53` · `K5-L2A` · 24 frame, 4 phần việc (`L1–L4`).
- **Task ghi trong hồ sơ gốc:** `DAY24-NHOM53-L1` (#101), `L2` (#102), `L3` (#103), `L4` (#104). Các ID này không tồn tại trên CVAT local hiện mở; task tái tạo có ID khác, ghi ở mục 7.
- **SHA256 danh sách frame:** `d9afd6a889326c0b567923a4d91d3dbae69b5b1b59b35da567f0946968885abf`.
- **Bộ snapshot v1 dùng QC:** `ket-qua/snapshots/r2_L{1,2,3,4}_K2.csv`, 120 cuboid trong `≤ 50 m`; SHA256 ghép tên tệp và nội dung: `ef736e7443acc7870061a5db6e0cb990c20ced44ce946101d4a93da02fee990b`.
- **Quy tắc:** `guideline_v1.md`; chỉ `ĐX-01`, `ĐX-02`, `ĐX-03` đã duyệt. `ĐX-04` chưa áp dụng.
- **Nguồn kiểm lại:** Data-VF local. Chạy `checks.py` phiên bản trước khi sửa trên bộ dữ liệu này tái tạo **giống hệt** `script_eval_r1.json` và `script_eval_r2.json` đã commit trước đó; đây là bằng chứng mạnh rằng bộ Data-VF vừa chép đúng bộ dùng để đo script cũ. Gold gốc không có trong repo để tái tính.

## 2. Mẫu cuboid (`ket-qua/qc5.csv`)

- **Seed:** `2026053`. Đã lấy `64/120` hộp duy nhất, mỗi phần việc `16` hộp; `25` hộp thuộc 6 frame bẫy, `33` hộp `Truck/Bus`, `32` hộp ở dải `30–50 m`. Đạt các hạn ngạch QC5.
- **Lỗi nặng:** `0/64` đã xác minh.
- **Lỗi chính:** **`4/64 = 6,25%`**, gồm `QC-017` (`E4`), `QC-033` (`E6`), `QC-043` (`E6`) và `QC-054` (`E4`). Phân loại `QC-033` được sửa từ `E7` sang `E6` sau khi chiếu 21 điểm trong hộp lên bụi cây ở `cam08/cam09`, không thấy Cyclist tại đó; mức chính và tổng lỗi không đổi. Hai ca khác phát hiện nhờ phép chiếu là `QC-043` (`s03f35 #2`, nhãn Bus) với 593 điểm trên dải cây bụi, không có Bus; `QC-054` (`s05f24 #4`, nhãn Truck) với 296 điểm trên vùng ô tô con. Ghi chú chi tiết nằm trong `qc5.csv` và `final_flags_review.md`.
- **Lỗi nhẹ:** `0/64` đã xác minh.
- **Chờ phân xử thêm:** `3` hộp trong mẫu (`QC-001`, `QC-017`, `QC-039`) có cờ mới hoặc vật bị che; kết quả của chúng không thể hạ tỷ lệ `4/64` đã xác minh xuống dưới ngưỡng. Một hộp ngoài mẫu (`s04f28 #1`) cũng còn cờ `E1`.
- **Wilson 95% CI cho `4/64`:** khoảng `2,46%–15,00%`. Quyết định QC5 dùng tỷ lệ quan sát `6,25%`, không dùng cận khoảng tin cậy làm ngưỡng thay thế.

## 3. Quét frame tìm E5 (`ket-qua/qc5-frames.csv`)

Đã quét đủ `8/8` frame theo danh sách (ít nhất một frame mỗi phần việc); nhật ký hiện ghi `0` ca E5 đã xác minh. Kết quả quét này không làm thay đổi việc mẫu cuboid vượt ngưỡng lỗi chính.

## 4. Áp dụng luật quyết định QC5

1. Mẫu đủ `64 ≥ 60`, phần việc ít nhất `16 ≥ 10`, frame bẫy `25 ≥ 6`; không có lỗi nặng đã xác minh.
2. **`20 × 4 = 80 > 64`**, tương đương tỷ lệ lỗi chính `4/64 = 6,25% > 5%` ⇒ **Rework** theo `docs/qc5.html`.
3. Các ca chờ phân xử vẫn phải kiểm; chúng có thể làm số lỗi tăng thêm nhưng không thể đổi kết luận hiện tại thành Release.

**Việc tiếp theo:** Đã sửa một phần trên task CVAT tái tạo, thêm lại Car ở `s05f24` và xuất snapshot rework; xem mục 7. Cần phân xử các hộp còn mơ hồ, kiểm lại hình học Car mới, lấy mẫu QC5 mới và đối chiếu Gold trên đúng phiên bản đó. Không dùng các số Gold cũ như điểm xác minh cho bản đã sửa.

## 5. Dấu vết quyết định trước rà soát

QA lead Nguyễn Đại (`Dai` · 2A202603072) đã ghi quyết định **Release** dựa trên `2/64` lỗi chính khi đó; quyết định này được commit lúc `2026-12-10 10:58 (UTC+7)` (commit `02f15a7`). Bản gốc ghi giờ ký `17:20` theo mốc lịch lab, không phải giờ ký thực tế. Rà soát bổ sung phát hiện thêm hai hộp lỗi chính trong chính mẫu đã khóa, nên bản Release này được giữ làm lịch sử, **không phải kết luận hiện hành**. Kết luận Rework ở trên là kết quả kiểm lại từ dữ liệu local; xác nhận hiện hành được ghi ở mục 6.

## 6. Xác nhận kết luận Rework

- **QA lead:** Nguyễn Đại (`Dai` · 2A202603072).
- **Xác nhận:** **Rework — sửa lô, kiểm lại** theo kết quả QC5 `4/64` hộp lỗi chính (`6,25% > 5%`). Quyết định Release trước đó không còn hiệu lực đối với snapshot v1 đang rà soát.
- **Giờ ký xác nhận:** `2026-12-10 11:56:27 (UTC+7)`, ghi theo giờ thực lúc cập nhật mục này.

## 7. Bổ sung sau khi tái tạo task CVAT

Trên CVAT local đang chạy, bốn task mới là `L1 #36`, `L2 #37`, `L3 #38`, `L4 #35` (mỗi task 6 frame, 30 Shape cuboid khi nhập từ snapshot v1). Đây là **task tái tạo**, không phải bằng chứng các task #101–104 lịch sử vẫn tồn tại. Đã xóa bốn hộp không khớp vật thể quan sát được: `L1 s01f30 #5` (Cyclist trên bụi cây), `L3 s03f06 #1` (Cyclist trên bụi cây), `L3 s03f35 #2` (Bus trên bụi cây), `L4 s05f24 #4` (Truck có khung phủ bụi cây và ô tô con). Sau đó thêm hộp Car mới `L4 s05f24` (CVAT #4092) theo camera và LiDAR, hạ nguyên hộp `L2 s02f04` (CVAT #4034) để đáy chạm nền ước lượng, và sửa `L4 s04f28 #1` (CVAT #3982) từ Cyclist thành Car SUV với khung bao mới. Không ghi các thao tác này thành audit của vòng 2 đã khóa.

Snapshot mới `snapshots/rework_L{1,2,3,4}_K2.csv` có lần lượt `29, 30, 28, 30` hộp (`117` tổng); SHA256 ghép tên tệp và nội dung là `5f53cf5b040f15525b5cf6027aa283f370d85f79c4b72cfd75a9c38eea2147e1`. Chạy lại `checks.py` cho bản này cho `0, 1, 1, 1` cờ theo L1–L4. Trong ba cờ, Bus `s03f54` và Car `s04f28` đã phân xử là ngoại lệ do che khuất; cờ L2 còn cần xác minh. Nhật ký nằm trong `rework_flags_review.csv`, chi tiết ở `rework_review.md`.

**Trạng thái nghiệm thu:** Quyết định Rework ký ở mục 6 áp dụng cho snapshot v1. Bản rework chưa có mẫu QC5 mới, chưa đối chiếu Gold và còn ca cần phân xử; **chưa ký Release** cho bản này. Giờ ký ở mục 6 là dấu vết lịch sử, không được coi là giờ ký cho snapshot mới.
