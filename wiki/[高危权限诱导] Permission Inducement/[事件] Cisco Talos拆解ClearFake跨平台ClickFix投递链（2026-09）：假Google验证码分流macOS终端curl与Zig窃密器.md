# Cisco Talos拆解ClearFake跨平台ClickFix投递链（2026-09）：假Google验证码分流macOS终端curl与Zig窃密器

- **追踪批次**：`Hop-189B`（macOS 高危权限诱导专项）
- **涉及地区**：全球 / 乌克兰等
- **披露/更新时间**：2026-09-08
- **§0 准入自检**：具备完整App/界面诱骗环节（ClearFake借助Cloudflare Worker与BNB Smart Chain注入假Google CAPTCHA验证框，对macOS浏览器访客弹出指令要求打开Terminal粘贴执行curl命令），具备四阶段端侧交互序列与端侧检测规则。

## 1. 机制与诱骗面综述

Cisco Talos于2026年9月拆解了一起波及政府机构与全球用户的ClearFake跨平台ClickFix投递活动。攻击链利用Cloudflare Worker注入托管于BNB Smart Chain（BSC）智能合约上的恶意JavaScript代码，并在页面呈现仿冒Google CAPTCHA的虚假人机验证框。针对macOS访客，该页面沿用相同的无头浏览器检测、受害者追踪与假验证界面设计，但分流下发专属macOS执行链，诱导受害者打开Terminal粘贴并执行带macOS User-Agent的`curl`命令（指向`riyazinikokar[.]xyz`子域）；同源活动中还投递了采用Zig语言编写、通过BSC合约动态获取C2并劫持剪贴板加密地址的`ZigCryptoStealer`以及`Amatera`窃密器。

## 2. 端侧四阶段交互链

1. **区块链脚本注入与假Google CAPTCHA**：受害者访问被植入ClearFake脚本的网页，Cloudflare Worker从BNB Smart Chain拉取JS并渲染高仿Google CAPTCHA人机验证框。
2. **操作系统指纹识别与macOS分流**：脚本先执行无头浏览器反分析检测并识别macOS User-Agent，随后向Mac用户展示“打开Terminal并粘贴运行验证命令”的ClickFix图文步骤。
3. **终端curl命令自执行绕过Gatekeeper**：受害者按提示在Terminal中粘贴执行指向`riyazinikokar[.]xyz`子域的`curl`命令，借用户主动执行绕过浏览器下载隔离（Quarantine）与Gatekeeper弹窗。
4. **窃密载荷落地与链上动态C2**：后续投递加密资产与凭据窃密载荷（同活动包含Zig编写的剪贴板地址替换木马`ZigCryptoStealer`与`Amatera`），并通过BSC智能合约`eth_call`动态轮换C2域名。

## 3. 核心要点提炼

- ClearFake已全面采用“BNB Smart Chain智能合约托管JS/C2 + Cloudflare Worker中转 + 跨OS ClickFix”的抗封禁架构。
- macOS分支精准利用Terminal手动执行`curl`绕过`com.apple.quarantine`与Gatekeeper审查，体现ClickFix向Mac端规模化迁移趋势。
- 配套的`ZigCryptoStealer`同样采用剪贴板加密货币地址劫持，与macOS/Windows双端高危权限诱导形成互补收割。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：封禁ClearFake关联中转域及恶意子域（如`riyazinikokar[.]xyz`），结合ClamAV/端侧引擎规则拦截ClickFix下载脚本与后续载荷。
- **HSDR（端侧行为检测）**：监控Terminal进程在浏览器活跃后立即执行带伪造User-Agent的`curl`远程拉取管道，以及非钱包进程高频轮询剪贴板并发起异常`bsc[.]rpc`合约调用的行为。
- **page-tagger（界面语义识别）**：识别仿冒Google CAPTCHA验证框中出现“打开Terminal / 粘贴执行命令”等违背正常验证码交互逻辑的社工话术。
- **3B Agent（端侧智能决策）**：在macOS用户向Terminal粘贴来自浏览器剪贴板的`curl`外部下载指令时实时弹出高危阻断卡片，明确提示假验证码木马风险。

## 5. 一手验证来源

- [ClearFake WebDAV infection chain delivers Amatera stealer, ZigCryptoStealer, and NetSupport Manager - Cisco Talos](https://blog.talosintelligence.com/clearfake-webdav-infection-chain/)
