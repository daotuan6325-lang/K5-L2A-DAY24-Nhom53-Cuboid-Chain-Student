# Hồ sơ phiên làm việc · Day 24

- **Mã nhóm:** `Nhom53`
- **Lớp:** `K5-L2A`
- **Ngày thực hành:** `2026-12-10`
- **SEED:** `2026053`
- **Nguồn dữ liệu:** `Data-VF.zip` (5 sequence × 60 frame LiDAR `.bin`, chọn 24 frame cho 4 phần việc)
- **SHA256 danh sách frame (`local/frames.txt`):** `d9afd6a889326c0b567923a4d91d3dbae69b5b1b59b35da567f0946968885abf`
- **Cấu hình pre-label chung:** PointPillars Day 14 (`best_config.json`, ngưỡng score `0.35`, phạm vi `≤ 50 m`)

**Lưu ý về task ID:** Bảng vai trò bên dưới ghi ID task của hồ sơ lịch sử. Trên CVAT local hiện tại không tìm thấy #101–104; ngày 2026-12-10 đã tái tạo bốn task từ Data-VF và snapshot v1 với ID `L1 #36`, `L2 #37`, `L3 #38`, `L4 #35`. Dấu vết tái tạo và snapshot sau sửa nằm trong `rework_review.md`; không coi ID mới là bằng chứng của phiên làm việc lịch sử.

## Thành viên và vai phụ trách cố định

| STT | Họ và tên | MSSV | Bí danh | Vai phụ trách cố định | Task CVAT (mã phần việc) |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | Nguyễn Thanh Thản | `2A202603202` | `Than` | Guideline owner | `DAY24-NHOM53-L1` (Task #101) |
| 2 | Phan Thanh Hào | `2A202603165` | `Hao` | Script lead & Điều phối | `DAY24-NHOM53-L2` (Task #102) |
| 3 | Đào Quang Tuấn | `2A202603194` | `Tuan` | Audit lead | `DAY24-NHOM53-L3` (Task #103) |
| 4 | Nguyễn Đại | `2A202603072` | `Dai` | QA lead | `DAY24-NHOM53-L4` (Task #104) |

## Lịch chuyền tay Vòng 1 (`ket-qua/schedule.csv`)

| Phần việc | 6 Frame được giao | Tác giả (`T`) | Người kiểm 1 (`K1`) | Người kiểm 2 (`K2`) |
| :-: | :--- | :---: | :---: | :---: |
| `L1` | `s01f05 s01f12 s01f20 s01f30 s01f42 s01f50` | `Than` | `Hao` | `Tuan` |
| `L2` | `s02f04 s02f14 s02f22 s02f33 s02f44 s02f52` | `Hao` | `Tuan` | `Dai` |
| `L3` | `s03f06 s03f15 s03f25 s03f35 s03f45 s03f54` | `Tuan` | `Dai` | `Than` |
| `L4` | `s04f08 s04f18 s04f28 s05f10 s05f24 s05f40` | `Dai` | `Than` | `Hao` |

## Thay đổi ở phút 145 · Đơn đổi yêu cầu & Lịch chuyền Vòng 2 (`ket-qua/schedule_r2.csv`)

- **Đơn đổi yêu cầu (Đơn A):** Tập trung siết sai số kích thước xuống `±5%` cho `Car/Truck/Bus` và `±10%` cho `Pedestrian/Cyclist` trong phạm vi `≤ 30 m` (vẫn duy trì theo dõi phạm vi `≤ 50 m` cho bộ snapshot khóa QC 5 và đối chiếu Gold).
- **Cập nhật lịch chuyền:** Chạy `python scripts/session.py local/frames.txt Than Hao Tuan Dai --round 2 --out ket-qua/schedule_r2.csv` — giữ nguyên tác giả (`T`) và 6 frame từng phần việc, **đổi chỗ `K1` và `K2`** để mỗi người kiểm bắt cặp tác giả mới và số lỗi bỏ lọt sau `K1` giữa vòng 1 và vòng 2 độc lập.

| Phần việc | 6 Frame được giao | Tác giả (`T`) | Người kiểm 1 (`K1`) | Người kiểm 2 (`K2`) |
| :-: | :--- | :---: | :---: | :---: |
| `L1` | `s01f05 s01f12 s01f20 s01f30 s01f42 s01f50` | `Than` | `Tuan` | `Hao` |
| `L2` | `s02f04 s02f14 s02f22 s02f33 s02f44 s02f52` | `Hao` | `Dai` | `Tuan` |
| `L3` | `s03f06 s03f15 s03f25 s03f35 s03f45 s03f54` | `Tuan` | `Than` | `Dai` |
| `L4` | `s04f08 s04f18 s04f28 s05f10 s05f24 s05f40` | `Dai` | `Hao` | `Than` |

## Frame bẫy / ca khó đánh dấu cho QC 5

6 frame khó trải đều 4 phần việc (có xe đỗ che khuất, vật dải `30–50 m`, mật độ điểm thay đổi):
`s01f20`, `s01f42` (`L1`); `s02f22`, `s02f44` (`L2`); `s03f25` (`L3`); `s05f24` (`L4`).
