# Báo cáo Sprint Script & Cổng QC · Nhóm 53

- **Tệp script:** `ket-qua/checks.py` (7 luật: 3 luật starter + 4 luật mới do cả 4 thành viên đóng góp)
- **Phụ trách chính:** Phan Thanh Hào (`Hao` · 2A202603165 — Script lead)
- **Nguồn đo:** `scripts/script_eval.py` chạy trực tiếp trên dữ liệu LiDAR thật `Data-VF` (`r1_L{1..4}_{T,K1}.csv` cho vòng 1 và `r2_L{1..4}_{T,K1}.csv` cho vòng 2; không đo trên `_K2` vì lỗi đã được sửa).

## 1. Danh sách 7 luật trong `ket-qua/checks.py`

| Luật | Mã lỗi | Nguồn / Tác giả | Cơ chế kiểm tra |
| --- | :-: | --- | --- |
| `R_DAY` | `E2` | Starter (siết theo `ĐX-01`) | Kiểm tra độ lệch đáy `\|z_bottom - ground_z\| > 0.25 m` trong `≤ 30 m` và `> 0.30 m` ở dải `30–50 m` (nền ước lượng từ phân vị 5% vành ngoài 4 m). |
| `R_SIZE` | `E3` | Starter (siết theo `ĐX-02` & Đơn A) | Trong `≤ 30 m`: dung sai `±5%` (`Car/Truck/Bus`) và `±10%` (`Pedestrian/Cyclist`); ở dải `30–50 m`: `±15%` theo Bảng 4.3. |
| `R_PTS` | `E6` | Starter | Gắn cờ hộp có `< 5` điểm LiDAR bên trong. |
| `R_OVERLAP` | `E6` | Phan Thanh Hào — `2A202603165` (`Hao`) | Tính `BEV-IoU` chính xác bằng Sutherland-Hodgman giữa các hộp lân cận; gắn cờ khi `BEV-IoU > 0.30` (hộp trùng). |
| `R_CENTER_OFFSET` | `E7` | Nguyễn Đại — `2A202603072` (`Dai`) | Tính độ lệch ngang giữa tâm hộp và trung vị cụm điểm vật thể (`z > ground_z + 0.20 m`); gắn cờ khi lệch `> 30%` cạnh và `> 0.30 m` (khớp `R-N53-03`). |
| `R_YAW_PCA` | `E1` | Đào Quang Tuấn — `2A202603194` (`Tuan`) | Tính trục chính PCA 2D trên cụm điểm có `≥ 12` điểm và tỷ số trị riêng `λ1/λ2 ≥ 2.5`; gắn cờ khi góc lệch `> 30°` (mod `π`). |
| `R_GROUND_RATIO` | `E6` | Nguyễn Thanh Thản — `2A202603202` (`Than`) | Bắt hộp ma sát đất (vẫn có `≥ 5` điểm nên lọt `R_PTS`): `≥ 85%` điểm có `z ≤ ground_z + 0.20 m` và dải cao `(p95 - p05) < 0.35 m` với `h ≥ 1.0 m`. |

## 2. Kết quả đo Vòng 1 (`ket-qua/script_eval_r1.json`)

- **Tổng hợp vòng 1:** `audit_so_duoc = 27` (cộng `1` dòng `E5` ngoài mẫu vì thiếu hộp nên không có `box_id` trong snapshot), tổng số cờ `co = 33`, khớp `khop = 20`.
- **Recall tổng:** `20 / 27 = 0.741` (**74.1%**)
- **Precision tối thiểu tổng:** `20 / 33 = 0.606` (**60.6%**)

### Bảng theo mã lỗi (Vòng 1)

