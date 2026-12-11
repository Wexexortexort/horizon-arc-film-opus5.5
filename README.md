简体中文 | [English](./README.en.md)

# Horizon-Arc Film (`horizon-arc-film-opus5.5`)

> 一套**纯 Python + FFmpeg、零前端依赖、模型与平台完全解耦**的极简电影感短片生产 Skill。  
> 视觉语法灵感源自 **Claude Opus 5.5 发布片**：用一条锁定画面中下部的居中对称凸起弧线，串联起 360° 跨尺度的世界切镜。

![Horizon-Arc Film Showcase](./examples/hero_showcase.jpg)

---

## 为什么选择它？

区别于仅能生成静态幻灯片或绑定特定前端渲染器（Remotion / Chromium）的脚本，本 Skill 将**美学语法与像素级工程校验**固化为可复用的标准管线：

- **通用主题适配**：不仅可用于**城市文旅宣传片**（内置地名标注体系与封面流程），也同样适用于**品牌/产品发布、非遗与手作工艺、饮食风物、建筑空间、自然科普与艺术概念短片**。
- **零硬件/零前端绑定**：纯 `Python 3.10+`（Pillow / NumPy / OpenCV）+ `FFmpeg` 本地管线，生成素材可来自任意生图/生视频模型、本地模型或真实摄影照片。
- **弹性时长与节奏**：不再锁死单一秒数，提供 **`15s`（22 镜）/ `24s`（36 镜经典 Opus 5.5 节奏）/ `36s`（52 镜）** 以及从任意参考视频反推切点，四档加速节奏严格按偶数极性缩放。
- **三选一配乐策略**：内置干净无元数据的 24 秒默认配乐（`resources/default_bgm.m4a`），也支持由 Agent 按切点节拍重新编曲，或直接导入用户提供的音视频。
- **混合动态与 0 点数光学扫光**：先生成 0 视频点数的静态卡点预演片过审；针对暗室器物等 AI 视频极易产生背景幻觉的镜头，自带基于几何遮罩的 **0 点数线性光光学扫光脚本**（`light_sweep_motion.py`），其余动态镜头再选择性接入固定机位 I2V，并由 `audit_clips.py` 强制剔除漂移坏片。

---

## 视觉语法与效果示例

### 1. 锁定居中凸弧与 100% 奇偶明暗撞色

所有尾镜之前的画面均锁定同一条浅凸圆弧（1080p 下圆心 `(960, 2746)`、`R = 2200px`，弧顶精确落在画面中心 `x = 50%`、`y = 50.5%`），上半部保留纯净负空间，同时严格遵守**奇数镜暗调（`DARK`） ↔ 偶数镜亮调（`BRIGHT`）**交替撞色与宏观/微观尺度交错：

![16-Shot Arc Alignment & Polarity Grid](./examples/arc_alignment_grid.jpg)

### 2. 沿弧衬线体递进 × 羽化宋体 × 后置 35mm 光学颗粒

中后段紧贴弧顶（`R_text = 2228px`）以 4× 超采样渲染古典衬线体递进放大（默认 `There's` → `more to` → `discover`，可自定义），随背景明暗自动切换**柔墨黑 `#1B1917` / 暖象牙白 `#F4EFE6`**；底部可选配无黑框羽化暗部渐变 + 宽字距宋体字幕。**所有文字均在全局 35mm 胶片曲线、定焦暗角与有机颗粒之前压制**，彻底告别“贴纸感”：

![Typography & 35mm Optical Grain Triptych](./examples/typography_grain_demo.jpg)

### 3. 0 点数几何遮罩光学扫光（暗室器物专精）

对于暗背景极简器物首镜，普通图生视频模型常在纯黑背景中“无中生有”出杂物或破坏弧顶轮廓。`scripts/light_sweep_motion.py` 在线性光空间结合精确 `y >= y_arc(x) + 2` 几何遮罩生成方向性聚光灯缓扫效果，保证轮廓 0 像素位移、黑背景 0 光晕溢出：

![Optical Light Sweep Progression](./examples/light_sweep_demo.jpg)

### 4. 双画幅电影感封面交付（16:9 横屏 + 3:4 竖屏）

成片之外，内置 `scripts/build_covers.py` 自动裁切与 4× 超采样排版出 **16:9 横屏封面（1920×1080）** 与 **3:4 竖屏封面（1056×1408）**，并统一叠加胶片质感，直接适配 B 站、YouTube、抖音与小红书发布：

