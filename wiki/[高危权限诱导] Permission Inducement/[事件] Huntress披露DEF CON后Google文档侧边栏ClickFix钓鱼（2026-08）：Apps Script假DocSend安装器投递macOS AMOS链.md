# [事件] Huntress 披露 DEF CON 后 Google 文档侧边栏 ClickFix 钓鱼（2026-08）：Apps Script 假 DocSend 安装器投递 macOS AMOS 链

- **追踪批次**：`Hop-182B`
- **涉及地区**：全球（安全行业与企业 macOS / Windows 桌面用户）
- **披露/更新时间**：2026-08-19
- **§0 准入自检**：符合 §0：完整还原借 X 私信与假安全会议筹备建立信任、利用恶意 Google Apps Script 将合法 Google Docs 侧边栏改造为 ClickFix 指令与手动下载入口、并辅以仿冒 DocSend 安装器在 macOS 端投递 AMOS 窃密木马的全链。

## 1. 机制与诱骗面综述

2026 年 8 月 19 日，Huntress 披露一起在 Black Hat/DEF CON 会后定向针对安全研究员的跨平台高阶钓鱼活动。攻击者先通过 X（Twitter）私信以会议筹备合作为幌子建立长期信任，随后发送一份内嵌恶意 Google Apps Script 的合法 Google Doc 文档。该脚本在合法 `docs.google.com` 域名下的文档侧边栏中动态渲染出极具迷惑性的 ClickFix 终端复制执行指令与手动下载选项，同时配合仿冒 DocSend 安装器按操作系统精准分流：向 macOS 目标投放 Atomic macOS Stealer（AMOS），向 Windows 目标投放 NetSupport RAT 与 Ledger 钱包植入体。

## 2. 端侧四阶段交互链

1. **入口信任铺垫（X 私信 + 会议合作借口）**：攻击者借助 Black Hat/DEF CON 行业社交语境通过 X 私信长期互动建立真实感，随后投递托管于官方 Google Docs 的协作文档链接。
2. **合法文档武器化（Google Apps Script 侧边栏 ClickFix）**：受害者打开真实 Google Doc 并被诱导授权运行内嵌 Apps Script 后，文档右侧弹出仿冒校验/阅读插件侧边栏，提供 ClickFix 终端粘贴指令与伪造手动下载按钮。
3. **双端精准分流（仿冒 DocSend 安装器）**：除侧边栏 ClickFix 路径外，攻击者还准备了伪装为 DocSend 客户端的二阶段安装器，自动区分访客系统分别投递 macOS 与 Windows 恶意载荷。
4. **macOS AMOS 窃密落地**：在 macOS 端通过终端执行或假安装器绕过 Gatekeeper 常规检测，部署 AMOS 窃取浏览器凭据、钥匙串密码、加密货币钱包与系统敏感文件。

## 3. 核心要点提炼

- **把合法 Google Docs 侧边栏直接改造成 ClickFix 投放器**：借助 `docs.google.com` 官方域名与原生界面背书，彻底绕过传统邮件网关、URL 信誉与浏览器钓鱼拦截。
- **ClickFix 终端粘贴与假 DocSend 安装器双保险兜底**：即使用户抗拒粘贴终端命令，仍可通过“手动下载 DocSend 阅读器”的备用路径中招。
- **高价值社交定向 + 跨平台差异化载荷**：针对 macOS 精准投放 AMOS，针对 Windows 投放 NetSupport RAT 与硬件钱包木马，体现成熟职业化运作。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：在企业 Google Workspace 收紧非审核外部文档的 Google Apps Script 执行权限，并对仿冒 DocSend 安装器签名与 AMOS 载荷特征建立静态拦截。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 监控浏览器访问 Google Docs 后短时间内 Terminal 粘贴执行远程下载脚本，或运行未公证仿冒 DocSend 安装包并随后读取 Keychain/浏览器目录。
- **page-tagger（端侧界面意图分类）**：在合法云文档协作页（Google Docs/Notion）侧边栏与弹窗中精准识别嵌入的“复制命令到终端修复/授权阅读”ClickFix 话术块。
- **3B Agent（端侧多模态语义研判）**：打破“Google 官方域名即安全”思维定式，对文档侧边栏诱导复制 Shell 命令或下载外部阅读器安装包的行为即时发出高危钓鱼阻断提示。

## 5. 一手验证来源

- [Post-DEF CON Phishing Uses Google Doc Apps Script to Deliver Malware - Huntress](https://www.huntress.com/blog/defcon-phishing-google-doc-malware)
