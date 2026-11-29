# -*- coding: utf-8 -*-
"""复杂零件: 拨叉 LJTJ05.01 + 缸体 LJTJ06.01

来源: 《新标准机械图图集》(王静, 机械工业出版社 2014)
  - 1.5 叉架类  第1张  拨叉 LJTJ05.01  HT200
  - 1.6 箱壳类  第1张  缸体 LJTJ06.01  HT150

与前一批(平带轮/滑阀/手柄)不同, 这两个不是回转体:
  拨叉 = 俯视轮廓(含叉口凹槽) 拉伸 + 中心孔切除
  缸体 = 横截面(圆 + 底座) 拉伸成长筒 + 主孔 + 螺栓孔

引擎: 开源项目 hjbaard/SolidWorks-MCP (solidworks_mcp), 本地副本 third_party/。
产物一律落 D:\\SolidWorks_AI\\output\\, 不写 C 盘。
"""
import json
import math
import os
import sys
import tempfile
import time

CACHE = r"D:\SolidWorks_AI\_cache\tmp"
os.makedirs(CACHE, exist_ok=True)
os.environ["TEMP"] = CACHE
os.environ["TMP"] = CACHE
tempfile.tempdir = CACHE

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = r"D:\SolidWorks_AI\third_party\hjbaard-SolidWorks-MCP-0dd7851"
sys.path.insert(0, os.path.join(REPO, "src"))
sys.path.insert(0, HERE)

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

from repo_selftest import launch_and_connect          # noqa: E402
from solidworks_mcp.session import SolidWorksSession  # noqa: E402

OUT = os.path.join(r"D:\SolidWorks_AI\output", "complex_" + time.strftime("%Y%m%d_%H%M%S"))
os.makedirs(OUT, exist_ok=True)


def arc(cx, cy, r, a0, a1, n=14):
    """圆弧离散成折线点, 角度单位度, 可正可负(方向由 a0->a1 决定)。"""
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append([round(cx + r * math.cos(a), 4), round(cy + r * math.sin(a), 4)])
    return pts


def dedupe(pts, eps=0.1):
    """去掉连续重复点(含首尾相接), SolidWorks 不接受零长度线段。"""
    out = []
    for q in pts:
        if not out or math.hypot(q[0] - out[-1][0], q[1] - out[-1][1]) > eps:
            out.append(q)
    while len(out) > 1 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) <= eps:
        out.pop()
    return out


def fork_profile():
    """拨叉俯视轮廓: 左端套(phi44/phi27) + 细臂 + 右端叉头(phi30, 叉口宽11开到圆心)。

    坐标: 左端圆心(0,0), 右端圆心(120,0)。轮廓整体逆时针, 叉口凹处局部反向。
    """
    RX, Rr, Rl = 120.0, 15.0, 22.0
    sh, ah = 5.5, 3.0                       # 叉口半宽 5.5(总11), 臂半宽 3(总6)
    a_slot = math.degrees(math.asin(sh / Rr))            # 叉口边与圆的交点角 21.5
    xr = RX - math.sqrt(Rr * Rr - ah * ah)               # 臂上边与右圆交点 105.3
    xl = math.sqrt(Rl * Rl - ah * ah)                    # 臂与左圆交点 21.8
    a_arm = math.degrees(math.atan2(ah, xr - RX))        # 168.5
    a_l = math.degrees(math.atan2(ah, xl))               # 7.8

    p = []
    p += arc(RX, 0, Rr, 90, a_arm, 12)                   # 右圆顶部 -> 臂上边
    p += [[xl, ah]]                                      # 臂上边 直段
    p += arc(0, 0, Rl, a_l, a_l + 344.4, 20)             # 绕左端套一整圈
    p += [[xr, -ah]]                                     # 臂下边 直段
    p += arc(RX, 0, Rr, 191.5, 338.5, 12)                # 右圆下侧 -> 叉口下边
    p += [[RX, -sh]]                                     # 叉口下底
    p += arc(RX, 0, sh, -90, -270, 12)                   # 叉口槽底半圆(向轴心凹)
    p += [[RX + Rr * math.cos(math.radians(a_slot)), sh]]
    p += arc(RX, 0, Rr, a_slot, 90, 8)                   # 回到右圆顶部
    return dedupe(p)


def cylinder_profile():
    """缸体横截面: phi70 圆筒 + 宽50高12的底座, 圆与底座相交。

    拉伸方向即缸体轴向(95)。圆心(0,40) 离底面 40。
    """
    R, cy, hw, = 35.0, 40.0, 25.0
    y_int = cy - math.sqrt(R * R - hw * hw)              # 圆与底座侧边交点高 15.5
    a_r = math.degrees(math.atan2(y_int - cy, hw))       # -44.4
    a_l = math.degrees(math.atan2(y_int - cy, -hw))      # -135.6

    p = []
    p += arc(0, cy, R, a_r, a_l + 360, 26)               # 沿圆逆时针绕过顶部
    p += [[-hw, 0], [hw, 0]]                             # 底座底面
    return dedupe(p)


