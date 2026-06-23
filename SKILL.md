---
name: ig-design-pipeline
description: "**仅批量/整月**用 Claude Design + 网页版 ChatGPT 流水线创作 Instagram 图片时调用（单张一次性 post 不走本 skill）。六步 A→F：设计半成品→出图→去背→喂图填占位→导出 1080×1350 归档；网页订阅 quota 免费出图。开跑前须确认 Design 已关联风格 skill repo。含求生协议、客户雷区、SG-only 规则、状态机续跑。主用于 Ajinomoto 月度 IG 日历（7 SKU）。"
license: MIT
compatibility: claude-code
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - PowerShell
  - Glob
  - Grep
---

# ig-design-pipeline — Claude Design × 网页出图 的 IG 批量出图流水线

> **⚠️ 调用即告知（每次激活第一件事）**：本 skill 一旦加载，**先用一句中文明确告诉主人**——
> 「已调用 `ig-design-pipeline` skill（Claude Design IG 出图流水线），按六步 A→B→C→D→E→F 跑」——
> 然后再开始干活。不要默默执行。

这套 skill 把**当前实际在用**的 IG 视觉生产线固化下来：在 **Claude Design 网页**让设计 agent 出半成品，去**网页版 ChatGPT**（GPT Image 2）出食材图，**品红去背**后**粘贴喂回 Design** 填占位，最后导出 **1080×1350 JPEG** 归档。无人值守自动循环，靠求生协议 + 状态机保活。

> **触发门槛（三向边界，判断标准 = 要不要为一整批/一个月的多张 post 跑 A→F）**：
> - **批量 / 整月日历 / 流水线出图 → 本 skill。** 这是唯一该触发的情形。
> - **单张、一次性的成品 IG post（含品牌排版）→ `dryfood-ig-visuals`**（本地 Pillow 渲染那套），不是本 skill。
> - **只是要生成/改一张图，不涉及 Claude Design 编排 → `gpt-image-2`**，也不是本 skill。

> **网页出图是刻意选择（成本）**：步骤 C 用网页版 ChatGPT 的 **GPT Pro 订阅 quota 出图 = 免费**；走付费 API 一张约 **0.2 USD**。所以**默认且长期走网页路线**，不是缺 API key 的权宜之计。详见下方「调用其它 skill」。

**与其它 skill 的关系**：
- `dryfood-ig-visuals`（= GitHub `EclairAikome/Grillllll-More-`）= **distilled artwork style skill / 频道视觉 DNA**。它的 `references/style-guide.md` 是**活的、权威的风格单一真相**，Claude Design 必须遵守它（见下方 Step 0 预检）。注意：它的 **Pillow 渲染引擎**那部分才是被取代的旧路线，**风格指南没被取代**。配套拷贝在 `distilled-artwork-style-skill/`。
- `gpt-image-2` = 写出图 prompt 的语法手册（步骤 B 配套），需要 prompt 语法/尺寸表时**读它的文件**（不是 Skill 调用）。
- 本 skill = **端到端 Claude Design 网页流水线**（编排层），是当前主线。

> **跨 skill 的调用时机与坑** → 见下方「调用其它 skill 的时机与注意事项」，跑图前务必扫一眼。

---

## §0 求生协议（最先读，每轮适用 · 无人值守保活第一道防线）

这是自动循环，没人救卡住的 turn。保护这条 run：

1. **工具调用绝不能写成文本。** 永远不要把 `<invoke>`、`<function_calls>`、工具名当散文打出来。工具调用只有以**真实调用**发出才有效。发现自己正要把调用标签打成文字 → **停下，改发真实调用**。
2. **任务没完成就不要空轮结束。** 还有活时每轮必须以「一个真实工具调用」或「一句明确 STOP（批次完成 / 受阻需主人：原因）」收尾。「这轮什么都没发生」是失败。
3. **发送前自检。** 收尾前问：这轮要做动作吗？是的话以真实调用发出了吗？打算做却没发出 → **现在补发**。
4. **从空轮/畸形轮恢复。** 上一轮没产生工具调用但任务没完（泄漏的 `<invoke>`、`court`/`count` 杂字）→ 当 no-op，**静默重发上一个该发的调用**。别复述、别道歉。
5. **大段 JS 别内联。** ChatGPT 抓图走 `scripts/capture.js` 的 `window.__cap`（一行短调用），不要把 ~30 行 JS 塞进 `javascript_tool`（畸形序列化高发区）。

