# [事件] Netskope 披露 macOS ClickFix 无关闭按钮假密码弹窗（2026-04）：Directory Services 实时校验挟持 UI 与 200 扩展收割链

- **追踪批次**：`Hop-178B`
- **涉及地区**：全球（macOS 桌面端用户）
- **披露/更新时间**：2026-04-20
- **§0 准入自检**：符合 §0：完整具备桌面端 UA 过滤 ClickFix 诱导页、无关闭按钮且加载系统真实图标的 AppleScript 假系统密码弹窗、实时口令校验挟持 UI 闭环及大规模凭证收割。

## 1. 机制与诱骗面综述

2026 年 4 月 20 日，Netskope Threat Labs 披露针对 macOS 桌面用户的升级版 ClickFix 窃密活动。攻击页面通过 User-Agent 精准过滤，仅向桌面端 macOS 访客展示伪造修复指令，诱导用户在终端执行恶意脚本。载荷落地后利用 AppleScript 构造极具迷惑性的假系统密码框：不仅直接加载本地真实 macOS 系统图标，还刻意移除了关闭/取消逃生路径，并通过 macOS Directory Services 对用户输入进行实时真伪校验——若密码错误则持续循环重弹，变相挟持用户桌面 UI 直至交出真实登录密码，随后收割钥匙串、12 款浏览器实时会话 Cookie（绕过 MFA）、200 余款扩展与 16 款独立加密钱包。

## 2. 端侧四阶段交互链

1. **入口过滤与 ClickFix 诱骗（UA 定向筛选）**：受害者访问被入侵或钓鱼网页时，服务端检测 User-Agent 确认为 macOS 桌面环境后展示伪造人机验证或系统修复弹窗，诱导复制单行命令并粘贴至 macOS Terminal 执行。
2. **载荷落地与无逃生假密码框挟持**：终端脚本拉取并执行 AppleScript 窃密逻辑，在屏幕中央弹出伪装系统授权的密码输入框；该弹窗调用本地真实系统图标增强可信度，且不提供有效关闭按钮，阻断常规取消操作。
3. **实时口令验真（Directory Services 闭环）**：用户输入密码后，脚本立即调用 macOS Directory Services 接口在本地校验凭据有效性；一旦输入错误或试图糊弄，弹窗立即重新拉起循环施压，直至获取真实管理员/登录密码。
4. **全量凭证与会话收割（绕过 MFA）**：取得明文口令后，恶意程序解密 macOS Keychain 数据，批量提取 12 款主流浏览器的活跃会话 Cookie（直接绕过多因素认证）、超 200 款浏览器扩展数据及 16 款桌面加密钱包资产信息并打包外传。

## 3. 核心要点提炼

- **“无关闭按钮 + 实时验真”将假密码框升级为 UI 挟持**：传统假弹窗可被用户点取消跳过或填假密码敷衍，而结合 Directory Services 实时校验的循环弹窗大幅提高了凭据得手率。
- **调用本地系统图标消除视觉破绽**：直接引用 macOS 本地合法系统图标资源渲染 AppleScript 对话框，使普通用户仅凭视觉极难区分真假系统授权框。
- **12 浏览器活体 Cookie 与 200+ 扩展通吃**：除钥匙串与 16 款独立钱包外，重点掠夺活跃浏览器会话 Cookie，使攻击者可直接劫持已通过 MFA 认证的企业与个人云账户。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：建立 `osascript` / AppleScript 调用 `display dialog ... with hidden answer` 并紧随 `dscl` / Directory Services 本地口令验证的脚本行为特征库。
- **HSDR（高危行为动态审计）**：通过 Endpoint Security Framework（ESF）关联监控 Terminal 启动后短时间内派生 `osascript` 循环弹窗、查询 `dscl` 认证及批量读取浏览器 Cookie/Keychain 数据库的进程链。
- **page-tagger（端侧界面意图分类）**：在浏览器端识别引导复制 `curl`/`bash`/`osascript` 命令并指示打开 Terminal 粘贴的 ClickFix 页面；在桌面端标记由非系统认证守护进程拉起的仿冒密码弹窗。
- **3B Agent（端侧多模态语义研判）**：结合弹窗父进程归属（`osascript` 而非 `SecurityAgent`）、缺失取消按钮特征及前台文本诱导口吻，即时判定为伪造系统密码框挟持并终止恶意进程树。

## 5. 一手验证来源

- [macOS ClickFix Campaign: AppleScript Stealers and New Terminal Protections - Netskope](https://www.netskope.com/jp/blog/macos-clickfix-campaign-applescript-stealers-new-terminal-protections)
