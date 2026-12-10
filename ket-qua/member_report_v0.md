# Báo cáo điểm yếu v0 · Nhóm 53

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`28` dòng lỗi đã xác minh, trong đó `21` dòng ở lượt 2 và `7` dòng ở lượt 3) và `ket-qua/audit_report_r1.json`.
- **Phạm vi đo Vòng 1:** 4 phần việc (`L1–L4`), 24 frame, `30` cuboid mỗi phần việc (`120` cuboid toàn nhóm ở bản v0).

## Bảng 1 · Mã lỗi × Tác giả (`nguon_loi = T`)

| Tác giả · MSSV (Phần việc) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi T | Số lỗi trên 10 hộp |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Nguyễn Thanh Thản — `2A202603202` (`Than` · `L1`, 30 hộp) | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 1 | **6** | `2.00` |
| Phan Thanh Hào — `2A202603165` (`Hao` · `L2`, 30 hộp) | 0 | 0 | 5 | 0 | 1 | 1 | 0 | 0 | **7** | `2.33` |
| Đào Quang Tuấn — `2A202603194` (`Tuan` · `L3`, 30 hộp) | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **5** | `1.67` |
| Nguyễn Đại — `2A202603072` (`Dai` · `L4`, 30 hộp) | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 0 | **5** | `1.67` |
| **Tổng (`nguon_loi = T`)** | **5** | **5** | **5** | **0** | **1** | **2** | **4** | **1** | **23** | `1.92` |

*(Ngoài 23 lỗi `nguon_loi = T`, nhật ký vòng 1 còn ghi nhận 3 lỗi `nguon_loi = PL` chưa được tác giả/K1 sửa và 2 lỗi `nguon_loi = K1` do kiểm quá tay.)*

## Bảng 2 · Lỗi bị bỏ lọt & gây thêm × Người kiểm K1 (Vòng 1)

| Người kiểm K1 · MSSV (Phần kiểm) | E1 | E2 | E3 | E6 | E7 | Tổng bỏ lọt (`luot=3`, `T/PL`) | Gây thêm (`nguon_loi=K1`) |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Phan Thanh Hào — `2A202603165` (`Hao` · kiểm `L1`) | 0 | 1 | 0 | 0 | 0 | **1** | **1** (`E3` tại `s01f50 #5`) |
| Đào Quang Tuấn — `2A202603194` (`Tuan` · kiểm `L2`) | 0 | 0 | 1 | 0 | 0 | **1** | **0** |
| Nguyễn Đại — `2A202603072` (`Dai` · kiểm `L3`) | 1 | 0 | 0 | 0 | 0 | **1** | **1** (`E2` tại `s03f54 #5`) |
| Nguyễn Thanh Thản — `2A202603202` (`Than` · kiểm `L4`) | 0 | 0 | 0 | 1 | 1 | **2** | **0** |
| **Tổng** | **1** | **1** | **1** | **1** | **1** | **5** | **2** |

## Mỗi người một điểm yếu, một hành động và mục tiêu Vòng 2

Cơ sở so sánh thống nhất giữa Vòng 1 và Vòng 2: **số lỗi mục tiêu của tác giả trên 30 hộp (tương đương số lỗi / 10 hộp)** đo từ `audit_log_r1.csv` và `audit_log_r2.csv` (`nguon_loi = T`).

| Thành viên | Điểm yếu có số liệu (Vòng 1) | Hành động đo được ở Vòng 2 | Chỉ số Vòng 1 | Mục tiêu Vòng 2 |
| --- | --- | --- | :-: | :-: |
| **Nguyễn Thanh Thản — `2A202603202`** (`Than`) | `E2` chiếm `5/6` lỗi tác giả ở `L1` (`1.67` lỗi/10 hộp) | Hạ cả hộp ở view Side bám sát hàng điểm mặt đường và chạy cổng `R_DAY` trước khi lưu mọi hộp | `5` lỗi `E2` (`1.67`/10 hộp) | `≤ 1` lỗi `E2` (`0.33`/10 hộp) |
| **Phan Thanh Hào — `2A202603165`** (`Hao`) | `E3` chiếm `5/7` lỗi tác giả ở `L2` (`1.67` lỗi/10 hộp) | Đối chiếu kích thước `l, w, h` theo Bảng 4.3 (Đơn A) ở view Front/Side và chạy cổng `R_SIZE` trước khi chuyền | `5` lỗi `E3` (`1.67`/10 hộp) | `≤ 1` lỗi `E3` (`0.33`/10 hộp) |
| **Đào Quang Tuấn — `2A202603194`** (`Tuan`) | `E1` chiếm `5/5` lỗi tác giả ở `L3` (`1.67` lỗi/10 hộp, gồm 2 ca ngược đầu nặng) | Soi đèn pha/đèn hậu trên ảnh camera cho mọi xe đỗ và chạy cổng `R_YAW_PCA` trước khi lưu | `5` lỗi `E1` (`1.67`/10 hộp) | `≤ 1` lỗi `E1` (`0.33`/10 hộp) |
| **Nguyễn Đại — `2A202603072`** (`Dai`) | `E6 + E7` chiếm `5/5` lỗi tác giả ở `L4` (`1.67` lỗi/10 hộp: 4 `E7` + 1 `E6`) | Căn tâm hộp trùng trung vị cụm điểm ở view Top và chạy cổng `R_CENTER_OFFSET`, `R_PTS` trước khi chuyền | `5` lỗi `E6+E7` (`1.67`/10 hộp) | `≤ 1` lỗi `E6+E7` (`0.33`/10 hộp) |

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc đã gửi (`ket-qua/cr_form.csv`)

| Mã lỗi | Số lần (Vòng 1) | Quy tắc liên quan | Mã đề xuất đổi quy tắc | Trạng thái |
| :-: | :-: | :-: | :-: | :-: |
| `E2` | 7 (`5 T + 1 PL + 1 K1`) | `R-N53-02` | `ĐX-01` | `da_duyet` |
| `E3` | 6 (`5 T + 1 K1`) | `R-N53-03` | `ĐX-02` | `da_duyet` |
| `E1` | 5 (`5 T`) | `R-N53-01` | `ĐX-03` | `da_duyet` |
| `E4` (vùng ranh giới) | Tiềm ẩn dải `> 25 m` | `R-N53-05` | `ĐX-04` | `cho_duyet` |

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình và chất lượng nhãn ở vòng 2, **không dùng để xếp hạng thành viên**.