> 项目里另有 Stop-hook 看门狗 `.claude/hooks/turn_guard.ps1` 兜底，但**自守 §0 才是第一道防线**。详见 `references/resilience-and-state.md`。

---

## Step 0 预检 —— 开 workflow 前必须确认（硬前提）

**步骤 A 之前**，先确认 Claude Design 的 `Ajinomoto Dry Foods Design System` **已关联到风格 skill 的 GitHub repo** `EclairAikome/Grillllll-More-`（= distilled artwork style skill = 频道视觉 DNA）。关联后 Design agent 会**自动读取 repo 内容、每次设计都严格遵守 style-guide**。

预检清单（**没过就别开 A**，先补关联）：
1. ☑ Design system **已关联** GitHub repo `EclairAikome/Grillllll-More-`（Claude Design 能自动读取并调用 repo 内 skill）。
2. ☑ 主人已让 Design system 把该 skill **全部内容写进它自己的 CLAUDE.md**（设计侧常驻遵守）。
3. ☑ 跑 A 时叮嘱 Design agent：每出一张就**对照 style-guide 自检**，有违规当场逐条汇报（实测它会老实报，例如某张 Blendy 破了多条硬规则）。

> **环境前提**：Chrome 扩展 MCP（`mcp__Claude_in_Chrome__*`）+ computer-use 必须可用——步骤 C/E/F 的出图抓取、粘贴喂图、下载卡可信点击全靠它们；浏览器只读（不可点）就跑不动。`allowed-tools` 只列了文件/脚本工具，这两个浏览器能力是**隐性硬前提**。

> 配套的 `style-guide.md` 拷贝 + 关联说明在本 skill 的 `distilled-artwork-style-skill/`（供我编排/审计时查阅；Design 侧是经 repo 关联实时读取，不是读这份拷贝）。

---

## 六步流水线总览（A→F · 详步见 `references/workflow.md`）

| 步 | 名称 | 一句话 | 产物 |
|---|---|---|---|
| **A** | 设计出半成品 | Design chat 让 agent 为各 SKU 出 1 张 post + 1–2 张互动（vote/quiz），variety matrix 轮换、相邻不重复，给**占位符照片需求清单** | `posts/<sku>-<mon>26.html` |
| **B** | 写 prompts | 按清单逐张写出图 prompt（Intent→Scene→Subject→Details→Text→Style→Constraints）。hero=全出血 2:3 无品红；cut-out=品红 `#FF00FF` 平涂去背 | `prompts-<mon>26.md` |
| **C** | ChatGPT 出图 | 贴 prompt→发送→等 2–7 分钟（卡>8 分钟重发同条）→走 `capture.js` 抓图+CP 按钮可信点击+`save_clip.ps1`→**每张 Read 验证 + blob.size 去重** | `assets-<mon>26/` 原图 |
| **D** | 去背 | `python scripts/chroma_key.py <src> <dst>`；每张 Read 目检（全透明、无品红边、主体完整） | `assets/photos/<mon>26/` |
| **E** | 喂图+导出 | `set_clip.ps1`→Design chat `ctrl+v` 贴附件（先清旧 chip）→打**映射文本**（第 N 张→哪个占位）+「存盘、导出全套 1080×1350 JPEG」→ agent 填占位+导出，给**下载卡** | Design 内填好 + 下载卡 |
| **F** | 下载+归档 | 可信点击下载卡→Downloads 的 `…(N).zip`→`Expand-Archive` 验证 9 张全 1080×1350（**Read 目检底部 200px 不空白**）→复制到 S: 归档路径 | S: 盘成品 JPEG |

