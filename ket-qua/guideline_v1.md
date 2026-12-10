# Guideline v1 · Nhóm 53 (`K5-L2A-DAY24-Nhom53`)

**Hiệu lực:** Áp dụng từ Vòng 2 (phút 150) sau khi duyệt các đề xuất đổi quy tắc (`ket-qua/cr_form.csv`) và tiếp nhận **Đơn đổi yêu cầu A**. Chỉ các đề xuất trạng thái `da_duyet` (`ĐX-01`, `ĐX-02`, `ĐX-03`) được đưa vào bản này; `ĐX-04` đang `cho_duyet` nên giữ nguyên quy tắc v0 tương ứng (`R-N53-05`).

## 1. Quy tắc đo được cập nhật (v1)

- **[R-N53-01] Hướng đầu xe (Yaw) *(cập nhật theo ĐX-03)*:** Khi gán hoặc kiểm yaw cho `Car`, `Truck`, `Bus`, `Cyclist`, tác giả và K1 bắt buộc đối chiếu đèn pha/đèn hậu trên ảnh camera kết hợp chạy cổng `R_YAW_PCA` trước khi lưu. Tiêu chí đạt: `0` ca ngược đầu (`> 90°`) và độ lệch góc `≤ 30°`.
- **[R-N53-02] Đáy hộp chạm mặt đường *(cập nhật theo ĐX-01)*:** Khi căn đáy cuboid, bắt buộc hạ cả hộp ở view Side (không kéo riêng cạnh đáy) và chạy cổng `R_DAY` trước khi chuyền. Tiêu chí đạt: `|z_bottom - z_ground| ≤ 0.25 m` trong phạm vi `≤ 30 m` và `≤ 0.30 m` ở dải `30–50 m`.
- **[R-N53-03] Kích thước & Tâm hộp *(cập nhật theo ĐX-02 & Đơn A)*:** Trong phạm vi `≤ 30 m`, siết sai số kích thước so với vật thật xuống `±5%` đối với `Car`, `Truck`, `Bus` và `±10%` đối với `Pedestrian`, `Cyclist` (dải `30–50 m` giữ ngưỡng `±15%`); người kiểm đối chiếu LiDAR/camera. `R_SIZE` chỉ gắn cờ kích thước ngoài dải lớp Bảng 4.3 với biên tương ứng 5%/10%/15%, không xác nhận được sai số so với vật thật. `R_CENTER_OFFSET` là cờ nghi vấn: khi điểm phủ ≥80% hai trục hộp, luật kiểm độ lệch `> 0.30 m` giữa tâm hộp và trung điểm bao điểm quan sát được; khi điểm phủ thấp, luật chỉ báo lệch trung vị rất rõ (`> 30%` một cạnh hộp và `> 0.30 m`). Người kiểm phải xác nhận tâm thật trên các view, nhất là với vật bị che (`BEV-IoU ≥ 0.70` là tiêu chí hình học với vật thật, không do luật này đo trực tiếp).
- **[R-N53-04] Thưa điểm & Vật che khuất *(giữ v0 + cổng QC)*:** Giữ hộp khi có `≥ 5` điểm LiDAR hoặc thấy rõ trên camera trong `≤ 50 m`. Bật `occluded = 1` khi bị che `≥ 20%`. Bắt buộc chạy cổng `R_PTS` và `R_GROUND_RATIO` để loại 100% hộp ma trước khi chuyền.
- **[R-N53-05] Ranh giới phân lớp *(giữ nguyên v0 vì ĐX-04 đang `cho_duyet`)*:** Xe bán tải (pickup) và xe van chở hàng gán `Truck`; xe con thân kín 4–7 chỗ gán `Car`; người dắt xe không ngồi yên gán `Pedestrian`, ngồi điều khiển gán `Cyclist`.
- **[R-N53-06] Không bỏ sót vật (E5) & Không chồng hộp *(giữ v0 + cổng QC)*:** Không bỏ sót vật đủ điều kiện trong `≤ 50 m` (`E5` nặng nếu `≤ 30 m`, chính nếu `30–50 m`). Chạy cổng `R_OVERLAP` đảm bảo không có cặp hộp `BEV-IoU > 0.30`.

## 2. Quy trình Cổng QC bắt buộc ở Vòng 2

1. Trước khi bàn giao từ `T → K1` và từ `K1 → K2`, chạy `python ket-qua/checks.py <snapshot> --data-vf data/Data-VF`.
2. Mọi cờ do 7 luật phát ra phải được xử lý về `0` hoặc ghi rõ lý do ngoại lệ vào nhật ký. Hộp không bị `R_SIZE` gắn cờ vẫn phải được người kiểm đối chiếu kích thước với vật thật theo `R-N53-03`.
3. Nhật ký vòng 2 (`audit_log_r2.csv`) ghi thêm cột `co_bi_script_co` (`co`/`khong`) cho mọi dòng lỗi.

## 3. Changelog (`v0 → v1`)

| Phiên bản | Mã đề xuất | Rule ID | Nội dung thay đổi | Trạng thái |
| :-: | :-: | :-: | --- | :-: |
| `v1.0` | `ĐX-01` | `R-N53-02` | Siết thao tác hạ cả hộp ở view Side, ngưỡng đáy `≤ 0.25 m` trong `≤ 30 m` và bắt buộc qua cổng `R_DAY`. | `da_duyet` |
| `v1.0` | `ĐX-02` | `R-N53-03` | Áp dụng Đơn đổi yêu cầu A: siết sai số kích thước `±5%` (`Car/Truck/Bus`) và `±10%` (`Pedestrian/Cyclist`) trong `≤ 30 m`, bắt buộc qua cổng `R_SIZE`. | `da_duyet` |
| `v1.0` | `ĐX-03` | `R-N53-01` | Bắt buộc kiểm đầu/đuôi trên ảnh camera kết hợp cổng `R_YAW_PCA` trước khi lưu để loại 100% lỗi ngược đầu `> 90°`. | `da_duyet` |
| `v1.0` | `ĐX-04` | `R-N53-05` | Đề xuất chuẩn hóa ranh giới bán tải/SUV ở dải `> 25 m` — **chưa áp dụng** ở vòng 2, giữ quy tắc v0. | `cho_duyet` |
