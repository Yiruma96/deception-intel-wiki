# Trend Micro AMOS 破解软件假 DMG 与终端粘贴绕过 Gatekeeper 链

- **追踪批次**：`Hop 210B`（v8.2.0）
- **涉及地区**：全球（macOS 桌面与企业用户）
- **披露/更新时间**：2025-09-04
- **所属子类**：`M2/M3/M4（假 DMG + 终端粘贴绕过 Gatekeeper + 伪造密码框）`（macOS）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

Trend Micro 研究团队在 MDR 实战复盘中剖析了以“破解版正版软件”为诱饵的 AMOS（`Trojan.MacOS.Amos.PFH`）双轨诱导链。针对 macOS Sequoia 15.6 对未公证 `.dmg` 安装包强化 Gatekeeper 拦截（即便在隐私与安全中点击“仍要打开”亦受阻）的现状，攻击者在下载页并行提供两种安装方式：一是传统假 `.dmg` 安装指导，二是直接诱导用户复制并粘贴恶意命令至 macOS Terminal，借命令行下载临时目录 AppleScript 脚本彻底绕过 Gatekeeper，并弹出伪造密码框窃取钥匙串、Apple Notes、VPN 配置与加密钱包。

## 2. 端侧四阶段交互链

1. 【阶段1·破解软件双轨下载页】受害者搜索破解软件进入轮换域名伪造页，页面同时展示“Download for MacOS”（恶意 `.dmg`）与“通过 Terminal 粘贴命令一键安装”两种选项。
2. 【阶段2·终端粘贴绕过 Gatekeeper】由于 macOS Sequoia 15.6 的 Gatekeeper 会强阻未验证 `.dmg` 安装器，页面文案顺势引导用户复制命令粘贴至 Apple Terminal 执行，避开图形界面隔离属性检查。
3. 【阶段3·释放 AppleScript 与假密码框】终端命令向临时目录下载名为 `update` 的 AppleScript 载荷，执行后弹出伪造系统密码输入框捕获用户登录口令。
4. 【阶段4·钥匙串与隐私资产收割】结合口令与本地读取权限，批量窃取浏览器数据、钥匙串条目、Apple Notes、Telegram 聊天、VPN 配置文件及常见目录文档并外传。

## 3. 核心要点提炼

- 清晰记录了 macOS Sequoia 15.6 Gatekeeper 强化拦截迫使黑产从单纯假 `.dmg` 向“网页复制+终端粘贴”ClickFix 式诱导迁移的实战演进。
- MDR 告警特征高度集中于“终端执行下载脚本 → 临时目录 AppleScript → 密码弹窗输入捕获 → 浏览器/钥匙串凭据批量访问”四段式行为链。
- 将假 `.dmg` 与 Terminal 粘贴命令并置在同一引导页中，确保不同系统版本与安全意识层级的受害者均有高转化落入路径。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：在浏览器下载与剪贴板防护层识别含 `curl`/`base64`/`osascript` 管道执行特征的网页复制文本，并对未公证破解类 `.dmg` 镜像实施高危阻断。
- **HSDR（端侧运行时行为审计）**：关联检测 `Terminal`/`zsh` 在短时间内从剪贴板执行远程下载脚本、在 `/tmp` 释放 AppleScript 并触发密码框捕获及钥匙串/Apple Notes 批量读取的 MDR 杀伤链。
- **page-tagger（界面与话术语义识别）**：对“破解版免费下载 + 终端复制粘贴安装步骤”双轨诱导页及 `.dmg` 内含“打开终端粘贴执行”图文教程的挂载窗口进行高危识别。
- **3B Agent（端侧交互拦截与实时提示）**：当 3B Agent 检测到用户将浏览器复制的远程下载执行命令粘贴入 macOS Terminal 时，第一时间弹出清晰白话风险解释并拦截执行。

## 5. 一手验证来源

- [Trend Micro Research — An MDR Analysis of the AMOS Stealer Campaign Targeting macOS via Cracked Apps](https://www.trendmicro.com/ru_ru/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)（收录日期：2026-12-08）
