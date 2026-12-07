# Moonlock披露Corium统一ClickFix控制面板（2026-11）：ICMacOS远控升级、ErrTraffic分流与Script Editor诱导链

- **追踪批次**：`Hop-190B`（macOS 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2026-11-13
- **§0 准入自检**：具备完整App/界面诱骗环节（Corium等统一ClickFix控制面板自动化编排虚假验证/修复页，除传统诱导粘贴Terminal命令外，已有至少3起独立macOS窃密活动转而诱导用户打开原生Script Editor点击Play按钮执行恶意脚本），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

MacPaw旗下Moonlock于2026年11月披露黑产针对macOS的ClickFix攻击已步入平台化与工具化阶段：以“Corium”为代表的统一ClickFix控制面板开始在地下市场流通，用于自动化编排和管理跨端ClickFix诱骗活动。结合Huntress与Hudson Rock情报，同类工具还包括约800美元售卖的OS识别分流器`ErrTraffic`（识别macOS访客后定向下发Atomic Stealer/AMOS），以及已从单纯窃密器升级为具备远程访问控制能力（RAT）的`ICMacOS`。为对抗Apple新增的Terminal粘贴告警，至少3起独立macOS窃密活动已演进为诱导用户在系统自带Script Editor（脚本编辑器）中点击“Play（运行）”按钮直接触发恶意载荷。

## 2. 端侧四阶段交互链

1. **ClickFix面板自动化生成分流诱饵页**：攻击者借助Corium或`ErrTraffic`控制面板批量部署虚假人机验证或故障修复页，自动识别访问者的macOS操作系统指纹。
2. **绕过Terminal告警转向Script Editor点击诱导**：页面不再仅依赖传统终端粘贴，而是通过URI或图文步骤诱导受害者唤起macOS原生Script Editor，并以“点击Play按钮完成验证/修复”为话术诱骗手动执行。
3. **用户自触发绕过Gatekeeper与公证审查**：受害者点击Script Editor的Play按钮或粘贴执行命令后，脚本直接拉取并运行AMOS或`ICMacOS`载荷，完整绕过浏览器下载隔离与Gatekeeper拦截。
4. **窃密升级为持久化远控接管**：载荷窃取钥匙串、浏览器凭据与加密资产，并凭借`ICMacOS`新增的远控模块在受害Mac上建立持续交互控制。

## 3. 核心要点提炼

- ClickFix正从零散手工页面升级为类似Corium、`ErrTraffic`的商业化统一控制面板，大幅降低macOS规模化投递门槛。
- “Script Editor点击Play按钮”成为绕过macOS Terminal粘贴警告的新兴交互诱骗面，已被至少3起独立活动实战化。
- macOS窃密木马（如`ICMacOS`）正普遍向全功能远控木马（RAT）演进，单次中招风险显著放大。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：封禁Corium/`ErrTraffic`关联分流域，利用Endpoint Security监控非开发场景下由浏览器或剪贴板触发的`Script Editor`与`osascript`异常执行链。
- **HSDR（端侧行为检测）**：建立“浏览器复制脚本内容/唤起`applescript://` -> `Script Editor`启动并触发执行 -> 派生`curl`/`sh`下载运行未公证Mach-O载荷”的高置信度告警规则。
- **page-tagger（界面语义识别）**：识别网页中引导Mac用户“打开脚本编辑器并点击运行/Play”或“复制命令到终端修复”的社工图文指令框。
- **3B Agent（端侧智能决策）**：当`Script Editor`准备执行来源为剪贴板或浏览器跳转、且包含网络下载与隐藏执行逻辑的脚本时，在运行前强制拦截并向用户揭示ClickFix骗局。

## 5. 一手验证来源

- [Hackers came up with a new platform to manage ClickFix attacks - Moonlock](https://moonlock.com/new-platform-corium-clickfix-attacks)