> **节奏**：一步一轮、做完即写状态文件；**只有 `verified`（磁盘 Read 核对过）才放行下一步**。

---

## 硬规则（每批必守）

- **画布 1080×1350（4:5）**，绝不正方形。
- **Ajinomoto lockup 锁死右上角**，位置/大小不可动。
- **Halal：不出现猪肉**（牛排=beef，汤=鸡）。
- **variety matrix**：每个 SKU 相对自己过往月份轮换；相邻 post 之间 archetype + 背景色**不重复**（≥3 轴不同）。
- **产品名/chip 不得遮挡产品**（瓶身/瓶盖/包装）；水印不压产品包。
- **客户 命名雷区**（逐张 Read 核对，agent 易默认错）：Blendy chip = `6 CAPSULES`（不是 PODS）、`NO SUGAR`（不是 UNSWEETENED）；投票/胶囊色 **绿=No Sugar、蓝=Less Sugar**；Blendy logo **无 drop-shadow**；MSG 用 **72g sachet**（`MSG72g.png`，已是干净透明 cut-out，**不要 chroma_key**）。
- **SG-only（自 Nov 2026 批次起）**：overlay 文案一律英文（中文可），不出现马来文 overlay，不做马来西亚专属节日。产品包装上**固有**的马来文（真实零售包装）可接受，只有设计叠加文字必须英文。

> 完整雷区清单 + 客户 修订历史 + SG 钩子 → `references/rules-and-landmines.md`。

---

## 调用其它 skill 的时机与注意事项

本 skill 是**编排层**，跑流水线时基本自给自足。只有三个跨 skill 接触点，**时机和坑都列死**：

### gpt-image-2 —— 步骤 B/C·「借语法，不调脚本」
- **时机**：步骤 B 写 prompt 时，**Read** 它的 `references/prompting.md` 学 Intent→Scene→Subject→Details→Text→Style→Constraints 语法和尺寸表。这是「读它的文件」，**不是** Skill 调用它。
- **⚠️ 最大的坑（成本）**：步骤 C **刻意走网页版 ChatGPT 出图**——用主人的 **GPT Pro 订阅 quota = 免费**；而 gpt-image-2 的 `scripts/gpt_image.py` 走**付费 API，一张约 0.2 USD**。所以**绝不要**为了"自动化/省事"切去跑那个脚本，那是更贵的路线。**只借它的 prompt 语法，不碰它的脚本。**
- **结论**：网页路线是**默认且长期**的正解（成本驱动），不是缺 key 的权宜。只有当网页 quota 实在不可用、且主人明确接受按张付费时，才考虑 API 脚本——默认不考虑。

### dryfood-ig-visuals（= 风格 DNA repo）—— 既是配套，又要防触发撞车
两个角色分清：
- **作为风格配套（必备）**：它的 `style-guide.md` = 频道视觉 DNA，**Step 0 预检**就是确认 Design system 已关联它的 repo（`EclairAikome/Grillllll-More-`）。这部分**始终生效**，不是"老做法"。
- **作为 Pillow 渲染引擎（旧执行路线，默认不触发）**：它还能本地纯代码渲染 post——这部分已被本流水线取代。
- **⚠️ trigger 撞车 + 批量门槛**：它的触发词（"make an IG post for <SKU>"、"dry food calendar visuals"）和本 skill 重叠。切分规则：**要批量/整月跑 A→F → 本 skill；只要单张、一次性、可复现的代码渲染 post → dryfood-ig-visuals 的渲染引擎**。拿不准就问主人走哪条，别擅自切。

