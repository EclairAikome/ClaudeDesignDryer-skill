# project-config.md — Ajinomoto Dry Foods 项目专属配置

> 流水线机制是通用的；本文件是 Ajinomoto 这个具体项目的句柄、路径、命名与进度。换项目时复制本文件改这里即可。
>
> **本文件里 `<ALL_CAPS>` 的都是占位符**，用前换成你自己的值：`<PROJECT_ROOT>`（本地项目根）、`<ARCHIVE_ROOT>`（成品归档根）、`<MOUNT_ROOT>`（喂图挂载夹）、`<DOWNLOADS>`（下载夹）、`<YOUR_DESIGN_PROJECT_ID>` / `<YOUR_CHATGPT_SESSION_ID>`（你自己的设计/会话链接）。

---

## 项目目标

为 Ajinomoto Dry Foods 做完整个 FY 的 IG post 视觉，**2026 July → 2027 March**，每月一批（约 9–10 张）。市场 = **仅新加坡（SG only）**。**自主循环已授权**：每批跑完不必等通知，直接 loop 到全部跑完（含 March 2027）。

**项目根**：`<PROJECT_ROOT>`（你的本地项目目录）

---

## 关键句柄 / URL

- **Claude Design 项目** `Ajinomoto Dry Foods Design System`：
  `https://claude.ai/design/p/<YOUR_DESIGN_PROJECT_ID>`（换成你自己的设计项目链接）
  - 经 Chrome 扩展 MCP 到达（claude.ai → 左栏 palette 图标）。
  - post = HTML，存 `posts/<sku>-<mon>26.html`；照片存 `assets/photos/<mon>26/`；挂载源夹 `<MOUNT_ROOT>/`（设计 DNA / 风格素材夹）。
- **网页版 ChatGPT（GPT Image 2 出图）** 会话 `Food Prop Photography Request`：
  `https://chatgpt.com/c/<YOUR_CHATGPT_SESSION_ID>`（换成你自己的会话链接）
- **浏览器控制**：优先 Chrome 扩展 MCP（`mcp__Claude_in_Chrome__*`）。computer-use 对浏览器只 "read"（可截图不可点）。下载卡这类需**可信手势** → 用 `mcp__Claude_in_Chrome__computer` 的 `left_click`（JS 合成 click 不触发下载）。

---

## 归档路径速查

- **成品 JPEG**：`<ARCHIVE_ROOT>\IG Calendar <Month> <Year>\Final JPEGs\<mon>-jpg\`
- **喂图用挂载夹**：`<MOUNT_ROOT>\_<mon>26-ai-photo-assets\`
- **项目内 GPT 原图**：`assets-<mon>26\`；**prompts**：`prompts-<mon>26.md`；**去背后**：`assets/photos/<mon>26/`
- **下载落点**：`<DOWNLOADS>\Ajinomoto Dry Foods Design System (N).zip`（文件名永远按项目，不按月）

**路径特例**：
- **July**：JPEG 在 `…\IG Calendar July 2026\You Know How\Final JPEGs\july-jpg\`（多一层 `You Know How`，子夹 `july-jpg` 全拼）；GPT 原图在 `…\July 2026\You Know How\July 2026\`。
- **Aug–Nov**：`…\IG Calendar <Month> 2026\Final JPEGs\<mon>-jpg\`（`aug/sep/oct/nov-jpg`）。
- **Dec/Jan/Feb…**：zip 内部结构可能是 `exports/<mon>26/`，归档到新建 `IG Calendar <Month> <Year>\Final JPEGs\<mon>-jpg\`。

---

## 命名约定

- post 文件：`posts/<sku>-<mon>26.html`（sku：`blendy` / `seri-aji` / `mayonnaise` / `blendy-vote` / `hondashi` / `tumix` / `aji-shio` / `msg` / `blendy-quiz` / `tumix-quiz`）。
- JPEG：`01-blendy-….jpg … 09-….jpg`（agent 自己编号，MSG 文件名常是 `aji-no-moto`）。
- `<mon>` = `jul/aug/sep/oct/nov/dec/jan/feb/mar`。
- 状态文件：`state-<mon>27.json`（如 `state-feb27.json`）；审计存档：`audit-deliverables.md`。

---

## FY 进度表（截至 2026-06-22）

| 月份 | 状态 | 张数 | 备注 |
|---|---|---|---|
| July 2026 | ✅ | 10 | 含 MSG Dish2 补图；客户 修订 v2 已归档（July 特例路径）|
| August 2026 | ✅ | 9 | 客户 修订已归档 |
| September 2026 | ✅ | 9 | 中秋 + 开学钩子；客户 修订已归档 |
| October 2026 | ✅ | 9 | 雨季暖食 comfort food；客户 修订已归档 |
| November 2026 | ✅ | 9 | 年末聚餐钩子；**SG-only 起点**；客户 修订已归档 |
| December 2026 | ✅ | 9 | 年末节日（SG-only 全英文）；72g MSG；zip 内部 `exports/dec26/` |
| January 2027 | ✅ | 9 | CNY 备战；复查揪出 01 blendy chip `6 PODS`→改回 `6 CAPSULES` 重导 |
| **February 2027** | ✅ | 9 | CNY 正节（团圆/捞鱼生/年菜，无猪/无 bak kwa）；复查揪出 06-tumix chip `1KG`→改 `CHICKEN STOCK` 重导。已归档 `…\IG Calendar February 2027\Final JPEGs\feb-jpg\` |
| **March 2027** | ⬜ | — | **FY 收官，未开始**。建 `state-mar27.json` 全 pending 起跑 |

> **/goal 审计**：Jul 2026 – Feb 2027 共 73 张已逐张目检全 PASS（仅 Feb-06 一处需修，已修），存 `audit-deliverables.md`。

---

## 常驻长期规则提醒（详见 rules-and-landmines.md）
- 客户 命名：`6 CAPSULES`（非 PODS）、`NO SUGAR`（非 UNSWEETENED）；投票绿=NoSugar 蓝=LessSugar；Blendy logo 无投影。
- MSG = `MSG72g.png`（不去背）。
- SG-only：overlay 全英文，无马来文 overlay，不做马来西亚节日；产品包装固有马来文可接受。
- 画布 1080×1350；lockup 锁右上角；不出现猪肉。