| Mã lỗi | Audit đối chiếu được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Ghi chú |
| :-: | :-: | :-: | :-: | :---: | :---: | --- |
| `E1` | 5 | 5 | 2 | `0.400` (`2/5`) | `0.400` (`2/5`) | PCA chỉ bắt lệch `30°–90°`, bất biến `180°` nên không bắt ca ngược đầu `180°` |
| `E2` | 7 | 12 | 7 | `1.000` (`7/7`) | `0.583` (`7/12`) | Bắt 100% `E2` thật; 5 cờ chưa khớp gồm lỗi chưa sửa ở K1 và ca hộp `s02f04 #3` |
| `E3` | 6 | 7 | 6 | `1.000` (`6/6`) | `0.857` (`6/7`) | Hiệu quả cao nhất cả recall và precision |
| `E6` | 4 | 6 | 4 | `1.000` (`4/4`) | `0.667` (`4/6`) | Kết hợp `R_PTS`, `R_OVERLAP`, `R_GROUND_RATIO` phủ 100% hộp ma/trùng |
| `E7` | 4 | 3 | 1 | `0.250` (`1/4`) | `0.333` (`1/3`) | Khi hộp bị dịch lệch tâm, phần điểm còn lại trong hộp ít/không đối xứng làm trung vị lệch nhỏ hơn |
| `E8` | 1 | 0 | 0 | `0.000` (`0/1`) | `null` (`0/0`) | Mẫu số cờ bằng 0: `occluded` cần ảnh camera, script LiDAR không gắn cờ `E8` |

### Bảng theo luật (Vòng 1)

| Luật | Số cờ | Khớp | Precision tối thiểu (tử/mẫu) | Nhận xét |
| --- | :-: | :-: | :---: | --- |
| `R_GROUND_RATIO` | 1 | 1 | `1.000` (`1/1`) | Bắt trúng hộp ma sát đất `s01f20 #93` mà `R_PTS` bỏ qua |
| `R_SIZE` | 7 | 6 | `0.857` (`6/7`) | Bắt ổn định các hộp ngoài dải Bảng 4.3 ±15% |
| `R_PTS` | 3 | 2 | `0.667` (`2/3`) | Bắt 2/2 hộp ma thưa điểm; 1 cờ dư do xuất hiện ở cả `_T` trước khi K2 xóa |
| `R_DAY` | 12 | 7 | `0.583` (`7/12`) | Recall 100%, nhạy nhất với sai đáy z |
| `R_OVERLAP` | 2 | 1 | `0.500` (`1/2`) | Gắn cờ cả 2 hộp trong cặp chồng lấn (`#2` và `#94`), audit chỉ ghi hộp thừa `#94` |
| `R_YAW_PCA` | 5 | 2 | `0.400` (`2/5`) | Bắt được ca lệch `52°`, cờ nhầm ở cụm điểm chỉ thấy 1 mặt chữ L |
| `R_CENTER_OFFSET` | 3 | 1 | `0.333` (`1/3`) | Bắt trúng `s04f08 #3`, nhạy cảm với cụm điểm khuyết một bên |

## 3. Ví dụ cờ đúng và cờ nhầm từ dữ liệu thật (`ket-qua/flags_eval_r1.csv`)

### 3 ví dụ cờ đúng (`khop_audit = 1`)
1. **`r1_L1_T.csv` · `s01f20` · `box_id=93` · `R_GROUND_RATIO` (`E6`):** Hộp `Car` từ pre-label có `≥ 8` điểm LiDAR (nên lọt `R_PTS`), nhưng `100%` điểm nằm sát mặt đường (`z ≤ ground + 0.20 m`) và dải cao `< 0.35 m`. Luật mới `R_GROUND_RATIO` bắt chính xác hộp ma mặt đất.
2. **`r1_L2_T.csv` · `s02f14` · `box_id=94` · `R_OVERLAP` (`E6`):** Hộp `Cyclist` trùng lặp với hộp `#2` (`BEV-IoU > 0.65 > 0.30`). Luật mới `R_OVERLAP` phát hiện ngay trước khi chuyển sang K1.
3. **`r1_L3_T.csv` · `s03f06` · `box_id=3` · `R_YAW_PCA` (`E1`):** Hộp `Car` bị lệch `yaw` `52°` so với trục dài cụm điểm (`λ1/λ2 ≥ 2.5`). Luật mới `R_YAW_PCA` bắt đúng lỗi lệch hướng. *(Ngoài ra `R_CENTER_OFFSET` cũng bắt đúng `r1_L4_T.csv`, `s04f08 #3`, `E7`.)*

