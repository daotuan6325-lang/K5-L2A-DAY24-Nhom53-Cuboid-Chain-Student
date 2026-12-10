# Quyết định nghiệm thu lô · Phiếu QC 5 · Nhóm 53

## 1. Thông tin lô đã khóa

- **Mã lô và nhóm:** `LOT-DAY24-NHOM53` · Lớp `K5-L2A` · Nhóm 53
- **Task / Job và nguồn manifest:** `DAY24-NHOM53-L1` (#101), `L2` (#102), `L3` (#103), `L4` (#104); SHA256 danh sách 24 frame: `d9afd6a889326c0b567923a4d91d3dbae69b5b1b59b35da567f0946968885abf`
- **Bộ snapshot v1 đã khóa:** `ket-qua/snapshots/r2_L{1,2,3,4}_K2.csv` (`120` cuboid trong bán kính `≤ 50 m`)
- **Mã băm SHA256 bộ snapshot v1:** `ef736e7443acc7870061a5db6e0cb990c20ced44ce946101d4a93da02fee990b`
- **Phiên bản guideline áp dụng:** `guideline_v1.md` (`ĐX-01`, `ĐX-02`, `ĐX-03` đã duyệt; `ĐX-04` chờ duyệt không áp dụng)
- **Tổng số frame trong lô:** `24` frame (`4` phần việc × `6` frame)
- **Đối chiếu phiên bản và phạm vi:** **Đã đối chiếu** (`scope = yes`), hai CSV `ket-qua/qc5.csv` và `ket-qua/qc5-frames.csv` khớp phạm vi, không trùng lặp và có bằng chứng theo Rule ID (`logs = yes`).
- **Người ký & thời điểm:** Nguyễn Đại (`Dai` · 2A202603072 — QA lead), `2026-12-10 17:20 (UTC+7)`

## 2. Kết quả kiểm mẫu cuboid (`ket-qua/qc5.csv`)

- **Seed rút mẫu ngẫu nhiên phân tầng:** `2026053`
- **Số cuboid duy nhất đã kiểm:** `64` / `120` cuboid trong `≤ 50 m` (đạt ngưỡng `≥ 60`)
- **Phân bổ theo phần việc:** `L1: 16`, `L2: 16`, `L3: 16`, `L4: 16` → phần việc ít mẫu nhất = `16` (đạt `≥ 10`)
- **Cuboid trong 6 frame bẫy (`s01f20, s01f42, s02f22, s02f44, s03f25, s05f24`):** `25` hộp (đạt `≥ 6`)
- **Độ phủ lớp lớn & dải xa:** `33` hộp `Truck/Bus` và `32` hộp ở dải `30–50 m` (`coverage = yes`)

| Mức lỗi (tính mức cao nhất mỗi hộp) | Số hộp | Tỷ lệ trên mẫu (`n = 64`) | Chi tiết bằng chứng trong `qc5.csv` |
| --- | :-: | :-: | --- |
| Lỗi nặng (`nang`) | **0** | `0.00%` | Không có ca ngược đầu `E1 > 90°`, nhầm `Pedestrian ↔ Cyclist`, hay `E5 ≤ 30 m` |
| Lỗi chính (`chinh`) | **2** | **`3.13%`** | `QC-017` (`L2 · s02f04 #3`, `E4`, `R-N53-05`: nhầm `Car/Truck` >25 m); `QC-033` (`L3 · s03f06 #1`, `E7`, `R-N53-03`: lệch tâm ~0,38 m >30 m) |
| Lỗi nhẹ (`nhe`) | **0** | `0.00%` | Đạt thuộc tính `occluded` trên toàn bộ 64 hộp mẫu |
| Cuboid chờ phân xử (`ambiguous_pending`) | **0** | `0.00%` | Không có ca nào vướng `ĐX-04` chờ phân xử |

- **Khoảng tin cậy Wilson 95% của tỷ lệ lỗi chính (`2/64`):** `3.13%` (95% CI: **`0.9% – 10.7%`**). Lưu ý thống kê: tại `n = 64`, quyết định theo quy ước `≤ 5%` đạt ngưỡng; nếu khách hàng yêu cầu cận trên 95% CI `≤ 5%`, cần tăng cỡ mẫu theo ISO 2859-1 (AQL).

## 3. Kết quả quét frame tìm `E5` (`ket-qua/qc5-frames.csv`)

- **Số frame trong danh sách quét đã chốt:** `8` frame (`2` frame/phần việc: `s01f20, s01f50, s02f22, s02f52, s03f25, s03f54, s05f24, s05f40`) — đạt `≥ 1` frame mỗi phần việc (`frameCoverage = yes`).
- **Số frame đã quét:** `8 / 8` (`100%`)
- **Số frame có `E5` xác minh:** `0 / 8`
- **Phát hiện `E5` nặng (`≤ 30 m`):** `0`
- **Phát hiện `E5` chính (`30–50 m`):** `0`
- **Phát hiện chờ phân xử:** `0`

## 4. Quyết định cuối cùng (khớp logic `docs/qc5.html`)

> **QUYẾT ĐỊNH: RELEASE (GIAO LÔ)**

**Căn cứ đối chiếu từng bước luật quyết định QC 5:**
1. Phạm vi và phiên bản đã xác minh (`scope = yes`, `logs = yes`) → không Hold.
2. Lỗi nặng trong mẫu = `0` và `E5` nặng khi quét frame = `0` → không Rework.
3. Hạn ngạch mẫu cuboid đủ (`64 ≥ 60`, `minPart = 16 ≥ 10`, `traps = 25 ≥ 6`, đủ `Truck/Bus` và `30–50 m`) → không Hold.
4. Tỷ lệ lỗi chính trong mẫu = `2/64 = 3.13% ≤ 5%` (`20 × 2 = 40 ≤ 64`) → không Rework.
5. Quét đủ `8/8` frame theo phần việc và `0` ca chờ phân xử → không Hold.
6. **Kết luận:** Đủ mẫu và độ phủ, `0` lỗi nặng, `0` ca chờ phân xử, tỷ lệ lỗi chính `2/64 (3.13%) ≤ 5%` → **Release**.

**Hành động kế tiếp sau bàn giao:** Khóa nguyên trạng bộ snapshot v1 cho bước đối chiếu Gold (T8); chuyển `ĐX-04` (`R-N53-05`) sang phiên sau để Coach chốt ranh giới bán tải/SUV ở dải `> 25 m` nhằm xử lý triệt để ca `s02f04 #3`.