![Dual-Ratio Cinema Covers Showcase](./examples/covers_showcase.jpg)

---

## 适用主题场景

| 主题类型 | 微观意象示例 | 宏观地平线示例 | 底部宋体字幕建议 |
|---|---|---|---|
| **城市与文旅风物** | 器皿釉面、地道小吃、茶汤蒸汽、雕花细节 | 山脊云海、古桥拱顶、传统民居屋檐、现代展馆 | 推荐开启（`地标 · 意象`） |
| **品牌与硬件发布** | 金属倒角、织物纹理、光学镜片、表盘弧肩 | 现代建筑穹顶、试车场坡道、近地行星弧线 | 可选（简短工序词或留空极简） |
| **非遗手作与美食** | 揉面、窑火、拉坯双手、汤锅热气、刀工切面 | 作坊天际、梯田水埂、晒盐场、老街长廊 | 推荐开启（`器物 · 工序`） |
| **自然、科普与艺术** | 植物叶脉、矿物晶体、显微镜切片、炭笔弧线 | 冰川弧脊、海面涌浪、天文台穹顶、大气层边缘 | 可选（诗意短语或留空极简） |

---

## 时长预设与三选一配乐

| 预设档位 | 总时长 | 镜头数 | 总帧数 (24fps) | 适用场景 |
|---|---|---|---|---|
| `15s`（紧凑版） | `~15.0s` | `22` 镜 | `360f` | 单品预告、单一工艺、古镇或轻量社交传播 |
| **`24s`（经典 Opus 5.5）** | `24.04s` | `36` 镜 | `577f` | **默认推荐**：与内置 `resources/default_bgm.m4a` 1:1 严丝合缝卡点 |
| `36s`（加长全景版） | `~36.0s` | `52` 镜 | `864f` | 大都市、跨区域文旅或品牌全系回顾 |
| 自定义参考视频 | 由参考片决定 | 动态解析 | 逐帧匹配 | 使用 `--from-video` 从任意参考视频无损提取音频与切点 |

**三选一配乐路由**：
1. **使用内置默认配乐**（`resources/default_bgm.m4a`，已剥离历史元数据，开箱即用）；
2. **由 Agent 编排 / 生成新配乐**（适配 `15s` / `36s` 或指定乐器风格）；
3. **用户自带音频或参考视频**（自动对齐或提取切点时间轴）。

---

## 六阶段标准化生产管线

1. **Phase 0 · 主题调研与弹性配置**：调研主题真实意象，并与用户确认字幕风格、时长预设、配乐路线及生成工具。
2. **Phase 1 · 事实核查与分镜规划**：核查真实食材色泽、建筑结构与工艺形态，输出遵循防 AI 胶片提示词规范的 `storyboard.json`。
3. **Phase 2 · 生图/实拍扩展与像素级对齐**：生成或基于 `1536×864` 模糊侧翼画布扩图，运行 `align_dome.py` 对齐弧顶并人工目检红弧拼图。
4. **Phase 3 · 4× 超采样排版与 0 成本预演过审**：运行 `render_overlays.py` 与 `assemble_film.py --mode static`，先交付无视频点数的卡点预演片给用户确认节奏。
5. **Phase 4 · 选择性微动态与锚点质检**：暗室器物用 `light_sweep_motion.py`；流体/云雾/火焰镜头用固定机位 I2V，并经 `audit_clips.py` 质检，漂移或出现幻觉的片段自动回退至对齐静帧。
6. **Phase 5 & 6 · 成片合成与双封面交付**：执行 `assemble_film.py --mode final --verify`（校验 **0 帧切点漂移**）并生成 16:9 / 3:4 双画幅封面。

---

## 环境依赖与快速上手

### 前置依赖
- **FFmpeg & FFprobe**（已加入系统 `PATH`）
- **Python 3.10+** 及依赖包：
  ```bash
  pip install pillow numpy opencv-python
  ```
- **字体**（自动探测 Windows / macOS / Linux 系统字体，也可通过 `--en-font` / `--cn-font` 指定）：
  - 英文衬线体：`Georgia`（备选 `Times New Roman` / `DejaVu Serif`）
  - 中文宋体：`Noto Serif SC` / `Source Han Serif SC` / `STSong` / `SimSun`

### 安装与调用

通过 `skills` CLI 一键安装，或直接克隆到工作区 `.agents/skills/` / 全局 `~/.agents/skills/` 目录：

