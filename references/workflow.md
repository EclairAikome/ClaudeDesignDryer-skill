# workflow.md — 六步流水线逐步详版 + 血泪坑

> SKILL.md 是总览；本文件是「怎么真正跑每一步」。开始一个新批次或某步出问题时再读。

---

## 步骤 0 — 预检：把 distilled artwork style skill 关联给 Design system（开 A 前必做）

**这是开整条 workflow 的硬前提，没过别开 A。**

频道有一份**专属视觉风格 skill**——从 ASG IG Dry Food Channel 过往所有 post 蒸馏而成，即 GitHub repo `EclairAikome/Grillllll-More-`（= 本地 skill `dryfood-ig-visuals`；单一真相 = 其 `references/style-guide.md`；配套拷贝在本 skill `distilled-artwork-style-skill/`）。Claude Design 必须**实时遵守**它，做法是把 Design system **关联到这个 GitHub repo**，Design agent 就能自动读取 repo 内容并调用。

**预检/实施步骤：**
1. **确认关联**：`Ajinomoto Dry Foods Design System` 已关联 GitHub repo `EclairAikome/Grillllll-More-`。未关联 → 先关联（Design 关联 GitHub skill repo 后会自动读取并调用其中内容），再继续。
2. **确认写入 CLAUDE.md**：主人已在 Design 会话里要求 agent「做任何设计都严格遵守该 skill，并把 skill 全部内容写进 CLAUDE.md」。确认 Design 侧 CLAUDE.md 已含该 skill（设计侧常驻遵守）。
3. **要求出图即自检**：跑 A/E 时叮嘱 Design agent——**每出/改一张就对照 style-guide 逐条自检，有违规当场汇报**。实测它会老实报告（例如某张 Blendy post 一次就被它查出破了多条硬规则并逐条列出）。把它报告的违规当 TODO 修掉再放行。
4. **预检结论写进状态文件**：在 `state-<mon>27.json` 里记一笔「Step0 风格 skill 已关联 + CLAUDE.md 已写入 = verified」，再开 A。

> 注意：Design 侧是经 **repo 关联实时读取**，不是读本 skill 里的拷贝；所以 repo 内容更新会自动带到 Design，而本 skill `distilled-artwork-style-skill/` 的拷贝需在更新 skill 时手动同步。

---

## 步骤 A — 让设计 agent 出半成品

在 Claude Design chat 发指令：为各 SKU 各出一张新 IG post 半成品 + 1–2 张互动型（vote / quiz），存为 `posts/<sku>-<mon>26.html`。指令写清：
1. **variety matrix** 对过往所有月份轮换，相邻不重复 archetype + 颜色；
2. **季节钩子**（SG-only：年末聚餐、学校假期、CNY、Deepavali 中性英文等；**不做马来西亚专属节日**）；
3. 每个照片占位符写清需要什么照片（hero edge-bleed 或 prop cut-out）；
4. 品牌 frame 不动、lockup 锁右上角。

完成后让 agent 给出**占位符照片需求清单**（每张要什么菜/角度/背景、hero 还是 cut-out）。

**agent 在标签页内执行**：忙时标题带 ✶、CPU 占满、CDP 截图/取文本会超时——**正常，多等，别关标签**（关=中断，补救点 Resume）。

---

## 步骤 B — 写 gpt-image-2 prompts

按需求清单逐张写 prompt，存 `prompts-<mon>26.md`。语法（详见 `gpt-image-2` skill）：**Intent→Scene→Subject→Details→Text→Style→Constraints**，用规格语言不用赞美词。两类：
- **hero**（全出血，portrait 2:3，无品红背景）：edge-bleed，角落/某条带留暗留空给文字层叠加。**默认会出正方形——prompt 开头强调** `IMPORTANT: generate as a VERTICAL PORTRAIT image, 2:3 aspect ratio (1024x1536, taller than wide), NOT square.`
- **cut-out**（去背，square 1:1）：背景 `solid flat chroma-key magenta #FF00FF, completely even, no gradient, no shadow on the background, no table`；主体居中留边。
- 通用 Constraints：`no text, no logos, no watermarks, no hands, no people, no drop shadow on the magenta`，按需加 `halal - no pork`。

