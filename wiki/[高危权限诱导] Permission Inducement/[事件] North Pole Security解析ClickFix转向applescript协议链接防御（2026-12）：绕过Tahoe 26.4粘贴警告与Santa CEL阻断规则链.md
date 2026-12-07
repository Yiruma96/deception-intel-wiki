# [事件] North Pole Security 解析 ClickFix 转向 `applescript://` 协议链接防御（2026-12）：绕过 Tahoe 26.4 粘贴警告与 Santa CEL 阻断规则链

- **追踪批次**：`Hop-185B`
- **涉及地区**：全球（macOS Tahoe 26.4+ 企业与 Santa 终端防护生态）
- **披露/更新时间**：2026-12-06
- **§0 准入自检**：符合 §0：深入拆解 ClickFix 借 `applescript://` URL Scheme 唤起 `com.apple.ScriptEditor2` 预填 `curl | zsh` 绕过 Tahoe 26.4 粘贴警告的交互机制，并给出 Santa 2026.9+ CEL 进程血缘标注阻断规则及 `AppleScriptObjC`/`tell Terminal` 两种残留绕过边界。

## 1. 机制与诱骗面综述

2026 年 12 月 6 日，North Pole Security 在 Santa Advent 2026 技术专栏中深度剖析 ClickFix 迁移至 `applescript://` 协议链接的攻防对抗细节。面对 macOS Tahoe 26.4+ 对 Terminal 可疑粘贴的拦截，攻击者利用“释放磁盘空间”假网页的 Execute 按钮触发 `applescript://` 链接，直接拉起 `Script Editor`（签名标识 `platform:com.apple.ScriptEditor2`）并预填 `curl | zsh` 下载 Atomic Stealer，全程零粘贴警告。专栏提供了可直接落地的 Santa 2026.9+ CEL 进程标注规则：为 `ScriptEditor2` 及其子进程打上 `script-editor` 标签并精准阻断携带该标签的 `platform:com.apple.curl`（或对非研发终端直接拉黑 `ScriptEditor2`），同时前瞻性指出脚本仍可能借 `AppleScriptObjC`（`NSData` 进程内下载）或 `tell application "Terminal"` 绕过单一 `curl` 规则的边缘路径。

## 2. 端侧四阶段交互链

1. **入口诱骗（`applescript://` 协议按钮替代复制粘贴）**：钓鱼页以“清理磁盘空间”为饵，将恶意命令编码在 `applescript://` 协议链接中绑定至“Execute”按钮。
2. **无粘贴警告直达脚本编辑器**：用户点击允许浏览器打开 `Script Editor` 后，预填脚本直接呈现在窗口中，彻底跳过 macOS Tahoe 26.4+ 的 Terminal 剪贴板粘贴扫描。
3. **触发 `curl | zsh` 落地 Atomic Stealer（或进程内绕过）**：用户点击运行即借 `curl` 管道送入 `zsh` 拉取 AMOS 至 `/tmp`；高阶变种甚至可改用 `AppleScriptObjC`（`NSData`）或指示 Terminal 执行以规避子进程拦截。
4. **Santa CEL 血缘标注精准拦截**：利用 Santa 2026.9+ CEL 规则对 `platform:com.apple.ScriptEditor2` 注入 `script-editor` 传播标签，拦截其派生的 `platform:com.apple.curl`，或直接封禁非必要主机的 `ScriptEditor2` 执行。

## 3. 核心要点提炼

- **明确 `applescript://` URL Scheme 成为 2026 年 macOS ClickFix 核心逃逸协议**：单靠操作系统终端粘贴告警已不足以阻断桌面社工执行。
- **首给可落地的 Santa CEL 进程树血缘标注防御范式**：在不影响日常其他进程正常使用 `curl` 的前提下，精准切断 `ScriptEditor2 → curl` 载荷下载链。
- **精准点出两大进阶绕过边界**：`AppleScriptObjC`（`NSData` 进程内拉取无子进程 `curl`）与 `tell Terminal` 跨进程委托，提示必须对非开发者终端直接封禁 `ScriptEditor2`。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：在无 AppleScript 开发需求的企业 Mac 上通过 Santa/MDM 直接将 `platform:com.apple.ScriptEditor2` 加入 BLOCKLIST，令 `applescript://` 链接彻底失去宿主。
- **HSDR（高危行为动态审计）**：对需保留脚本编辑器的研发终端部署进程树血缘标注策略，实时阻断 `ScriptEditor2` 派生的 `curl`/`zsh`/外联行为及 `AppleScriptObjC` 异常进程内网络请求。
- **page-tagger（端侧界面意图分类）**：在浏览器协议跳转前拦截网页中隐藏或诱导点击的 `applescript://` 链接与仿冒系统排障按钮。
- **3B Agent（端侧多模态语义研判）**：解析 `applescript://` URL 参数中的编码脚本，一旦发现包含远程下载、管道执行 Shell 或读取钥匙串指令即刻阻断唤起并告警。

## 5. 一手验证来源

- [ClickFix moving to applescript:// links | Santa Advent 2026 Day 2 - North Pole Security](https://northpole.security/advent/2026/2)
