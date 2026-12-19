---
name: real-music
description: 用公共领域（CC0）真乐器实录采样为视频编排配乐与无缝延长现成背景音乐：内置 40+ 件经实测校准八度与起音延迟的真实乐器（钢琴、竖琴、八音盒、钟琴、马林巴、颤音琴、木琴、小/中/大提琴拨奏与长音、跳弓、低音提琴、长笛、铜管、卡洪、军鼓、大鼓、镲片、沙锤等），支持按精确时间轴编写 Python 乐谱、按活动响度自动配平、卷积厅堂混响、宣传片高潮一刀骤停宽声场空气留白、现成曲目按拍点动态规划无缝接长，以及 6 项客观音频 QA 体检（音高校准、起音网格偏差、主旋律确认、段落响度、频段能量、单声道兼容）。当用户说「用真乐器编配乐」「做视频 BGM」「写一首带骤停的宣传片配乐」「把这首背景音乐无缝接长到 3 分钟」「用 CC0 采样做原创纯音乐」或 compose acoustic BGM / real instrument soundtrack / extend background music seamlessly 时使用。不用于：生成带人声演唱的完整流行歌曲、合成廉价电子正弦波音色模仿原声乐器。
---

# 用 CC0 真乐器录音编排视频配乐与曲目无缝接长（real-music）

**核心理念**：用 Python 代码精准写乐谱（哪件乐器、第几秒、弹哪个音、多重、停多久），再由回放引擎将每个音符替换为 **CC0 公共领域真乐器实录采样**，经活动响度配平、厅堂卷积混响、均衡与限幅导出 `-15 LUFS` 商用级 WAV/MP3，并用 6 项脚本客观量化检验——既有真乐器的呼吸质感，又能毫秒级精准控制每一拍切点与高潮骤停，彻底摆脱纯代码正弦波的塑料感与音频大模型抽卡的不可控。

下文 `<skill>` 指本文件所在目录（如不确定位置，可在 `~/.agents/skills/real-music`、`~/.claude/skills/real-music`、`.claude/skills/real-music` 或当前项目 skills 目录下查找）；Windows 上命令中的 `python3` 可换为 `py -3`。

## 硬底线

1. **只用 CC0 公共领域真乐器采样，不用正弦波/方波冒充真乐器**：内置采样源（VCSL、VSCO-2-CE、BigSoundBank 八音盒）均为 CC0 可商用免署名；追加新乐器同样只认 CC0。
2. **改曲子一律另存新编号，绝不覆盖旧版**：每次修改编曲存为 `bgm_v2`、`bgm_v3`…，保留用户听过的版本以便随时回退对比。
3. **短片配乐同一时刻只留一条在动的线**：主奏在跑高密度音型时，不要同时叠第二条跑动的副旋律或频繁换和弦；需要加厚时用同样的音在同样的时刻叠八度，低音与铺底保持长音托底。
4. **交付前必跑客观音频检查**：Agent 听不到声音，每首编曲交付前必须用 `tools/checks.py` 量出响度、主旋律命中率、起音偏差、频段与单声道兼容；每条接长曲必须核对所有接缝的高频咔哒比、响度差与波形相关系数。

## 开始之前

1. 运行环境检查：`python3 <skill>/tools/check_env.py`。有 `✗` 缺失项时把安装命令给用户，**征得同意后再安装**。
2. 首次编曲需拉取 CC0 真乐器采样（按需稀疏检出，已有自动跳过，断点可续传；若仅使用「无缝接长现成曲目」功能，**无需下载采样库**）：
   ```bash
   python3 <skill>/tools/fetch.py                 # 全部 40+ 乐器（VCSL + VSCO-2-CE + 八音盒）
   python3 <skill>/tools/fetch.py --skip-musicbox # 仅从 GitHub 拉取 VCSL + VSCO-2-CE
   ```
   支持通过环境变量 `REAL_MUSIC_SAMPLES` 指向公共采样目录，避免多个项目重复下载。
3. 查看本机已就绪乐器与精确音域：`python3 <skill>/tools/instruments.py`。

## 工作流 A：编写一首新配乐（长片 / 主题曲）

乐器总表见 `references/instruments-catalog.md`，编配与混音法则见 `references/arranging-rules.md`。

1. **定情绪、调性与段落结构**：
   - 先和用户对齐时长、速度（常见 108–126 BPM）、核心情绪（温暖叙事 / 轻快科普 / 庄重史诗 / 极简科技）以及是否需要配合画面章节停顿；
   - 段落按「前奏 → 主题 A → 加编制 B → 副歌 C → 对比段（换长笛/钢琴喘口气）→ 升调副歌 → 尾声」规划，每段换编制，避免一条分解和弦弹满全片。
2. **编写乐谱脚本**：
   - 复制 `<skill>/examples/acoustic_theme.py` 修改；
   - 使用 `<skill>/tools/patterns.py` 的现成伴奏型（`Song`、`melody`、`harp_arp`、`piano_comp`、`bass_line`、`pizz_bounce`、`string_pad`、`answer`、`drums`），支持中文乐器名与英文别名；
   - **音区规矩**：伴奏不侵入主旋律音区（给 `harp_arp` 传 `top=` 压低音区）；低音放在大字组一带；垫在口播人声下的配乐避免 1–4 kHz 过度拥挤。
3. **渲染输出（带分轨与旋律清单供检查）**：
   ```bash
   python3 my_score.py out/bgm_v1 --stems
   ```
   输出 `out/bgm_v1.wav`（24bit）、`out/bgm_v1.mp3`（320k）、`out/bgm_v1.notes.json` 与 `out/bgm_v1-stems/`。
