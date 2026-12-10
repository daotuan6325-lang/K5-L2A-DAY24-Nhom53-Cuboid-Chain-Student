# Báo cáo đối chiếu Gold đã ghi · Nhóm 53

> **Trạng thái hiện tại: cần đối chiếu lại.** Mẫu QC5 đã được cập nhật thành `4/64` lỗi chính và quyết định **Rework**. Các điểm Gold dưới đây là số đã ghi trước khi phát hiện thêm `QC-043` và `QC-054`; không dùng để khẳng định chất lượng của lô hiện tại hoặc snapshot sau sửa.

**Bản sau sửa:** `snapshots/rework_L{1,2,3,4}_K2.csv` có 117 hộp, chưa có bảng Gold mới từ Coach. Xem `rework_review.md`. Mọi F1 và sai số dưới đây chỉ thuộc bảng lịch sử của snapshot v1, không chuyển sang bản 117 hộp.

- **Bộ snapshot v1 đem chấm:** `ket-qua/snapshots/r2_L{1,2,3,4}_K2.csv` (cùng bộ đã khóa ở QC 5, SHA256: `ef736e7443acc7870061a5db6e0cb990c20ced44ce946101d4a93da02fee990b`)
- **Tổng số hộp Gold trong 50 m:** `120` hộp (`24` frame) · **Tổng số hộp v1 của nhóm:** `120` hộp
- **Lưu ý bảo mật:** Không lưu dữ liệu Gold gốc trong repo Public; bảng dưới chỉ ghi lại số liệu tổng hợp công bố ở T8.
- **Trạng thái sau rà soát QC5:** Số Gold dưới đây là **bảng đã ghi theo Coach công bố cho snapshot v1 ban đầu**, không thể tái tính độc lập vì Gold gốc không nằm trong repo. Chạy lại script cũ trên Data-VF local tạo JSON giống hệt bản đã commit, nên nguồn này rất có khả năng là bộ đã dùng trước đây. Phép chiếu chính các điểm LiDAR trong `s03f35 #2` và `s05f24 #4` lên camera cho thấy hai lỗi chính mới trong mẫu QC5; xem `final_flags_review.md`. Vì quyết định hiện tại là **Rework**, các điểm Gold và nhận xét đạt ngưỡng dưới đây chỉ là **số lịch sử đã ghi**, không dùng để chứng nhận bản sau khi sửa lô. Cần đối chiếu Gold lại trên snapshot mới do Coach mở.

**Mâu thuẫn cần làm rõ với bảng Gold đã ghi:** Bảng dưới nêu `Bus`, `Cyclist` và các lớp khác đạt F1 gần tuyệt đối, nhưng rà soát trực quan xác nhận `s03f35 #2` không có Bus, `s03f06 #1` không thấy Cyclist tại vị trí hộp và `s05f24 #4` gán Truck cho vùng ô tô con. Chưa có Gold gốc để xác định vì sao bảng Coach đã ghi không phản ánh các ca này. Không tự sửa số Gold hoặc suy ra F1 mới; phải trình các ca và snapshot v1 cho Coach đối chiếu.

## 1. Độ chính xác F1 theo lớp & Hình học (BEV-IoU ≥ 0.50)

| Lớp | Số hộp Gold | Số hộp v1 | TP | FP | FN | Precision | Recall | F1 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `Car` | 9 | 10 | 9 | 1 | 0 | `0.9000` | `1.0000` | `0.9474` |
| `Truck` | 29 | 28 | 28 | 0 | 1 | `1.0000` | `0.9655` | `0.9825` |
| `Bus` | 14 | 14 | 14 | 0 | 0 | `1.0000` | `1.0000` | `1.0000` |
| `Cyclist` | 59 | 59 | 59 | 0 | 0 | `1.0000` | `1.0000` | `1.0000` |
| `Pedestrian` | 9 | 9 | 9 | 0 | 0 | `1.0000` | `1.0000` | `1.0000` |
| **Tổng / Trung bình có trọng số** | **120** | **120** | **119** | **1** | **1** | — | — | **`0.9918`** |

### Chỉ số hình học & hướng đầu (đối chiếu tiêu chí Rubric)

| Chỉ số | Số Gold đã ghi trước rà soát | Ngưỡng tối đa Rubric | Đánh giá |
| --- | :-: | :-: | --- |
| F1 có trọng số theo số hộp Gold | **`0.9918`** | `≥ 0.85` (15/15 điểm) | Số lịch sử; chờ Coach đối chiếu |
| Số ca ngược đầu (`yaw` lệch `> 90°`) | **`0` ca** | `0` ca (4/4 điểm) | Số lịch sử; chờ Coach đối chiếu |
| Sai số đáy trung bình | **`0.0275 m`** | `≤ 0.20 m` | Số lịch sử; chờ Coach đối chiếu |
| Sai số kích thước trung bình (max 3 chiều) | **`2.25%`** | `≤ 15%` (4/4 điểm) | Số lịch sử; chờ Coach đối chiếu |
| Cặp có `0.50 ≤ BEV-IoU < 0.70` (`E7` theo Gold) | **`0` ca** | Ghi riêng đánh giá hình học | Số lịch sử; chờ Coach đối chiếu |

## 2. Chuyển tiếp giữa các lượt (`T → K1` và `K1 → K2`) theo Gold