### humanizer（全局常驻）—— 用本 skill 写 IG Caption 文案时必过
- **硬规则**：只要用本 skill **写 IG Caption / 配文**，交付前**必须过 humanizer**（全局 CLAUDE.md 规定 humanizer 对 IG caption 等面向人类文案始终生效）。
- 落地：**不用 em dash（— / –）**；去 AI 腔词（vibrant/tapestry/testament/delve/underscore/showcase…）；不堆三段式与"inline-header 加冒号"清单；句长有长有短；多一点具体细节、少空泛。
- post 上的 headline/tagline 是短设计文字，按品牌/客户 规则写即可；但凡是**成段的 caption 文案**，一律先 humanizer 再交付。内部跑「草稿→自审→定稿」，只给定稿。

### 不相关（跑图时不调）
`grill-me`、`market-survey`、文档类（docx/pptx/xlsx/pdf）与本流水线无交集。`skill-creator` 仅在要改本 skill 本身时用。

---

## 脚本速查（均在 `scripts/`，自包含）

```bash
# D 去背（单文件模式，最常用）
python scripts/chroma_key.py <src.png> <dst.png>     # PIL 品红键控 NEAR=60 FAR=140 + despill

# C 抓 ChatGPT 出图：每标签页注入一次 capture.js，之后短调用
#   await window.__cap.end()   滚到底
#   await window.__cap.grab()  重编码成 PNG 暂存 window.__dlBlob，回 {w,h,size}
#   window.__cap.btn()         注入左上角绿色 CP 按钮 → computer left_click（可信手势）写剪贴板
powershell -File scripts/save_clip.ps1 -Dest <file.png>   # STA，剪贴板 PNG 存盘

# E 喂图进 Design
powershell -File scripts/set_clip.ps1 -Src <png>          # STA，PNG 进剪贴板 → Design chat ctrl+v
```

- **可信点击**：Design 内下载卡 / 任何 React onClick **必须**用扩展 `mcp__Claude_in_Chrome__computer` 的 `left_click`，JS 合成 click 无效。
- **STA 剪贴板**：图片用 `set_clip.ps1`/`save_clip.ps1`；**文本**走 `powershell -STA … Clipboard::SetText` 从文件读 UTF8 再设并回读（非交互 `Set-Clipboard` 不可靠）。
- **别关 Design 标签**（关=中断 agent，补救点 Resume）。

---

## 状态机续跑（任何静默中断后照此恢复 · 详见 `references/resilience-and-state.md`）

每批一个 `state-<mon>27.json`（源真相，模板 `scripts/state-template.json`）。中断后：
1. Read 该状态文件；**对账信磁盘不信 JSON**（声称 verified 但文件不在 → 降级重做）。
2. 找 Step0→A→F 第一个非 `verified` 步骤（Step0=风格 skill 已关联 Design；C/D 内找第一张非 verified 的图），**正好从那里继续**。
3. **绝不整批重来**，已出的图/已键的 cut/已在的 zip 都复用。
4. 全部 `verified` 且已归档 → 按自主循环开下一月（建 `state-<下月>27.json` 全 pending）。

> 状态词表：`pending → in_progress → done → verified`（+ `n/a`）。`done`=动作跑了；`verified`=磁盘证据 Read 核对过。

---

## 按需读取索引（不要预加载，到那一步再 Read）

| 需要 | 读这个 |
|---|---|
| 每步详细操作 + 血泪坑（黑底/品红失效、renderer 冻结、下载卡坐标现算、剪贴板被串改…） | `references/workflow.md` |
| 完整 客户 7 条雷区 + 修订历史 + SG-only 规则 + 长期规则 | `references/rules-and-landmines.md` |
| 求生协议详解 + 「工具调用写成文本」防故障基建 + 状态机续跑全文 | `references/resilience-and-state.md` |
| Ajinomoto 项目专属：7 SKU、Design/ChatGPT 句柄 URL、归档路径、命名约定、FY 进度 | `references/project-config.md` |
| 频道视觉 DNA / 风格单一真相（画布·字体·配色·图层栈·6 archetype·variety matrix）+ Step 0 关联说明 | `distilled-artwork-style-skill/style-guide.md` + `…/README.md` |
| 出图 prompt 语法/尺寸表/反模式 | `gpt-image-2` skill 的 `references/prompting.md` |
