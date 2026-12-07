# SC Media披露macOS胁迫型窃密木马（2026-07）：ClickFix诱导终端粘贴叠加假密码框与83小时强杀Finder胁迫链

- **追踪批次**：Hop-204B（macOS 高危权限诱导专项）
- **涉及地区**：全球（macOS 终端用户）
- **披露/更新时间**：2026-07-17
- **§0 准入自检**：通过（融合 ClickFix 终端粘贴诱骗、假系统密码框、抑制 Gatekeeper 告警与取消即强杀 Finder/Dock/浏览器胁迫交互）

## 1. 机制与诱骗面综述

SC Media 于 2026 年 7 月披露一款结合社工诱骗与强硬界面胁迫的新型 macOS 窃密与后门木马。攻击链始于 ClickFix 页面诱骗用户在终端粘贴命令，随后从被攻陷站点拉取四个模块（钥匙串 Chrome 密码窃取、假系统密码弹窗、30 余款加密钱包扫描及伪装为 iCloud 进程的 GSocket 反向 Shell）。一旦用户点击“取消”拒绝交出密码，木马即部署 LaunchAgents 持久化并启动长达 83 小时的循环强杀机制，持续终止 Finder、Dock 与浏览器并压制 Gatekeeper 告警，迫使受害者屈服输入密码。

## 2. 端侧四阶段交互链

1. 阶段一（ClickFix 终端粘贴诱骗）：通过伪装验证或修复提示页诱骗用户复制命令并在 macOS 终端中粘贴执行，绕过常规下载弹窗。
2. 阶段二（四模块分体落地）：脚本拉取钥匙串窃取模块、假系统密码框模块、30+ 加密钱包扩展扫描模块以及伪装 iCloud 的 GSocket 远控后门。
3. 阶段三（假密码框与 83 小时桌面胁迫）：弹出假密码框套取登录密码；若用户点击取消，则通过 LaunchAgents 驻留并反复强杀 Finder、Dock 和浏览器（最长 83 小时）同时压制 Gatekeeper 告警。
4. 阶段四（Telegram 回传与后门留存）：窃取密码、系统指纹及钱包资产后经 Telegram 外传，并保留隐蔽 GSocket 后门长期控机。

## 3. 核心要点提炼

- 从“温和社工诱骗”升级为“拒绝即锁死桌面生态（强杀 Finder/Dock/浏览器）”的心理胁迫型权限与密码窃取范式。
- 同时叠加 ClickFix 终端执行、压制 Gatekeeper 警告、假密码框与伪装 iCloud 远控后门，几乎覆盖 macOS 全链路诱骗面。
- 凸显端侧不仅需拦截假密码框，还须对恶意循环终止核心桌面进程的胁迫行为实施熔断。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- SG 策略：拦截由非交互式脚本或新落地 LaunchAgent 高频强杀 Finder、Dock 与浏览器的异常进程控制行为。
- HSDR 联动：关联剪贴板命令粘贴至 Terminal、新建 LaunchAgents、假密码框弹出与 Telegram 外传的全链事件。
- page-tagger 识别：对网页端 ClickFix“打开终端粘贴修复命令”诱导页及自绘/脚本假密码对话框进行高危拦截。
- 3B Agent 研判：检测到“取消密码框后立刻爆发系统核心应用被循环终止”的胁迫特征时立即隔离恶意进程并恢复桌面。

## 5. 一手验证来源

- [New macOS stealer uses social engineering and coercion - SC Media](https://www.scworld.com/brief/new-macos-stealer-uses-social-engineering-and-coercion)
