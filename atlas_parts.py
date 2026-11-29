# -*- coding: utf-8 -*-
"""按《新标准机械图图集》(王静, 机械工业出版社 2014) 的零件图, 在本机 SolidWorks 里真实建模。

三个零件(均为回转体, 用旋转特征一次成型):
  1. 平带轮  LJTJ04.01  HT150   —— 轮缘 phi180x86 + 辐板 phi122 + 轮毂 phi72 + 内孔 phi40H7
  2. 滑阀    LJTJ03.04  45      —— 阶梯轴 phi20f7/phi28/phi16f7, 总长 61, 右端 phi8.5 盲孔深 14
  3. 手柄    LJTJ03.02  35      —— 总长 100, phi12js7 尾段 + phi18 台阶 + 束腰鼓形 + phi32 球头

引擎: GitHub 开源项目 hjbaard/SolidWorks-MCP (solidworks_mcp), 本地副本 third_party/。
产物一律落 D:\\SolidWorks_AI\\output\\atlas_<时间戳>\\, 不写 C 盘。
"""
import json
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

OUT = os.path.join(r"D:\SolidWorks_AI\output", "atlas_" + time.strftime("%Y%m%d_%H%M%S"))
os.makedirs(OUT, exist_ok=True)

# 轮廓点 [r, z], 单位 mm, r 为到回转轴的距离, z 为轴向位置
# 全部闭合折线, 不跨越轴线
PARTS = [
    {
        "key": "belt_pulley",
        "title": "平带轮 LJTJ04.01",
        "material": "HT150",
        "density": 7200.0,
        "note": "轮缘 phi180x86, 辐板 phi122(厚42), 轮毂 phi72(长70), 内孔 phi40H7 贯穿; 省略辐板 6xphi28 减重孔与外圆 R3-R5 圆角",
        "profile": [
            [20.0, 8.0],    # 内孔左端 (phi40)
            [36.0, 8.0],    # 轮毂左端面 phi72
            [36.0, 20.0],   # 轮毂外圆到辐板左面
            [61.0, 20.0],   # 辐板左面 phi122
            [61.0, 0.0],    # 轮缘内壁
            [90.0, 0.0],    # 左端面 phi180
            [90.0, 86.0],   # 外圆 总宽86
            [61.0, 86.0],   # 右端面
            [61.0, 62.0],   # 轮缘内壁 (右侧深24)
            [36.0, 62.0],   # 辐板右面
            [36.0, 78.0],   # 轮毂外圆
            [20.0, 78.0],   # 轮毂右端面 (内孔长70)
        ],
    },
    {
        "key": "slide_valve",
        "title": "滑阀 LJTJ03.04",
        "material": "45",
        "density": 7850.0,
        "note": "phi20f7 段长15, phi28 轴肩宽6, phi16f7 段至总长61, 右端 phi8.5 盲孔深14(对应 M10-6H 底孔); 省略 12 宽扁位、交叉孔与 C2 倒角",
        "profile": [
            [0.0, 0.0],     # 轴心
            [10.0, 0.0],    # 左端面 phi20f7
            [10.0, 15.0],   # phi20f7 段 长15
            [14.0, 15.0],   # 轴肩 phi28
            [14.0, 21.0],   # 轴肩宽 6
            [8.0, 21.0],    # phi16f7
            [8.0, 61.0],    # 到总长 61
            [4.25, 61.0],   # 右端面, 进入 phi8.5 孔
            [4.25, 47.0],   # 孔深 14
            [0.0, 47.0],    # 孔底
        ],
    },
    {
        "key": "handle",
        "title": "手柄 LJTJ03.02",
        "material": "35",
        "density": 7850.0,
        "note": "总长100, phi12js7 尾段6 + phi18 台阶13 + 束腰鼓形段(按图 R40.5/R55 折线近似) + phi32 球头; 省略 phi9 深25 内孔与 SR4.5 球端",
        "profile": [
            [0.0, 0.0],
            [6.0, 0.0],     # 尾端 phi12js7
            [6.0, 6.0],     # 尾段长6
            [9.0, 6.0],     # 台阶 phi18
            [9.0, 19.0],    # phi18 段长13
            [8.0, 30.0],    # 束腰
            [9.0, 42.0],
            [13.0, 58.0],
            [16.0, 65.0],   # 最大直径 phi32
            [16.0, 88.0],
            [10.0, 96.0],   # 球头收口
            [5.0, 100.0],   # 顶端 总长100
            [0.0, 100.0],
        ],
    },
]


def main() -> int:
    sw, proc = launch_and_connect()
    if sw is None:
        print("[中止] 没连上 SolidWorks", flush=True)
        return 2

    session = SolidWorksSession()
    session.connect()
    print("[就绪] 引擎 = hjbaard/SolidWorks-MCP, 输出目录 %s" % OUT, flush=True)

    report = {"engine": "hjbaard/SolidWorks-MCP", "atlas": "新标准机械图图集(王静 2014)", "parts": []}

    for p in PARTS:
        print("=" * 62, flush=True)
        print("[零件] %s" % p["title"], flush=True)
        rec = {"key": p["key"], "title": p["title"], "material": p["material"],
               "note": p["note"], "steps": [], "ok": False}
        try:
            session.new_part()
            r = session.add_revolved_profile(p["profile"], 360.0, name=p["title"].split()[0])
            vol = (r.get("mass_properties") or {}).get("volume_mm3")
            print("   旋转成型 OK   体积 %.0f mm3" % vol, flush=True)
            rec["steps"].append({"step": "旋转成型", "ok": True, "volume_mm3": vol})

            mr = session.set_material(p["material"], density_kg_m3=p["density"])
            mp = mr.get("mass_properties") or session.get_mass_properties()["mass_properties"]
            print("   材料 %s   质量 %.3f kg   密度 %.0f kg/m3" % (
                mp.get("material") or p["material"], mp.get("mass_kg", float("nan")),
                mp.get("density_kg_m3", 0)), flush=True)
            rec["mass"] = mp

            sldprt = os.path.join(OUT, p["key"] + ".SLDPRT")
            session.save_part(sldprt)
            png = os.path.join(OUT, p["key"] + "_iso.png")
            session.screenshot(png, view="iso")
            stp = os.path.join(OUT, p["key"] + ".STEP")
            session.export(stp)
            for f in (sldprt, png, stp):
                print("   %-34s %9d B" % (os.path.basename(f),
                                          os.path.getsize(f) if os.path.exists(f) else -1), flush=True)
            rec["files"] = {os.path.basename(f): (os.path.getsize(f) if os.path.exists(f) else 0)
                            for f in (sldprt, png, stp)}
            rec["ok"] = True
        except Exception as exc:  # 单个零件失败不影响后续
            print("   [失败] %r" % (exc,), flush=True)
            rec["error"] = repr(exc)
        report["parts"].append(rec)

    with open(os.path.join(OUT, "report.json"), "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)

    ok = sum(1 for x in report["parts"] if x["ok"])
    print("=" * 62, flush=True)
    print("[汇总] %d/%d 个零件成功" % (ok, len(PARTS)), flush=True)
    print("[产物] %s" % OUT, flush=True)
    return 0 if ok == len(PARTS) else 1


if __name__ == "__main__":
    sys.exit(main())