PARTS = [
    {
        "key": "fork",
        "title": "拨叉 LJTJ05.01",
        "material": "HT200",
        "density": 7300.0,
        "depth": 12.0,
        "profile": fork_profile(),
        "holes": [{"d": 27.0, "x": 0.0, "y": 0.0, "note": "左端套筒孔 phi27(+0.033)"}],
        "note": "俯视轮廓(左端套筒 phi44/phi27 + 臂 + 右端叉头 phi30, 叉口宽11开到圆心)拉伸12, "
                "挖 phi27 中心孔。简化: 统一厚度12(原图左端套筒厚10, 右端叉头较厚), "
                "省略右端 phi15 横向孔/phi5 斜孔/R27 束腰过渡/未注圆角 R2-R4",
    },
    {
        "key": "cylinder_block",
        "title": "缸体 LJTJ06.01",
        "material": "HT150",
        "density": 7200.0,
        "depth": 95.0,
        "profile": cylinder_profile(),
        "holes": [
            {"d": 52.0, "x": 0.0, "y": 40.0, "note": "主孔 phi52 贯穿"},
            {"d": 9.0, "x": 21.213, "y": 61.213, "note": "4xphi9 安装孔 第1"},
            {"d": 9.0, "x": -21.213, "y": 61.213, "note": "4xphi9 安装孔 第2"},
            {"d": 9.0, "x": -21.213, "y": 18.787, "note": "4xphi9 安装孔 第3"},
            {"d": 9.0, "x": 21.213, "y": 18.787, "note": "4xphi9 安装孔 第4"},
        ],
        "note": "横截面(phi70 圆筒 + 宽50高12底座)拉伸95, 挖 phi52 主孔 + 4xphi9 螺栓孔(分布圆 phi60)。"
                "简化: 内腔阶梯孔 phi55/phi40、顶面 2xM12x1.25 螺纹孔、侧面方腔 25x10 与 phi8 交叉孔、"
                "6xM6 深14、2xphi4 销孔、phi15 沉孔均未做",
    },
]


def main() -> int:
    sw, proc = launch_and_connect()
    if sw is None:
        print("[中止] 没连上 SolidWorks", flush=True)
        return 2

    session = SolidWorksSession()
    session.connect()
    print("[就绪] 引擎 = hjbaard/SolidWorks-MCP, 输出 %s" % OUT, flush=True)

    report = {"engine": "hjbaard/SolidWorks-MCP",
              "atlas": "新标准机械图图集(王静 2014)",
              "parts": []}

    for p in PARTS:
        print("=" * 64, flush=True)
        print("[零件] %s   轮廓点 %d 个" % (p["title"], len(p["profile"])), flush=True)
        rec = {"key": p["key"], "title": p["title"], "material": p["material"],
               "note": p["note"], "steps": [], "ok": False}
        try:
            session.new_part()

            r = session.add_extruded_profile(p["profile"], p["depth"], name=p["key"])
            vol = (r.get("mass_properties") or {}).get("volume_mm3")
            print("   轮廓拉伸 OK   体积 %.0f mm3" % vol, flush=True)
            rec["steps"].append({"step": "轮廓拉伸", "ok": True, "volume_mm3": vol})

            for h in p["holes"]:
                try:
                    hr = session.add_hole(h["d"], h["x"], h["y"], name="Hole%.0f" % h["d"])
                    hv = (hr.get("mass_properties") or {}).get("volume_mm3")
                    print("   孔 phi%-4.0f at (%.1f, %.1f)  OK   体积 %.0f mm3" % (
                        h["d"], h["x"], h["y"], hv), flush=True)
                    rec["steps"].append({"step": "孔 %.0f" % h["d"], "ok": True, "volume_mm3": hv})
                except Exception as exc:
                    print("   孔 phi%-4.0f at (%.1f, %.1f)  失败 %r" % (
                        h["d"], h["x"], h["y"], exc), flush=True)
                    rec["steps"].append({"step": "孔 %.0f" % h["d"], "ok": False, "error": repr(exc)})

            mr = session.set_material(p["material"], density_kg_m3=p["density"])
            mp = mr.get("mass_properties") or session.get_mass_properties()["mass_properties"]
            print("   材料 %s   质量 %.3f kg" % (mp.get("material") or p["material"],
                                              mp.get("mass_kg", float("nan"))), flush=True)
            rec["mass"] = mp

            sldprt = os.path.join(OUT, p["key"] + ".SLDPRT")
            session.save_part(sldprt)
            png = os.path.join(OUT, p["key"] + "_iso.png")
            session.screenshot(png, view="iso")
            stp = os.path.join(OUT, p["key"] + ".STEP")
            session.export(stp)
            for f in (sldprt, png, stp):
                print("   %-30s %9d B" % (os.path.basename(f),
                                          os.path.getsize(f) if os.path.exists(f) else -1), flush=True)
            rec["files"] = {os.path.basename(f): (os.path.getsize(f) if os.path.exists(f) else 0)
                            for f in (sldprt, png, stp)}
            rec["ok"] = True
        except Exception as exc:
            print("   [失败] %r" % (exc,), flush=True)
            rec["error"] = repr(exc)
        report["parts"].append(rec)

    with open(os.path.join(OUT, "report.json"), "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)

    ok = sum(1 for x in report["parts"] if x["ok"])
    print("=" * 64, flush=True)
    print("[汇总] %d/%d 个零件成功" % (ok, len(PARTS)), flush=True)
    print("[产物] %s" % OUT, flush=True)
    return 0 if ok == len(PARTS) else 1


if __name__ == "__main__":
    sys.exit(main())
