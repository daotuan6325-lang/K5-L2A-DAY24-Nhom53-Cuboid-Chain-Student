"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Day 24 · Nhóm 53 (K5-L2A)
Gồm 3 luật mẫu (R_DAY, R_SIZE, R_PTS) và 4 luật nhóm tự phát triển:
- R_OVERLAP (E6): Phát hiện hai hộp chồng lấn BEV-IoU > 0.30 (Phan Thanh Hào)
- R_CENTER_OFFSET (E7): Phát hiện tâm hộp lệch rõ so với cụm điểm LiDAR (Nguyễn Đại)
- R_YAW_PCA (E1): Phát hiện yaw lệch 30°–90° so với trục chính PCA cụm điểm (Đào Quang Tuấn)
- R_GROUND_RATIO (E6): Phát hiện hộp ma chứa ≥ 85% điểm sát mặt đường (Nguyễn Thanh Thản)
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


def _corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    hl, hw = box["l"] / 2.0, box["w"] / 2.0
    return [
        (box["x"] + c * u - s * v, box["y"] + s * u + c * v)
        for u, v in ((hl, hw), (-hl, hw), (-hl, -hw), (hl, -hw))
    ]


def _poly_area(poly):
    if len(poly) < 3:
        return 0.0
    return abs(
        sum(
            x1 * y2 - x2 * y1
            for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1])
        )
    ) / 2.0


def _cross(p, q, a, b):
    dx, dy = q[0] - p[0], q[1] - p[1]
    ex, ey = b[0] - a[0], b[1] - a[1]
    denom = dx * ey - dy * ex
    if abs(denom) < 1e-12:
        return p
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / denom
    return (p[0] + t * dx, p[1] + t * dy)


def _clip(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        def inside(pt):
            return (bx - ax) * (pt[1] - ay) - (by - ay) * (pt[0] - ax) >= 0.0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2.0 + 1.0:
        return 0.0
    inter_poly = _clip(_corners(a), _corners(b))
    inter = _poly_area(inter_poly)
    if inter <= 0.0:
        return 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0.0 else 0.0


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls, tol=0.15):
        return tuple((low * (1.0 - tol), high * (1.0 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


# --- 3 luật mẫu (starter) ---

def rule_day(box, ctx):
    """[R-N53-02 · v1] Đáy hộp lệch <= 0.25 m trong <= 30 m và <= 0.30 m ở dải 30–50 m."""
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    dist = math.hypot(box["x"], box["y"])
    max_gap = 0.25 if dist <= 30.0 else 0.30
    return ["E2"] if ground is not None and abs(bottom - ground) > max_gap else []


def rule_size(box, ctx):
    """Flag dimensions outside the class envelope; object-relative error needs visual review.

    The 5/10/15% margin applies to the class range, not to the unknown true
    dimensions of this particular object. It cannot certify Đơn A by itself.
    """
    dist = math.hypot(box["x"], box["y"])
    if dist <= 30.0:
        tol = 0.05 if box["cls"] in ("Car", "Truck", "Bus") else 0.10
    else:
        tol = 0.15
    bounds = ctx.size_range(box["cls"], tol=tol)
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# --- 4 luật mới do Nhóm 53 xây dựng ---

def rule_overlap(box, ctx):
    """[R-N53-06] Bắt hộp trùng / chồng lấn BEV-IoU > 0.30 (E6)."""
    search_r = max(box["l"], box["w"]) + 10.0
    for other in ctx.neighbors(box, search_r):
        if bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_center_offset(box, ctx):
    """[R-N53-03] Flag a box whose observed point envelope is off center (E7).

    Point density is uneven across visible faces, so the point median is not
    a reliable object center by itself. The 0.30 m envelope check applies
    when points span at least 80% of both axes. With less coverage, require
    a stronger median displacement (30% of one box axis) to flag a candidate.
    Occluded objects still need visual judgment.
    """
    pts = ctx.points_in_box(box)
    if len(pts) < 8:
        return []
    ground = ctx.ground_z(box)
    if ground is not None:
        obj_pts = pts[pts[:, 2] > ground + 0.20]
        if len(obj_pts) >= 6:
            pts = obj_pts
    dx = pts[:, 0] - box["x"]
    dy = pts[:, 1] - box["y"]
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    local_u = c * dx + s * dy
    local_v = -s * dx + c * dy
    u_low, u_high = np.percentile(local_u, (5, 95))
    v_low, v_high = np.percentile(local_v, (5, 95))
    du = float((u_low + u_high) / 2)
    dv = float((v_low + v_high) / 2)
    wide_coverage = (u_high - u_low >= 0.80 * box["l"]
                     and v_high - v_low >= 0.80 * box["w"])
    envelope_offset = wide_coverage and math.hypot(du, dv) > 0.30
    strong_offset = (abs(float(np.median(local_u))) > max(0.30, 0.30 * box["l"])
                     or abs(float(np.median(local_v))) > max(0.30, 0.30 * box["w"]))
    if envelope_offset or strong_offset:
        return ["E7"]
    return []


def rule_yaw_pca(box, ctx):
    """[R-N53-01] Bắt yaw lệch 30°–90° so với trục chính PCA 2D của cụm điểm (E1)."""
    if box["cls"] == "Pedestrian":
        return []
    pts = ctx.points_in_box(box)
    if len(pts) < 12:
        return []
    ground = ctx.ground_z(box)
    if ground is not None:
        obj_pts = pts[pts[:, 2] > ground + 0.25]
        if len(obj_pts) >= 12:
            pts = obj_pts
    xy = pts[:, :2]
    centered = xy - np.mean(xy, axis=0)
    cov = np.cov(centered.T)
    if cov.shape != (2, 2):
        return []
    eigvals, eigvecs = np.linalg.eigh(cov)
    if eigvals[0] <= 1e-6 or (eigvals[1] / eigvals[0]) < 2.5:
        return []
    principal = eigvecs[:, 1]
    pca_yaw = math.atan2(float(principal[1]), float(principal[0]))
    diff = abs(box["yaw"] - pca_yaw) % math.pi
    diff = min(diff, math.pi - diff)
    return ["E1"] if diff > math.radians(30.0) else []


def rule_ground_ratio(box, ctx):
    """[R-N53-04] Bắt hộp ma chứa ≥ 85% điểm sát mặt đất và phân bố z bẹt (E6)."""
    if box["h"] < 1.0:
        return []
    pts = ctx.points_in_box(box)
    if len(pts) < 5:
        return []
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    z = pts[:, 2]
    ground_ratio = float(np.mean(z <= ground + 0.20))
    z_span = float(np.percentile(z, 95) - np.percentile(z, 5))
    if ground_ratio >= 0.85 and z_span < 0.35:
        return ["E6"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