**Prompt 坑点（务必规避）**
- 模型偶尔无视品红、返回**黑色背景**——不可用，重发并强调 "the ENTIRE background must be #FF00FF, no black"。
- **透明玻璃杯**会透出品红（粉色把手/杯沿），**大量蒸汽**会被键成紫色雾——cut-out 优先**不透明陶瓷器皿** + "minimal steam"；要冰饮就用透明杯（深色液体盖住染色）。

---

## 步骤 C — 网页版 ChatGPT 出图（无需 API key）

1. chatgpt.com 输入框贴 prompt（CDP `type` 在 30s "超时" 但文字总会落地——**放大确认 composer 里是你要的那段**再点发送箭头）。
2. 出图 2–7 分钟；卡住时（>8 分钟占位符还在 / 「已停止思考」）**重发同一条 prompt**（已验证可恢复）。判断卡住前先滚到底 + 截图（DOM 懒加载）。
3. **下载被 Chrome 多下载策略挡**（约 2 个文件后 `<a download>` 失效）→ 走**剪贴板路线**，且**优先用 `scripts/capture.js` 的 `window.__cap`**（防大段内联 JS 被序列化成文本）：
   - 每标签页**注入一次** `capture.js` 内容 → 返回 `'cap-installed'`。
   - 每张只用短调用：`await window.__cap.end()`（滚底）、`await window.__cap.grab()`（重编码 PNG 暂存 `window.__dlBlob`，回 `{w,h,size}`）、`window.__cap.btn()`（注入左上角绿色 CP 按钮）。
   - 用 `mcp__Claude_in_Chrome__computer` 的 `left_click` 点 CP 按钮（CDP 点击=可信手势）→ 按钮内 `navigator.clipboard.write([new ClipboardItem({"image/png": window.__dlBlob})])`。
   - 跑 `powershell -File scripts/save_clip.ps1 -Dest <file.png>`（STA，无损读 "PNG" 剪贴板格式存盘）。
   - **自卫**：navigate/reload/崩溃会清空 `window.__cap`；`grab()`/`btn()` 见到 `{e:'no-cap'}` 就重注入再试。
4. **每张存盘后必须 Read 验证内容**——DOM img 竞态曾抓错（抓到上一张）。每次按 `blob.size` 去重；全部出完再整体目检一次。
5. 原图存进 `assets-<mon>26/`。

**C 的血泪坑**
- ChatGPT 偶发「由于我这边发生了错误，我未能生成图片。」+ 卡死（停止按钮一直亮、composer 锁住）。恢复：**点那个停止按钮取消幽灵生成**（出现 copy/regenerate 等 idle 图标）→ 重贴同一 prompt → 发送。比 reload 更稳。
- 抓图返回值**只回尺寸数字**（W/H/size），别回 base64 或带 query 的 URL——Chrome MCP 的 `javascript_tool` 会拦「Base64/Cookie/query string data」整段返回。
- Chrome 扩展偶发瞬断（出图中），等 ~90s 一般自恢复，别急着重试。

---

## 步骤 D — chroma-key 去背

`python scripts/chroma_key.py <src.png> <dst.png>`（单文件模式）。PIL 品红键控，NEAR=60 / FAR=140 alpha 渐变；despill 把 R/B 往 G 拉。
每张键完后 **Read 目检**：背景全透明、无残留品红边、主体完整。黑底/紫雾是步骤 B 的 prompt 问题，回去重出，键控救不了。
> hero 不去背，直接复制全出血。MSG `MSG72g.png` 已是干净透明 cut-out，**不要 chroma_key**。

---

## 步骤 E — 喂图进 Claude Design + 导出

