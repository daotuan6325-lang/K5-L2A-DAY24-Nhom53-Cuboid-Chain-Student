# Guideline v0 · Nhóm 53 (`K5-L2A-DAY24-Nhom53`)

**Phạm vi:** Gán nhãn 3D LiDAR cuboid dạng **Shape** (không gán track) trong bán kính ngang `≤ 50 m` tính theo tâm hộp `(x, y)` từ gốc cảm biến. Hệ tọa độ VF: `+x` sang trái, `+y` ra sau, `+z` hướng lên; `yaw` tính từ `+x` ngược chiều kim đồng hồ (rad).

## 1. Năm lớp cố định & Dải kích thước chuẩn (Bảng 4.3, dung sai ±15%)

| Lớp | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) | Ghi chú nhận diện nhanh |
| --- | --- | --- | --- | --- |
| `Car` | 3.8 – 5.3 | 1.7 – 2.1 | 1.4 – 2.1 | Sedan, SUV, hatchback, MPV cá nhân |
| `Truck` | 2.0 – 16.0 | 1.5 – 2.6 | 0.8 – 4.1 | Xe tải thùng, xe bán tải có thùng hở, xe van chở hàng |
| `Bus` | 10.0 – 18.5 | 2.5 – 3.1 | 3.0 – 3.5 | Xe buýt nội đô, xe khách lớn thân dài hình hộp |
| `Cyclist` | 1.6 – 3.5 | 0.5 – 1.5 | 1.4 – 2.0 | Người đang ngồi/điều khiển xe đạp hoặc xe máy (1 hộp gộp) |
| `Pedestrian` | 0.3 – 0.9 | 0.3 – 0.9 | 0.9 – 1.95 | Người đi bộ, người đứng/dắt xe không ngồi trên yên |

## 2. Quy tắc đo được (Rule ID)

- **[R-N53-01] Hướng đầu xe (Yaw):** Mũi tên cuboid hướng về phía đầu xe/hướng di chuyển. Đối chiếu camera trước/sau (đèn pha = đầu, đèn hậu = đuôi) với xe đỗ. Sai số góc chấp nhận `≤ 30°`; lệch `30°–90°` là `E1` mức chính; lệch `> 90°` (ngược đầu) là `E1` mức nặng.
- **[R-N53-02] Đáy hộp chạm mặt đường:** Đáy hộp `z_bottom = z - h/2` phải bám sát hàng điểm mặt đường xung quanh (vùng vành ngoài 4 m, phân vị 5%). Độ lệch `|z_bottom - z_ground| ≤ 0.30 m`. Vượt ngưỡng ghi `E2` (mức chính). Khi chỉnh, hạ cả hộp ở view Side để giữ nguyên `h`.
- **[R-N53-03] Kích thước & Tâm hộp:** Ba chiều `l, w, h` nằm trong dải Bảng 4.3 ±15% và lệch không quá 15% so với cụm điểm thật (`E3`, mức chính). Tâm hộp khớp cụm điểm, không lệch quá `0.30 m` hoặc `BEV-IoU ≥ 0.70` so với vật thật (`E7`, mức chính).
- **[R-N53-04] Thưa điểm & Vật che khuất:** Chỉ giữ cuboid khi cụm điểm có `≥ 5` điểm LiDAR hoặc thấy rõ hình khối trên camera trong phạm vi `50 m`. Bật `occluded = 1` khi `≥ 20%` thân vật bị che khuất bởi vật khác (sai bật/tắt ghi `E8`, mức nhẹ). Hộp `< 5` điểm trùng nền/tường/cây không có vật thật phải xóa (`E6`, mức chính).
- **[R-N53-05] Ranh giới phân lớp Car / Truck / Bus & Pedestrian / Cyclist:** Xe bán tải (pickup) và xe van chở hàng gán `Truck`; xe con thân kín 4–7 chỗ gán `Car`. Người dắt xe đạp/xe máy (chân chạm đất, không ngồi yên) gán `Pedestrian`, chỉ gán `Cyclist` khi đang ngồi điều khiển. Nhầm `Pedestrian ↔ Cyclist` là `E4` mức nặng; nhầm giữa `Car/Truck/Bus` là `E4` mức chính.
- **[R-N53-06] Không bỏ sót vật (E5) & Không chồng hộp:** Mọi vật thuộc 5 lớp trong `≤ 50 m` có đủ điểm (`≥ 5`) hoặc rõ trên camera phải có hộp. Bỏ sót ở `≤ 30 m` là `E5` mức nặng; `30–50 m` là `E5` mức chính. Hai hộp khác nhau không được chồng lấn `BEV-IoU > 0.30` (hộp trùng tính là `E6`).

## 3. Bảng mã lỗi chuẩn (E1–E8)

| Mã | Tên lỗi | Tiêu chí nhận diện | Mức mặc định |
| --- | --- | --- | --- |
| `E1` | Sai hướng | Lệch `> 90°` = ngược đầu (`nang`); lệch `30°–90°` (`chinh`) | `nang` / `chinh` |
| `E2` | Sai đáy z | `|z_bottom - z_ground| > 0.30 m` | `chinh` |
| `E3` | Sai kích thước | `l, w, h` lệch `> 15%` hoặc ngoài dải Bảng 4.3 ±15% | `chinh` |
| `E4` | Sai lớp | `Pedestrian ↔ Cyclist` (`nang`); `Car/Truck/Bus` (`chinh`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Bỏ sót vật đủ điều kiện: `≤ 30 m` (`nang`); `30–50 m` (`chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma / trùng | `< 5` điểm không có vật thật, hoặc chồng `BEV-IoU > 0.30` | `chinh` |
| `E7` | Lệch tâm | Tâm lệch `> 0.30 m` (so Gold: `0.50 ≤ BEV-IoU < 0.70`) | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt sai so với ngưỡng che khuất 20% | `nhe` |
