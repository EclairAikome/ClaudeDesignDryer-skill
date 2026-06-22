# resilience-and-state.md — 求生协议详解 + 防故障基建 + 状态机续跑

> 这是无人值守自动循环的保活层。SKILL.md §0 是常驻精简版；本文件是详解与续跑全文。

---

## 为什么需要这一层（故障背景）

历史故障：自动会话偶尔把一个**工具调用序列化成字面文本**（出现杂字 `court`/`count` 紧贴 `<invoke>`、或泄漏裸 `<invoke …></invoke>`，没有真实 tool_use）→ harness 什么都没跑 → run 静默死亡。

**经验基线**（扫真实 transcript）：该 bug 实测触发 **8 次**，全部落在 **155k–430k tokens** 上下文区段；连一个极小的 `screenshot` 调用都在 159k 处被序列化——所以**长上下文是主轴**，payload 大小是次因。`malformed_rate` ≈ 0.15% 的 assistant 轮。

---

## §0 求生协议（每轮适用 · 第一道防线）

1. **工具调用绝不能写成文本。** `<invoke>` / `<function_calls>` / 工具名 / 任何调用语法都不许当散文打出来。工具调用只有以**真实调用**发出才有效。发现自己正要把调用标签打成文字 → 停下，改发真实调用。
2. **任务没完成就不要空轮结束。** 还有活时每轮以「一个真实工具调用」或「一句明确 STOP（批次完成 / 受阻需主人：原因）」收尾。空轮 = 失败，不是暂停。
3. **发送前自检。** 这轮要做动作吗？是的话以真实调用发出了吗？打算做却没发出 → 现在补发。
4. **从空轮/畸形轮恢复。** 上一轮没产生工具调用但任务没完（泄漏/乱码的调用、`court`/`count` 杂字）→ 当 no-op，**静默重发上一个该发的调用**。别复述、别道歉、别叙述。
5. **大段 JS 别内联。** ChatGPT 抓图走 `scripts/capture.js` 的 `window.__cap`（一行短调用），别把 ~30 行 JS 塞进 `javascript_tool`（畸形序列化高发区）。

---

## 5 层防故障基建（项目内已装，均 additive / fail-open / 可逆）

1. **Layer 1 看门狗+检测器** = `.claude/settings.json`（Stop hook）+ `.claude/hooks/turn_guard.ps1`。每轮检查最后一条 assistant 消息：若匹配畸形签名（`court`/`count` 贴 `<invoke>` + 真实 `<invoke name="…">` + 文本以 `</invoke>` 收尾，三者齐备）→ 写 `MALFORMED_CALL_ALERT.txt` + 弹窗，并 **block 本次停机、喂回「请用真实调用重发」**，让循环自愈。连续自愈上限 3 次。**fail-open**：脚本任何异常都退化为放行。
   - **关键性能修复**：看门狗 tail-read 必须 O(1MB) seeked FileStream——`Get-Content -Tail` 是 O(file)，在 230MB live transcript 上花 23.8s 爆 hook 超时→被杀→fail-open→失去保护（bug 正因此复发过）。现读最后 1MB（230MB 上 894ms）+ 剥 BOM。
2. **Layer 2 上下文结构**：CLAUDE.md 精简（§0 求生协议 + CURRENT STATE 块），细节移到 `PIPELINE-REFERENCE.md`（按需加载）。**本 skill 即是这套知识的可复用封装。**
3. **Layer 3 状态机**：每批 `state-<mon>27.json`（源真相）+ `scripts/state-template.json` + 续跑手册（见下）。
4. **Layer 4 外置 JS** = `scripts/capture.js`（`window.__cap.end/grab/btn`）——每标签注入一次，之后抓图是一行短调用。自卫 reload（`no-cap` → 重注入）。
5. **Layer 5 验收**：`tools/malformed_scan.ps1` 扫 transcript 统计 `malformed_rate`；`RESILIENCE-VERIFICATION.md` 记验收口径。每批后重跑，目标 = 0 起因于畸形轮的 run 死亡。

> **运维**：hooks 会热重载，但对 200MB+ 臃肿会话，正确动作是**在项目里 Start a new chat**（加载 hook + 小而快的 transcript + 重置导致 bug 的上下文膨胀），再按续跑手册从 `state-<mon>27.json` 恢复。
> **重测**：`powershell -NoProfile -ExecutionPolicy Bypass -File tools\malformed_scan.ps1`。

---

## 上下文预算 = 500k（主人定规则）

长上下文易诱发畸形轮，但主人明确要求：**同会话硬跑到底，不要因上下文原因停下来 checkpoint / 交接**。自 `/compact`（或让 harness 自动摘要）**只在逼近 ~500k tokens 时**触发。CLAUDE.md §0b 旧的「软 120k / 硬 160k → 新开 chat」数字**对本工作流作废**，被 500k 预算取代。每步仍更新状态文件，使任何 compaction 无损。

---

## 状态机续跑手册（任何静默中断后照此恢复）

每批一个 `state-<mon>27.json` 是该批**单一真相**；每轮一小步、做完即就地写一笔；模板 = `scripts/state-template.json`。状态词表：`pending → in_progress → done → verified`（+ `n/a`）。`done`=动作跑了；`verified`=磁盘证据已 Read 核对。**只有 verified 才放行下一步**。

**重启 / 畸形轮 / 会话中途断开后：**
1. **Read `state-<mon>27.json`**。缺失则该批早于状态机——回退看进度表 + 从 `assets-<mon>27/`、Downloads、S: 反推。
2. **对账（信磁盘不信 JSON）**：每个 `verified` 行确认其路径文件存在、`blob_size` 对得上；`export` 确认 zip 在 Downloads、S: 归档夹存在。声称 verified 但文件不在 → 降级为 `pending` 重做。
3. **找 Step0→A→B→C→D→E→F 第一个非 `verified` 步骤**（Step0 = 风格 skill 已关联 Design system + 写入其 CLAUDE.md）；C/D 内找第一张 `gen`/`keyed` 非 `verified`/`n/a` 的图。
4. **正好从那里继续**，一小步一轮，每轮写状态。
5. **绝不整批重来**。已出的图、已键的 cut、已在的 zip 都复用。
6. 全部 `verified` 且 `export.archived_to` 已填 → 按自主循环开下一月（建 `state-<下月>27.json` 全 `pending`）。