**优先挂载文件夹**（`S:\...\Bella Tan\_<mon>26-ai-photo-assets\`），但**重新授权会弹原生 Chrome File System Access 框，扩展/页面/computer-use 都点不到**，需真人点 Allow。主人不在时走**粘贴路线**：
- `powershell -File scripts/set_clip.ps1 -Src <png>`（写 "PNG" + CF_BITMAP 兜底，STA）→ 点 Design chat 输入框 → CDP `ctrl+v` → 出现附件 chip。一条消息 14 个附件验证过没问题。
- 粘贴前**先清掉输入框残留的旧附件 chip**（草稿跨刷新会留存）。
- 全部贴好后打一段**映射文本**：按附件顺序写「第 N 张 → 哪个 post 的哪个占位（hero 全出血 / 杯①②③ / ICED / HOT / cut 位…）」，加「透明 cut 直接放、不加背景投影；hero 全出血、文字层在上」「存进 `assets/photos/<mon>26/`」「全部填完后直接导出全套 JPEG 1080×1350 并报告状态」，发送。
- agent 在标签内跑：填占位 → 截图核对 → tile 拼接导出 → 给**下载卡**「Download <Month> … 9× JPEG (1080×1350)」。

**E 的血泪坑**
- **粘贴后发送前一定截图核对 composer**。剪贴板会被串改：set_text 回读对，ctrl+v 却粘出无关旧草稿（曾粘出一封请病假草稿）。不对就 `ctrl+a`→Delete 清空、重设、重粘、再核对；或干脆**映射文本走 `computer.type` 绕开剪贴板**。
- **映射文本没落进 composer**（composerLen=1）：composer 是 `contenteditable[role=textbox]`，先 JS `.focus()` 再打。
- `computer.type` 长文本可能「30s 超时」但**其实已落地**——等一下用 JS 读 composer 确认，别重复打。

---

## 步骤 F — 下载 + 归档到 S: 盘

1. 找下载卡：chat 是虚拟列表，先定位**含中文导出指令的那个滚动容器**，滚到底；`find` 拿下载卡 ref。
2. **坐标必须 JS 现算，别凭上一张截图盲点**：窗口 `innerWidth` 在 1008/1280/1512/1568 间乱跳。方法：JS 找 innerText 以 "Download" 开头、`length<80` 的元素，重导后 DOM 有多张旧+新卡，只挑视口内可见（`0<rect.top<innerHeight`）的**最后一张**；截图坐标 = `rect 中心 × (截图宽 / innerWidth)`；再 `mcp__Claude_in_Chrome__computer` `left_click` 那坐标（**可信手势，JS 合成 click 不下载**）。
3. **下载文件名永远是项目名** `Ajinomoto Dry Foods Design System (N).zip`（不是按月命名），别被骗。9 张 JPEG 约 2.4 MB，下到 `C:\Users\eclairjili\Downloads`。
4. `Expand-Archive` 到临时目录验证：zip 内结构**按月会变**（`<mon>-jpg\01..09.jpg`，或 Dec/Jan 那种 `exports/<mon>26/`），9 张全 1080×1350（System.Drawing 验尺寸 + **Read 目检 2–3 张，尤其底部 200px 不空白**）。
5. 复制到归档：`S:\SALES AND MARKETING - INTERN\Interns\Ji Li\Dry products\IG Calendar <Month> <Year>\Final JPEGs\<mon>-jpg\`（镜像已有月份结构，路径速查见 `project-config.md`）。

**F / 重导出的血泪坑**
- **导出后 renderer 常冻**（screenshot 30s 超时），但 `javascript_tool` 仍可用；`navigate` 重载项目基址解冻（聊天/下载卡云端保留）。**首次点下载卡常因 renderer 正冻而不触发**——reload→现算坐标→再点即成。
- **改图重导出会出尺寸错误 + 残图，必须每张 Read 目检**：post-kit 把 1350px 画布缩放适配窗格，默认导出会得到缩小尺寸（如 909×525）；agent 自建「固定 W×H 离屏截图 / 分条拼接」绕开，但**偶发底部那条带没渲染→下半整块纯白、产品文字全丢**。**agent 自称"像素采样已验证"不可信**——自己 Read，坏了把张号+症状发回去让它只重截那几张、验证底部 200px、再重打包（修正卡叫「… revised v2」）。
- 归档前先把旧版备份（如 `<mon>-jpg_pre-kaily-original`）再覆盖，可逆。

---

## 通用铁律
- **绝不关 Design 标签**（关=中断，出现 "the work paused"；补救：重开项目→滚到 chat→点 **Resume**）。
- 设计会话上下文累积到 ~270k+ 会明显卡顿；可在 Design 内「Start a new chat」（项目资产/文件保留，只清对话）恢复性能，agent 重读 `posts/*-<mon>26.html` 找回 variety matrix。
- `serve_assets.py`/localhost 路线**无用**：claude.ai / chatgpt.com 的 CSP 同时挡 loopback fetch 和 img，别再试。
