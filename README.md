# 机械制图图集零件 → SolidWorks 实体模型

按《新标准机械图图集》（王静 编著，机械工业出版社，2014 年 8 月第 1 版）中的零件图，
在本机 SOLIDWORKS 2024 里用脚本真实建模、赋材料、出质量属性、导出 STEP。

建模引擎用的是 GitHub 开源项目 **[hjbaard/SolidWorks-MCP](https://github.com/hjbaard/SolidWorks-MCP)**
（`solidworks_mcp`，通过 COM 接口驱动 SolidWorks），脚本 `atlas_parts.py` 在本地副本里调用它。

## 本次产出的三个零件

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

## 文件说明

```
atlas_parts.py            建模脚本（轮廓点即参数，改点就是改零件）
report.json               每个零件的体积、质量、密度、包围盒、质心、生成日志
belt_pulley.SLDPRT / .STEP / _iso.png
slide_valve.SLDPRT / .STEP / _iso.png
handle.SLDPRT / .STEP / _iso.png
```

`.SLDPRT` 可直接用 SolidWorks 打开继续改；`.STEP` 是中性格式，任何三维软件都能读。

## 简化说明（重要）

原图是扫描件，尺寸链有多处重叠标注，部分细节无法从扫描图上准确判读。
以下按**主尺寸还原**，细节做了简化，模型上没有任何倒角/圆角/螺纹牙型：

- **平带轮**：省略辐板上的 6×φ28 减重孔、外圆 R3–R5 圆角、φ8 与 M6-6H 径向螺孔。
- **滑阀**：省略 12 宽扁位（断面图）、交叉孔、C2 倒角；M10-6H 内螺纹按底孔 φ8.5 建。
- **手柄**：鼓形段按图中 R40.5 / R55 用折线近似，表面有棱线；省略 φ9 深 25 内孔与 SR4.5 球端。

如需严格照图，请对照原图纸核对上表尺寸后再改 `atlas_parts.py` 里的 `profile` 点列重跑。

## 复现

```bash
cd D:\SolidWorks_AI\tools
D:\SolidWorks_AI\third_party\.venv-sw\Scripts\python.exe -B atlas_parts.py
```

前提：本机装有 SOLIDWORKS，且 `third_party/hjbaard-SolidWorks-MCP-*` 已就位。

## 版权

《新标准机械图图集》原书及其扫描页版权归原作者与出版社所有，本仓库**不包含**任何扫描图纸，
只包含据此自行生成的模型文件与脚本，供学习练习使用。