```bash
npx skills add Wexexortexort/horizon-arc-film-opus5.5
# 或直接克隆：
git clone https://github.com/Wexexortexort/horizon-arc-film-opus5.5.git ~/.agents/skills/horizon-arc-film-opus5.5
```

安装后即可向你的 AI Agent 发起自然语言指令：

> “使用 `horizon-arc-film-opus5.5`，为**【你的城市 / 品牌 / 主题】**制作一支 24 秒电影感宣传片。”

或者在本地终端独立调用核心脚本：

```bash
# 1. 初始化项目并生成 24s / 36 镜时间轴（默认附带 bgm.m4a）
python scripts/extract_cuts.py --project ./my_film --preset 24s

# 2. 对齐原始静帧到 R=2200px 凸弧并生成红弧质检拼图
python scripts/align_dome.py --project ./my_film

# 3. 渲染 4x 超采样沿弧英文与底部羽化宋体叠层
python scripts/render_overlays.py --project ./my_film

# 4. 0 点数合成静态卡点预演片
python scripts/assemble_film.py --project ./my_film --mode static --verify

# 5. 可选：为首镜暗室器物生成 0 点数光学扫光微动态
python scripts/light_sweep_motion.py --input ./my_film/assets/stills_aligned/shot_01.png --output ./my_film/assets/clips_motion/shot_01.mp4 --frames 55

# 6. 质检外部 I2V 动态片段并合成最终 1080p 24fps 成片（先压字后加胶片颗粒）
python scripts/audit_clips.py --project ./my_film
python scripts/assemble_film.py --project ./my_film --mode final --verify

# 7. 生成 16:9 与 3:4 双画幅电影封面
python scripts/build_covers.py --project ./my_film --base-16x9 <16x9底图> --base-3x4 <3x4底图> --title-en "Horizon" --title-cn "万 象 弧 线"
```

---

## 目录结构

```text
horizon-arc-film-opus5.5/
├── SKILL.md                          # Agent 核心执行规范与质量门禁
├── README.md                         # 中文说明文档（默认）
├── README.en.md                      # 英文说明文档
├── examples/                         # 视觉示例图集
│   ├── hero_showcase.jpg             # 2×4 明暗交替多尺度风格概览
│   ├── arc_alignment_grid.jpg        # 16 镜 R=2200px 红弧对齐与亮度校验网格
│   ├── typography_grain_demo.jpg     # 沿弧衬线字 + 羽化宋体 + 35mm 后置颗粒三联示例
│   ├── light_sweep_demo.jpg          # 0 点数几何遮罩光学扫光帧序列
│   └── covers_showcase.jpg           # 16:9 横屏 + 3:4 竖屏双画幅封面示例
├── references/
│   ├── aesthetic-and-prompts.md      # 穹顶几何参数、防 AI 35mm 提示词规范与实拍扩图指南
│   ├── pacing-and-music.md           # 四档变速节奏缩放与三选一配乐路由
│   └── storyboard-schema.md          # N 镜 JSON 结构与视觉/风物事实核查清单
├── resources/
│   ├── default_bgm.m4a               # 24 秒默认配乐（已剥离来源元数据）
│   ├── default_cuts_36.json          # 经典 36 镜 / 577 帧时间轴
│   └── storyboard_template.json      # 通用主题分镜 JSON 模板
└── scripts/
    ├── extract_cuts.py               # 弹性时长预设生成 & 参考视频无损拆解
    ├── align_dome.py                 # R=2200px 像素级弧顶对齐 & 红弧拼图质检
    ├── render_overlays.py            # 4× 超采样沿弧英文 & 可选无框羽化宋体叠层
    ├── light_sweep_motion.py         # 0 点数线性光几何遮罩光学扫光
    ├── audit_clips.py                # 外部 I2V 首帧锚点误差 & 轮廓稳定性审计
    ├── assemble_film.py              # 静态预演 / 最终混合成片 & 0 帧切点漂移校验
    └── build_covers.py               # 16:9 + 3:4 双画幅电影海报封面生成
```

---

## 风格灵感与致谢

本 Skill 的视觉语法与四档加速剪辑节奏致敬 **Anthropic Claude Opus 5.5 发布宣传片** 及其触发的一系列共创极简地平线蒙太奇短片；本工程在此美学范式基础上，进一步抽象出纯 Python + FFmpeg 本地化管线、弹性节奏预设、混合微动态质检与双画幅宣发封面交付方案，方便任意主题一键复用。
