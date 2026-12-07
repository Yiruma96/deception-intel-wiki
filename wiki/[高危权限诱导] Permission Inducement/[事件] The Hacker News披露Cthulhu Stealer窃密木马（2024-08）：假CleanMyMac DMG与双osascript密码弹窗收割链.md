# [事件] The Hacker News 披露 Cthulhu Stealer 窃密木马（2024-08）：假 CleanMyMac DMG 与双 `osascript` 密码弹窗收割链

- **追踪批次**：`Hop-170B`
- **涉及地区**：全球（Apple macOS x86_64 与 ARM 双架构）
- **披露/更新时间**：2024-08-23
- **§0 准入自检**：满足 §0 准入要求：聚焦 Cado Security 披露、月租 500 美元的 MaaS macOS 窃密木马 Cthulhu Stealer，完整覆盖假 CleanMyMac/Adobe GenP DMG 绕过 Gatekeeper 及连续弹出开机密码与 MetaMask 密码双 `osascript` 假弹窗链。

## 1. 机制与诱骗面综述

2024 年 8 月 23 日，The Hacker News 援引 Cado Security 研究员 Tara Gould 的分析，披露面向 macOS（同时内置 x86_64 与 ARM 双架构 Go 二进制）的商业化窃密木马 **Cthulhu Stealer**（MaaS 月租 500 美元）。该木马常伪装为 CleanMyMac、Adobe GenP 激活工具或游戏安装包的 `.dmg` 磁盘映像分发；受害者手动放行未签名文件绕过 Gatekeeper 后，木马会连续弹出两轮 `osascript` 伪造弹窗——先骗取 macOS 开机系统密码，再骗取 MetaMask 钱包密码，随后借开源工具 `Chainbreaker` 导出 iCloud 钥匙串并打包浏览器 Cookie 与 Telegram 资料外传。

## 2. 端侧四阶段交互链

1. 阶段 1（热门工具/破解 DMG 诱骗）：通过仿冒 CleanMyMac、Adobe GenP 或游戏下载站投递未签名 `.dmg` 磁盘映像，诱导 macOS 用户手动放行绕过 Gatekeeper 拦截。
2. 阶段 2（第一轮 `osascript` 系统密码弹窗）：程序启动后调用 `osascript` 弹出高仿系统设置更新对话框，诱导用户输入 macOS 本机登录密码。
3. 阶段 3（第二轮 MetaMask 钱包假弹窗）：紧接着弹出第二道专项对话框，针对性诱骗用户输入 MetaMask 加密钱包主密码。
4. 阶段 4（钥匙串与浏览器全量打包外传）：利用捕获密码配合 `Chainbreaker` 导出钥匙串凭据，连同浏览器 Cookie、游戏账户与 Telegram 数据压缩为 ZIP 上传至 C2。

## 3. 核心要点提炼

- 双弹窗连续收割模板：在通用的 `osascript` 开机密码假弹窗之外叠加专项 MetaMask 密码弹窗，成为 AMOS/Cuckoo/Banshee/Cthulhu 等 macOS 窃密家族的共性范式。
- 双架构 Go 封装与 MaaS 化：同时兼容 Intel 与 Apple Silicon，降低黑产租用门槛并扩大受害面。
- 开源取证工具武器化：直接集成 `Chainbreaker` 解析导出 iCloud 钥匙串，大幅缩短从套密到凭据落袋的时间。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：建立“未公证/未签名 DMG 内二进制放行执行 -> 调用 `osascript` 弹出密码输入框 -> 连续读取钥匙串/浏览器 Cookie/加密钱包目录并压缩外传”的经典 macOS 窃密图谱。
- **HSDR（高敏权限动态收敛）**：限制来自下载目录或挂载 DMG 的未公证二进制调用 `osascript` 显示带密码输入框的交互对话框，并阻断异常进程访问钥匙串数据库。
- **page-tagger**：在下载与安装前置层拦截假冒 CleanMyMac、Adobe 破解工具的恶意下载页与 DMG 绕过指引图。
- **3B Agent**：结合连续密码输入弹窗异常频次、宿主签名缺失与敏感资产目录打包行为，在凭据压缩上传前即时阻断。

## 5. 一手验证来源

- [New macOS Malware "Cthulhu Stealer" Targets Apple Users' Data - The Hacker News](https://thehackernews.com/2024/08/new-macos-malware-cthulhu-stealer.html)
