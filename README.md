# 机械制图图集零件 → SolidWorks 实体模型

按《新标准机械图图集》（王静 编著，机械工业出版社，2014 年 8 月第 1 版）中的零件图，
在本机 SOLIDWORKS 2024 里用脚本真实建模、赋材料、出质量属性、导出 STEP。

建模引擎用的是 GitHub 开源项目 **[hjbaard/SolidWorks-MCP](https://github.com/hjbaard/SolidWorks-MCP)**
（`solidworks_mcp`，通过 COM 接口驱动 SolidWorks），脚本在本地副本里调用它。
建模思路参考了 **[wzyn20051216/solidworks-automation-skill](https://github.com/wzyn20051216/solidworks-automation-skill)**
（MIT）里的「基准面草图 → 拉伸 → 切除」组织方式。

---

## 第一批：回转体零件（三个）

全部为**一次旋转成型**的实体，赋真实材料密度，质量属性由 SolidWorks 自己计算。

| 零件 | 图号 | 材料 | 主要尺寸 | 体积 (mm³) | 质量 (kg) |
|---|---|---|---|---|---|
| 平带轮 | LJTJ04.01 | HT150（密度 7200） | φ180×86，辐板 φ122，轮毂 φ72，内孔 φ40H7 | 1 700 117 | 12.241 |
| 滑阀 | LJTJ03.04 | 45（密度 7850） | φ20f7 长 15，φ28 轴肩宽 6，φ16f7，总长 61，右端 φ8.5 盲孔深 14 | 15 655 | 0.123 |
| 手柄 | LJTJ03.02 | 35（密度 7850） | 总长 100，φ12js7 尾段 6，φ18 台阶 13，最大 φ32 球头 | 43 556 | 0.342 |

包围盒已核对：平带轮 180×86×180，滑阀 28×61×28，手柄 32×100×32，与图纸总尺寸一致。

| 平带轮 LJTJ04.01 | 滑阀 LJTJ03.04 | 手柄 LJTJ03.02 |
|:---:|:---:|:---:|
| ![平带轮等轴测](belt_pulley_iso.png) | ![滑阀等轴测](slide_valve_iso.png) | ![手柄等轴测](handle_iso.png) |

> 点开任一 `.png` 可看原图；`report-standalone.html` 需下载后本地打开（GitHub 不渲染 HTML）。

**简化说明**（扫描件尺寸链有重叠，按主尺寸还原，无倒角/圆角/螺纹牙型）：

- **平带轮**：省略辐板上的 6×φ28 减重孔、外圆 R3–R5 圆角、φ8 与 M6-6H 径向螺孔。
- **滑阀**：省略 12 宽扁位（断面图）、交叉孔、C2 倒角；M10-6H 内螺纹按底孔 φ8.5 建。
- **手柄**：鼓形段按图中 R40.5 / R55 用折线近似，表面有棱线；省略 φ9 深 25 内孔与 SR4.5 球端。

---

## 第二批：复杂零件（两个，非回转体）

图集里结构最复杂的两个类别——叉架类、箱壳类——各取第一章第一张。
做不了旋转，改用**轮廓拉伸 + 挖孔**。

| 零件 | 图号 | 类别 | 材料 | 包围盒 (mm) | 体积 (mm³) | 质量 (kg) |
|---|---|---|---|---|---|---|
| 拨叉 | LJTJ05.01 | 1.5 叉架类 第 1 张 | HT200（密度 7300） | 156 × 44 × 12 | 23 036 | 0.168 |
| 缸体 | LJTJ06.01 | 1.6 箱壳类 第 1 张 | HT150（密度 7200） | 70 × 75 × 95 | 177 922 | 1.281 |

| 拨叉 LJTJ05.01 | 缸体 LJTJ06.01 |
|:---:|:---:|
| ![拨叉等轴测](complex-parts/fork_iso.png) | ![缸体等轴测](complex-parts/cylinder_block_iso.png) |

**做法**

- **拨叉**：整个俯视轮廓画成一条闭合多段线（左端套 φ44 + 中间 6 mm 细臂 + 右端 φ30 叉头，
  叉口宽 11 从端面直通圆心，槽底半圆 R5.5），一次拉伸 12 mm，再挖 φ27 中心孔。叉口是轮廓里的凹槽。
- **缸体**：横截面为 φ70 圆筒坐在宽 50、高 12 的底座上，沿轴向拉伸 95 mm，
  再挖 φ52 主孔与 4×φ9 螺栓孔（分布圆 φ60，四角 45°）。

**简化说明**

- **拨叉**：厚度统一取 12（原图左端套筒标 10、右端叉头更厚）；未做右端 φ15 横向孔、φ5 斜孔、
  R27 束腰过渡弧、未注圆角 R2–R4。
- **缸体**：只保留 φ52 通孔，内腔 φ55/φ40 阶梯孔与两端止口未做；顶面 2×M12×1.25 螺纹孔、
  侧面 25×10 方腔与 φ8 交叉孔、6×M6 深 14、2×φ4 销孔、φ15 沉孔均省略。

详细说明见 [`complex-parts/README.md`](complex-parts/README.md)，
图纸与模型的左右对照见 `complex-parts/report.html`（下载后本地打开，截图已内嵌）。

---

## 文件说明

```
atlas_parts.py              第一批三个回转体零件的建模脚本
report.json / report.html   第一批的质量属性与对照报告
belt_pulley.SLDPRT / .STEP / _iso.png
slide_valve.SLDPRT / .STEP / _iso.png
handle.SLDPRT / .STEP / _iso.png

complex-parts/              第二批：拨叉 + 缸体
  README.md                 零件说明、做法、简化项
  atlas_complex.py          建模脚本（轮廓点即参数）
  fork.SLDPRT / .STEP / _iso.png
  cylinder_block.SLDPRT / .STEP / _iso.png
  report.html / report.json 图纸对照报告与原始数据
```

`.SLDPRT` 可直接用 SolidWorks 打开继续改；`.STEP` 是中性格式，任何三维软件都能读。

## 复现

```bash
cd D:\SolidWorks_AI\tools
D:\SolidWorks_AI\third_party\.venv-sw\Scripts\python.exe -B atlas_parts.py     # 第一批
D:\SolidWorks_AI\third_party\.venv-sw\Scripts\python.exe -B atlas_complex.py   # 第二批
```

前提：本机装有 SOLIDWORKS，且 `third_party/hjbaard-SolidWorks-MCP-*` 已就位。

## 版权

《新标准机械图图集》原书及其扫描页版权归原作者与出版社所有，本仓库**不包含**任何扫描图纸，
只包含据此自行生成的模型文件与脚本，供学习练习使用。
