# Báo cáo điểm yếu & Cải thiện v1 · Nhóm 53

- **Nguồn:** `ket-qua/audit_log_r2.csv` (`6` dòng lỗi: `4` ở lượt 2, `2` ở lượt 3; đối chiếu với `28` dòng ở `audit_log_r1.csv`) và `ket-qua/audit_report_r2.json`.
- **Thay đổi điều kiện Vòng 2:** Giữ nguyên tác giả và 6 frame mỗi phần việc (`30` hộp/phần việc, tổng `120` hộp toàn nhóm), **đổi chỗ `K1` và `K2`** theo `schedule_r2.csv`, áp dụng `guideline_v1.md` (`ĐX-01`, `ĐX-02`, `ĐX-03` đã duyệt + Đơn A) và chạy cổng QC `ket-qua/checks.py` trước khi chuyền.

## Bảng 1 · Mã lỗi × Tác giả Vòng 2 (`nguon_loi = T`)

| Tác giả · MSSV (Phần việc) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng Vòng 2 | Tổng Vòng 1 | Thay đổi |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Nguyễn Thanh Thản — `2A202603202` (`Than` · `L1`, 30 hộp) | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | **2** | 6 | `-66.7%` |
| Phan Thanh Hào — `2A202603165` (`Hao` · `L2`, 30 hộp) | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** | 7 | `-85.7%` |
| Đào Quang Tuấn — `2A202603194` (`Tuan` · `L3`, 30 hộp) | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 5 | `-80.0%` |
| Nguyễn Đại — `2A202603072` (`Dai` · `L4`, 30 hộp) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | **2** | 5 | `-60.0%` |
| **Tổng (`nguon_loi = T`)** | **1** | **1** | **1** | **0** | **0** | **0** | **1** | **2** | **6** | **23** | **`-73.9%`** |

## Bảng 2 · Lỗi bị bỏ lọt & gây thêm × Người kiểm K1 Vòng 2 (đã đổi cặp K1/K2)

| Người kiểm K1 Vòng 2 · MSSV (Phần kiểm mới) | Vai K1 Vòng 1 | Bỏ lọt Vòng 2 (`luot=3`) | Gây thêm (`nguon_loi=K1`) | So với Vòng 1 (Bỏ lọt / Gây thêm) |
| --- | --- | :-: | :-: | :-: |
| Đào Quang Tuấn — `2A202603194` (`Tuan` · kiểm `L1`) | Kiểm `L2` | **1** (`E8` nhẹ) | **0** | `1 → 1` / `0 → 0` |
| Nguyễn Đại — `2A202603072` (`Dai` · kiểm `L2`) | Kiểm `L3` | **0** | **0** | `1 → 0` / `1 → 0` |
| Nguyễn Thanh Thản — `2A202603202` (`Than` · kiểm `L3`) | Kiểm `L4` | **0** | **0** | `2 → 0` / `0 → 0` |
| Phan Thanh Hào — `2A202603165` (`Hao` · kiểm `L4`) | Kiểm `L1` | **1** (`E8` nhẹ) | **0** | `1 → 1` / `1 → 0` |
| **Tổng** | — | **2** (`E8` nhẹ) | **0** | **`5 → 2` / `2 → 0`** |

*(Lưu ý giải thích đổi vai: Vòng 2 đổi cặp `K1/K2` giúp số liệu bỏ lọt của `K1` độc lập với cặp tác giả vòng 1; đồng thời nhờ siết thao tác theo `ĐX-01..03`, lỗi `K1` gây thêm giảm từ `2` xuống `0`.)*

## Bảng 3 · Đánh giá mức đạt mục tiêu cải thiện cá nhân (theo Rubric)

Công thức theo `RUBRIC.md`: `Tỷ lệ đạt = clamp((Vòng 2 − Vòng 1) / (Mục tiêu − Vòng 1), 0, 1)`. Cùng định nghĩa, đơn vị và cơ sở so sánh: **số lỗi mục tiêu của tác giả trên 30 hộp (quy đổi lỗi / 10 hộp)**.

| Thành viên · MSSV | Điểm yếu & Hành động | Chỉ số Vòng 1 | Mục tiêu Vòng 2 | Kết quả Vòng 2 | Tỷ lệ đạt |
| --- | --- | :-: | :-: | :-: | :-: |
| **Nguyễn Thanh Thản — `2A202603202`** (`Than`) | `E2` — Hạ cả hộp ở Side + cổng `R_DAY` | `5` (`1.67`/10 hộp) | `1` (`0.33`/10 hộp) | **`1`** (`0.33`/10 hộp) | **`1.00`** (`100%`) |
| **Phan Thanh Hào — `2A202603165`** (`Hao`) | `E3` — Soi kích thước Bảng 4.3 + cổng `R_SIZE` | `5` (`1.67`/10 hộp) | `1` (`0.33`/10 hộp) | **`1`** (`0.33`/10 hộp) | **`1.00`** (`100%`) |
| **Đào Quang Tuấn — `2A202603194`** (`Tuan`) | `E1` — Soi đèn pha/hậu camera + cổng `R_YAW_PCA` | `5` (`1.67`/10 hộp) | `1` (`0.33`/10 hộp) | **`1`** (`0.33`/10 hộp) | **`1.00`** (`100%`) |
| **Nguyễn Đại — `2A202603072`** (`Dai`) | `E6+E7` — Căn tâm cụm điểm + cổng `R_CENTER_OFFSET`, `R_PTS` | `5` (`1.67`/10 hộp) | `1` (`0.33`/10 hộp) | **`1`** (`0.33`/10 hộp) | **`1.00`** (`100%`) |

- **Trung bình tỷ lệ đạt của 4 thành viên:** `(1.00 + 1.00 + 1.00 + 1.00) / 4 = 1.00` (**100%** theo bốn chỉ số đã chốt trước vòng 2 → dự kiến `7.0 / 7.0` điểm cải thiện quy trình; Coach xác nhận).

## 3 kết luận từ số liệu audit

1. **Số lỗi ghi trong audit giảm 78,6%:** Từ `28` dòng lỗi ở vòng 1 xuống còn `6` dòng ở vòng 2 (lỗi tác giả `T` ghi trong audit giảm từ `23` xuống `6`, tương đương `73,9%`; lỗi nặng ghi trong audit giảm từ `3` xuống `0`). Đây là hiệu quả quy trình theo nhật ký, không phải số lỗi thật đã được xác nhận trên toàn bộ snapshot v1.
2. **Cổng QC và quy tắc v1 giảm các lỗi được ghi trong audit:** Nhật ký vòng 2 có `0` dòng `E5`, `0` dòng `E6` và `0` dòng `nguon_loi = K1` (so với `1` `E5`, `4` `E6`, `2` `K1` ở vòng 1). Rà soát QC5 sau đó phát hiện thêm `QC-043` là `E6` trên snapshot v1; vì vậy không kết luận đã loại hết hộp ma.
3. **Hai lỗi K1 bỏ lọt đã ghi ở lượt K2 vòng 2 đều là `E8`:** Cả `2/2` dòng này là `occluded` mức nhẹ, script LiDAR không bắt được (`0/2`), nên cần kiểm mắt trên ảnh camera song song với cổng script. Đây chỉ là thống kê trong audit; QC5 đã xác nhận thêm lỗi chính `QC-017`, `QC-033`, `QC-043`, `QC-054` trên snapshot v1.

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp nhằm đánh giá hiệu quả hành động cải thiện, không dùng để xếp hạng thành viên.