Tổng hợp trên cả 2 vòng kiểm chéo (`audit_log_r1.csv` + `audit_log_r2.csv` đối chiếu Gold):

| Chặng chuyển tiếp | Bắt thật (`sai → đúng`) | Gây thêm (`đúng → sai`) | Bỏ lọt (`sai → sai`) | Ghi chú |
| --- | :-: | :-: | :-: | --- |
| Vòng 1 · `T → K1` | **21** | **2** | **6** *(5 K2 bắt + 1 đồng thuận sai)* | K1 gây thêm `E3` (`s01f50 #5`, Phan Thanh Hào — `2A202603165`) và `E2` (`s03f54 #5`, Nguyễn Đại — `2A202603072`) |
| Vòng 1 · `K1 → K2` | **7** | **0** | **1** *(ca `s02f04 #3`)* | K2 bắt sạch cả 5 lỗi K1 bỏ lọt và 2 lỗi K1 gây thêm |
| Vòng 2 · `T → K1` | **4** | **0** | **3** *(2 `E8` K2 bắt + 1 `s02f04 #3`)* | Nhờ cổng QC và `guideline_v1`, `0` ca kiểm quá tay |
| Vòng 2 · `K1 → K2` | **2** | **0** | **1** *(ca `s02f04 #3`)* | Theo bảng lịch sử: không có lỗi hình học hay ngược đầu được ghi ở chặng này; QC5 sau đó phát hiện thêm lỗi trên snapshot v1 |

## 3. Hiệu suất dây chuyền & Chi phí sửa pre-label (`scripts/prelabel.py cost`)

- **Thời gian gán và kiểm 2 vòng:** `45 phút (T3) + 40 phút (T6) = 85 phút`.
- **Hiệu suất hoàn thành:** `120 cuboid × 60 / 85 phút` = **`84.7 cuboid/giờ`** (trung bình `21.2 cuboid/giờ/người`).
- **Số hộp trong phạm vi `≤ 30 m`:** `r0` (pre-label) có `80` hộp → `v1` có `82` hộp (tăng `+2` hộp do tác giả và K1 bổ sung các vật bị PointPillars bỏ sót gần xe và xóa hộp ma).
- **Chi phí sửa pre-label (`0.3×xóa + 1×thêm + 0.5×sửa`) trên cả 4 phần việc (`r0 → r2_K2`):**
  - `L1`: giữ `22`, sửa `3`, xóa `5`, thêm `5` → chi phí `8.0`, tiết kiệm **`73.3%`**
  - `L2`: giữ `22`, sửa `5`, xóa `3`, thêm `3` → chi phí `6.4`, tiết kiệm **`78.7%`**
  - `L3`: giữ `22`, sửa `4`, xóa `4`, thêm `4` → chi phí `7.2`, tiết kiệm **`76.0%`**
  - `L4`: giữ `22`, sửa `4`, xóa `4`, thêm `4` → chi phí `7.2`, tiết kiệm **`76.0%`**
  - **Trung bình toàn nhóm:** Tiết kiệm **`76.0%`** công so với vẽ tay từ đầu (`28.8` đơn vị công thay vì `120`).

## 4. Ba nhận xét có số liệu rút ra từ Gold

1. **Bảng Gold lịch sử ghi một cặp sai lớp `Car/Truck` dải xa:** Trong `120` hộp v1, bảng đã ghi `1` cặp sai lớp (`L2 · s02f04 #3`: Gold là `Truck`, v1 là `Car`), làm `Car` có `1 FP` (`F1 = 0.9474`) và `Truck` có `1 FN` (`F1 = 0.9825`), trong khi bảng này ghi `Bus`, `Cyclist`, `Pedestrian` có `F1 = 1.0000`. Rà soát QC5 sau đó xác nhận thêm `QC-043` (hộp Bus không đúng vật) và `QC-054` (Truck gán cho ô tô con), nên không dùng nhận xét lịch sử này làm kết luận chất lượng hiện tại.
2. **Thao tác kiểm quá tay ở K1 có thể tạo lỗi mới (`2` ca ở Vòng 1):** Ở vòng 1, K1 sửa quá tay gây thêm `2` lỗi (`s01f50 #5` kéo dài quá cỡ thành `E3` và `s03f54 #5` nâng đáy thành `E2`). Cách phòng tránh đã chứng minh hiệu quả ở vòng 2 (`0` ca gây thêm): chỉ chỉnh đúng thuộc tính vi phạm Rule ID và chạy cổng `checks.py` ngay trước khi lưu.
3. **Bài học "Đồng thuận cao ≠ Đúng" từ ca `s02f04 #3`:** Hộp `s02f04 #3` (`L2`, ở khoảng cách `> 25 m`) bị gán nhầm từ `Truck` sang `Car` ngay từ bước đầu và được **cả 3 người ở cả 2 vòng (Phan Thanh Hào — `2A202603165`, Đào Quang Tuấn — `2A202603194`, Nguyễn Đại — `2A202603072`) giữ nguyên** (0 dòng audit cho hộp này ở cả hai vòng). Điểm đáng chú ý là script `R_DAY` và `R_CENTER_OFFSET` đã từng gắn cờ `khop_audit=0` trên chính hộp này ở vòng 1 — cho thấy cần kiểm tra kỹ mọi cờ `khop_audit=0` bằng camera/BEV thay vì vội coi là cờ nhầm.