4. **必跑客观检查（`references/extend-and-qa.md` 查看完整合格线）**：
   ```bash
   python3 <skill>/tools/checks.py melody out/bgm_v1.wav --notes out/bgm_v1.notes.json --lo 60 --span 24
   python3 <skill>/tools/checks.py timing out/bgm_v1-stems/钢琴.wav --bpm 120 --start 0.25
   python3 <skill>/tools/checks.py sections out/bgm_v1.wav --sec 前奏=0-4 主题=4-12 副歌=20-28
   python3 <skill>/tools/checks.py bands out/bgm_v1.wav
   python3 <skill>/tools/checks.py mono out/bgm_v1.wav
   ```
   不达标就调乐谱或 `finish()` 的 `targets`（各轨相对目标 dB）并存为 `bgm_v2` 重渲；检查完毕删除临时的 `-stems/` 目录节省空间。

## 工作流 B：高节奏宣传片骤停配乐（15–30 秒）

适合品牌发布片、几何匹配剪辑短片（如配套使用 `claude-promo`）：

1. 复制 `<skill>/examples/promo_cliff_drop.py` 修改；
2. 遵循五条声学法则（详见 `references/arranging-rules.md`「短片骤停配乐」）：
   - **零前奏三音动机**（从大调 1/2/3/5 级挑 3 音在 4 拍小节内错位循环，如 `F# → E → A`）；
   - **单色稳底盘 + 同一时刻只留一条在动的线**（慎用小提琴跳弓在高音区长时间领奏以免刺耳，优先三角钢琴、马林巴、竖琴）；
   - **单向暗推**（密度递进 + 大提琴/低音提琴持续根音气压升高 + 后段高八度暖弦乐拉亮）；
   - **调用 `mixdown.finish_promo_drop()`**：在片名切点 `t_drop` 15ms 干脆切断全部节奏与低音，自动保留 `> 520 Hz` 宽声场厅堂空气泛音悬停至 `t_return`，再切入低暗根音 + 初心三音动机回眸闭环；
   - 自动导出 `meta.json`（含实测高潮/留白落差 dB 与 `recommended_cut_points_sec`），核对落差 `≥ 15 dB`。

## 工作流 C：把现成曲子无缝接长到指定时长（无需采样库）

当用户提供了一首喜欢的现成 BGM 但比视频短时，使用拍点网格动态规划重排原曲段落（不变速、不变调、不合成新音符）：

1. 先跑 `--plan-only` 查看拍点稳定性、回跳次数与各段长度：
   ```bash
   python3 <skill>/tools/extend_track.py input.wav out/bgm_extended.wav --target 240 --plan-only
   ```
   - 当目标时长是原曲的 3 倍以上时，务必加大 `--min-loop 160`（甚至 `320`）与 `--max-reuse 3`，防止只把短短 30 秒反复循环十几遍。
2. 方案合理后再去掉 `--plan-only` 实际渲染，并输出 `--report out/seams.json`：
   ```bash
   python3 <skill>/tools/extend_track.py input.wav out/bgm_extended.wav --target 240 --report out/seams.json
   ```
3. 核对接缝体检输出：高频比 `> 1.5x` 或前后响度差 `> 4 dB` 的接缝会标出提醒，连同波形相关系数偏低的接缝一并提示用户人工试听确认。提醒用户确认原曲本身具备发布平台允许的版权授权。

## 追加新 CC0 乐器

VCSL / VSCO-2-CE 仓库内还有木琴、管钟、立式钢琴、单簧管、双簧管等更多 CC0 乐器：
1. `python3 <skill>/tools/fetch.py --add VCSL "<相对路径>"`
2. 在 `tools/instruments.py` 登记（`octave_fix` 先填 `0`）；
3. 跑 `python3 <skill>/tools/checks.py calibrate <新乐器名>` 按实测值修正 `octave_fix` 与 `nudge`。

## 文件索引

| 路径 | 用途 |
| --- | --- |
| `tools/check_env.py` | 检查 Python、ffmpeg、音频库与采样目录状态（只查不装） |
| `tools/fetch.py` | 从 GitHub 稀疏拉取 CC0 真乐器采样（VCSL + VSCO-2-CE + BigSoundBank 八音盒） |
| `tools/sampler.py` | 48kHz 真乐器采样回放、变调、起音裁剪、厅堂卷积混响、RBJ EQ、内置 BS.1770 LUFS 回退 |
| `tools/instruments.py` | 40+ 件实测校准 CC0 乐器登记表（支持中文名与英文别名） |
| `tools/patterns.py` | `Song` 节拍容器与常用原声伴奏型（分解和弦、切分钢琴、贝斯线、拨奏弦乐、铺底、原声鼓组） |
| `tools/mixdown.py` | `finish()` 常规整曲混音 + `finish_promo_drop()` 短片悬崖骤停宽声场留白混音 |
| `tools/checks.py` | 6 项客观检查：`calibrate` / `timing` / `melody` / `sections` / `bands` / `mono` |
| `tools/extend_track.py` | 拍点网格 DP + 波形对齐交叉淡化：现成 BGM 无缝接长引擎 |
| `examples/` | 原创 32s 温暖原声示范曲（`acoustic_theme.py`）与 20s 宣传片骤停示范曲（`promo_cliff_drop.py`） |
| `references/` | 乐器总表、编配与混音法则、无缝接长与 QA 合格线 |
| `教程.md` | 给非程序员创作者看的零门槛实操指南与提示词卡 |