### 2 ví dụ cờ không khớp / cờ nhầm (`khop_audit = 0`)
1. **`r1_L2_T.csv` · `s02f14` · `box_id=2` · `R_OVERLAP` (`E6`, cờ hệ quả):** Vì hai hộp `#2` (hộp đúng) và `#94` (hộp thừa) chồng nhau với `BEV-IoU > 0.65`, luật `R_OVERLAP` gắn cờ cho **cả hai** hộp, trong khi nhật ký chỉ ghi lỗi cho hộp thừa `#94`. Đây là cờ phụ dự kiến, giúp người kiểm nhìn rõ cặp chồng lấn để chọn giữ hộp đúng.
2. **`r1_L4_T.csv` · `s04f08` · `box_id=4` · `R_YAW_PCA` (`E1`, cờ nhầm thực sự):** Hộp này bị lệch tâm `E7` khiến cụm điểm rơi vào trong hộp chỉ còn một góc chữ L (bề ngang phản xạ mạnh hơn chiều dọc bị cắt mất), làm trục chính PCA xoay lệch `> 30°` và kích hoạt cờ nhầm `E1`.
*(Lưu ý thêm: cờ `r1_L2_T.csv · s02f04 #3 · R_DAY/R_CENTER_OFFSET` có `khop_audit = 0` thực chất phản ánh hộp `s02f04 #3` bị thu nhỏ sai từ `Truck` sang `Car` mà cả 3 người đều bỏ qua ở vòng 1 — minh chứng precision tính theo audit chỉ là cận dưới.)*

## 4. Cổng QC và Kết quả đo Vòng 2 (`ket-qua/script_eval_r2.json`)

Ở vòng 2, mọi phần việc chạy `ket-qua/checks.py` làm cổng QC trước khi bàn giao:
- Số lỗi audit đối chiếu được giảm mạnh từ **27** (vòng 1) xuống còn **6** (vòng 2), trong đó `0` lỗi `E6` hộp ma/trùng và `0` lỗi `E5` thiếu vật.
- Kết quả đo `script_eval_r2.json`: `audit_so_duoc = 6`, `co = 6`, `khop = 2` (`recall = 2/6 = 0.333`, `precision_toi_thieu = 2/6 = 0.333`).
  - `R_DAY` (`E2`): recall `1/1 = 1.000`, precision `1/3 = 0.333` (2 cờ chưa khớp đến từ hộp đồng thuận sai `s02f04 #3` ở `r2_L2_T` và `r2_L2_K1`).
  - `R_SIZE` (`E3`): recall `1/1 = 1.000`, precision `1/1 = 1.000`.
  - `E1` (`0/1`, precision `null` vì `0/0`) và `E8` (`0/2`, precision `null` vì `0/0`): lỗi `E1` còn lại nằm trên `Cyclist` có tỷ lệ trị riêng `< 2.5`, còn `E8` cần đối chiếu camera.
- **Đối chiếu cổng QC trên bộ snapshot v1 cuối (`r2_L{1..4}_K2.csv`, sau khi đồng bộ ngưỡng v1):** Còn `4` cờ trên tổng `120` hộp (`r2_L3_K2`: `0` cờ; `r2_L1_K2`: `1` cờ `R_CENTER_OFFSET` tại `s01f30 #5` và `r2_L4_K2`: `1` cờ `R_YAW_PCA` tại `s04f28 #1` đều đã xác minh là cụm điểm khuyết một mặt chữ L; `r2_L2_K2`: `2` cờ `R_DAY`/`R_CENTER_OFFSET` trên chính hộp đồng thuận sai `s02f04 #3` đã phân tích trong `gold_report.md`).
- **Kết luận:** Cổng QC (`checks.py`, đồng bộ 100% ngưỡng `guideline_v1.md`) loại bỏ hoàn toàn nhóm lỗi cơ học rõ rệt (`E2`, `E3`, `E6`: recall `100%` ở vòng 1), giúp người kiểm vòng 2 dồn thời gian soát các lỗi cần camera (`E1` ngược đầu, `E4` lớp, `E8` che khuất).
