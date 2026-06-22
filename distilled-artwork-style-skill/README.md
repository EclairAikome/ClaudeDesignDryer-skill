# 配套：distilled artwork style skill（视觉风格 DNA · 出图前必须先关联）

这是本流水线的**风格单一真相**，从 ASG IG Dry Food Channel（Ajinomoto Dry Foods）过往**所有 post 图片**蒸馏而成。它定义这个频道长什么样——画布、字体、配色、图层栈、六大 layout archetype、variety matrix。

- **GitHub repo**：`EclairAikome/Grillllll-More-` → `https://github.com/EclairAikome/Grillllll-More-.git`
- **本机同一份**：Claude Code skill `dryfood-ig-visuals`（`~/.claude/skills/dryfood-ig-visuals/`，其 git remote 即上述 repo）。
- **单一真相文件**：`style-guide.md`（本目录已附一份拷贝，供编排/审计时查阅）。

---

## ⚠️ Step 0 预检（开 workflow 之前的硬前提，必须先确认）

本流水线**步骤 A 之前**，**必须确认 Claude Design 的 `Ajinomoto Dry Foods Design System` 已关联到上面那个 GitHub repo**，这样 Design agent 会**自动读取 repo 内容、并在每次设计时严格遵守它**。

确认/实施方式：
1. **关联**：Claude Design system 关联到 GitHub repo `EclairAikome/Grillllll-More-`（关联后 Design 能自动读取并调用 repo 内的 skill）。
2. **写入 CLAUDE.md**：主人已让 Design system 把该 skill 的**全部内容写进它自己的 CLAUDE.md**（设计侧常驻，每次设计都遵守）。
3. **自检汇报**：让 Design agent 每出一张就**对照 style-guide 自检**，有违规当场汇报——实测它会老实报告（例如某张 Blendy post 破了多条硬规则，它逐条列出）。

> **预检没过（未关联 / CLAUDE.md 没写入）→ 不要开 workflow**，先把关联补上再跑步骤 A。否则 Design agent 出的半成品不保证遵守频道风格。

---

## 与 `dryfood-ig-visuals` 的关系（别搞混）

`dryfood-ig-visuals` 这个 skill 含**两部分，命运不同**：

1. **`style-guide.md` = 视觉 DNA** → **仍然生效、权威**。本流水线和 Claude Design 共同遵守的风格真相，就是它。
2. **Pillow 渲染引擎（`scripts/render_post.py` + `specs/` + `assets/fonts/`）= 旧执行路线** → 已被 **Claude Design 网页流水线**取代，本流水线**不用**。

所以「dryfood-ig-visuals 是前身」这句话**只对渲染引擎成立**；它的**风格指南是活的**。

本目录的 `style-guide.md` 拷贝供**我（编排/审计时）**查阅；Design system 侧是通过 **repo 关联实时读取**的，不是读本拷贝——所以 repo 内容更新后，关联会自动带过去，本拷贝需手动同步（更新 skill 时记得一起更）。
