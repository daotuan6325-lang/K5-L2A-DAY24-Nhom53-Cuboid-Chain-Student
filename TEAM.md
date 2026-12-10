# TEAM · Day 24

- Mã nhóm: Nhom53
- Lớp: K5-L2A

Danh sách thành viên (4 người):
1. Nguyễn Thanh Thản — MSSV: `2A202603202` — Bí danh: `Than`
2. Phan Thanh Hào — MSSV: `2A202603165` — Bí danh: `Hao`
3. Đào Quang Tuấn — MSSV: `2A202603194` — Bí danh: `Tuan`
4. Nguyễn Đại — MSSV: `2A202603072` — Bí danh: `Dai`

Dùng bí danh thống nhất giữa lịch chuyền (`schedule.csv`, `schedule_r2.csv`) và nhật ký kiểm (`audit_log_r1.csv`, `audit_log_r2.csv`). T là tác giả, K1 và K2 là hai người kiểm khác nhau.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | Than | Hao | Tuan | Tuan | Hao |
| L2 | Hao | Tuan | Dai | Dai | Tuan |
| L3 | Tuan | Dai | Than | Than | Dai |
| L4 | Dai | Than | Hao | Hao | Than |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi (Guideline owner) | Nguyễn Thanh Thản (`Than` · 2A202603202) |
| Sprint script & Điều phối (Script lead) | Phan Thanh Hào (`Hao` · 2A202603165) |
| Gom audit và snapshot (Audit lead) | Đào Quang Tuấn (`Tuan` · 2A202603194) |
| Nghiệm thu QC 5 & Gold (QA lead) | Nguyễn Đại (`Dai` · 2A202603072) |

Tóm tắt hành động cải thiện cá nhân từ vòng 1 sang vòng 2 (chi tiết số liệu xem `ket-qua/member_report_v0.md` và `ket-qua/member_report_v1.md`):
- **Than (`2A202603202`)**: Đã soạn `guideline_v0.md`, `cr_form.csv`, `guideline_v1.md` và gán/kiểm L1, L3, L4; vòng 2 siết kiểm đáy z ở view bên (giảm E2).
- **Hao (`2A202603165`)**: Đã điều phối lịch chuyền, xây dựng `checks.py` (7 luật) và `script_report.md`; vòng 2 kiểm tra kích thước 3 chiều theo Bảng 4.3 trước khi lưu (giảm E3).
- **Tuan (`2A202603194`)**: Đã gom `audit_log_r1.csv`, chạy `audit_report.py` và lập `member_report_v0.md`; vòng 2 đối chiếu ảnh camera kiểm tra đầu/đuôi xe trước khi xác nhận yaw (giảm E1).
- **Dai (`2A202603072`)**: Đã phụ trách QC 5, quét E5 theo frame và đối chiếu Gold; vòng 2 kiểm tra số điểm LiDAR và mật độ cụm ở dải 30–50 m để loại hộp ma và hộp lệch tâm (giảm E6/E7).
