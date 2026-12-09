# [事件] ClearFake滥用BSC智能合约托管ClickFix假验证盗取24类加密钱包

* **攻击类型**：ClickFix 命令诱导 · 区块链智能合约（EtherHiding）跨平台假验证与剪贴板劫持
* **活跃时间与地区**：2025-05 至 2026-09（首枚合约部署于 2025-05-26；Trend Micro 于 2026-05 追踪、2026-06-08 披露；关联本地样本捕获于 2026-09-23）· 全球范围（含瑞士正规 WordPress 休闲站及逾 2,000 家被入侵中小企业网站）· 定量指标：Urlscan 排查识别出逾 2,000 个涉案被黑域名；Victims Registration 合约在 2026-02-02 至 02-03 的 47 小时采样窗口内记录 1,057 次独立感染注册（约 22 次/小时）；恶意模块覆盖 24 类加密货币钱包扩展及 20 余款浏览器。
* **涉事软件与样本**：
  * **被入侵宿主与追踪节点**：瑞士及全球逾 2,000 家被入侵 WordPress 网站（`<head>` 注入 `data:text/javascript;base64` 内联脚本）；BSC Testnet 公开 RPC（`bsc-testnet-rpc.publicnode[.]com`、`bsc-testnet.drpc[.]org`、`data-seed-prebsc-1-s1.bnbchain[.]org:8545`）；IP 定位接口 `ip-info.ff.avast[.]com/v2/info`；行为统计 Yandex Metrika 计数器 ID `99162160`（`mc.yandex[.]ru/metrika/tag.js`）。
  * **涉案智能合约（同源钱包 `0xd71f4cdC84420d2bd07F50787B4F998b4c2d5290`）**：路由合约 A `0xA1decFB75C8C0CA28C10517ce56B710baf727d2e`（2025-05-26）、Windows 载荷合约 B `0x46790e2Ac7F3CA5a7D1bfCe312d11E91d23383Ff`（2025-09-24）、macOS 载荷合约 C `0x68DcE15C1002a2689E19D33A3aE509DD1fEb11A5`（2025-09-30）、感染状态登记合约 D `0xf4a32588b50a59a82fbA148d436081A48d80832A`（2025-06-18）。
  * **恶意家族与伪装载体**：`ClearFake`、`SectopRAT`（`ArechClient2`）、`ACRStealer`、`Amatera Stealer`、`ZigClipper`；伪装组件含微软签名 App-V 脚本 `SyncAppvPublishingServer.vbs`、经 `WebClient` 内存加载的异常后缀 DLL `put34b.camp`、伪装 ASUS 工具且带 Python 软件基金会合法信任签名的 `AcPowerNotification.exe`（Python 3.13）、伪装 FileZilla 数据目录的 `pythonw.exe` / `helper.py`、以及利用 `vlc.exe` 侧载的恶意代理模块 `libvlccore.dll`（4.29 MB 加密 `ACRStealer`）。
  * **中继与 C2 基础设施**：`cdn.jsdelivr[.]net/gh/...`（多仓轮换）；`.in[.]net` 中继域名（`fw96.data-api-cloud-program.in[.]net`、`bagginess78.cloud-api-system-control.in[.]net`、`algorithm.in[.]net`、`frost-tree-nord.base-blockchain-ground-false.in[.]net`、`woosh-duck.agri-clock-core-sn.in[.]net`）；外传与投递节点 `212.34.138[.]4`（伪造 `Host: clientservices.googleapis.com`）、`194.150.220[.]218`、`138.124.66[.]23`、`45.155.69[.]224:443`、`45.155.69[.]48:443`（`carlessclapped[.]com`）、`193.33.195[.]32:443`；MediaFire 备用托管（`download2392.mediafire[.]com`、`download2390.mediafire[.]com`、`download2324.mediafire[.]com`）。
  * **报告与本地实样哈希（SHA-256）**：`36b7f4fef5e984a5d60352ef7661ba0bf809feebd749ba1d5ab8d90bdf7feda0`（`fw96` 阶段脚本）、`556fdc9932afc5f176803ae67dbc3b9e54c611f1b720e1140ec540e2d151396a`（`pointyrelight` 加载器）、`4bfdb2a8f9f3cf83c656c7f25352d46c46a58f5b685a407cf7210aecdc1464f7`、`9287520644ae33bd6655555fff86b4f026c7f3d1d838ead02b676172450bbb27`（SectopRAT `.NET` 内存转储）；关联本地实样 `ClearFake-ZigClipper-PS1`（1,361,111 字节伪微软文档头 `.ps1`）`48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be`（本地总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-ZigClipper-PS1_48ff473b3f8e_48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.zip` 及 `payloads/ClearFake-ZigClipper-PS1_48ff473b3f8ec097.ps1`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被黑网站水坑注入与 BSC 测试网链上调度

* **行为序列与强迫交互**：
  1. 攻击者通过未修复插件或弱口令入侵瑞士休闲站等逾 2,000 家中小网站，在 `<head>` 中内联注入 Base64 编码脚本（Data URI 形式），不依赖外部恶意下载域名以绕过静态 URL 拦截。
  2. 初始脚本通过标准 JSON-RPC 请求 `eth_call` 查询部署在 BNB Smart Chain（BSC）测试网的智能合约 A（`get()` 选择器 `0x6d4ce63c`），利用区块链不可篡改与免托管成本特性持久化托管路由载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前端话术（仅在后台静默加载链上脚本）。

![阶段 1 实景（报告原图）：被入侵瑞士 WordPress 站点 HTML 源码第 146 行内联注入 Base64 数据 URI 起始脚本](../assets/report_screenshots/p4_cf/www-trendmicro-com-4712776093_83322ca7.png)

#### 阶段 2：无头浏览器筛查、防重放查重与跨端操作系统分流

* **行为序列与强迫交互**：
  1. 路由合约 A 返回的脚本执行 7 项自动化环境检测（`isHeadless()` 检查 `navigator.webdriver`、`HeadlessChrome`/`PhantomJS`/`Puppeteer`/`Playwright` 及零尺寸窗口等）与 `isLocalhost()` 内网排除检查；若命中分析环境则在控制台输出 `"stop watching us :)"` 并静默终止。
  2. 脚本调用外部 IP 接口获取受害者公网 IP 并生成有效期 2 天的 UUID Cookie（`cjs_id`），向状态合约 D 查询 `isGoalReached(uuid)`；已感染主机直接跳过展示以防重复告警。
  3. 通过检测后，依据 `userAgent` 与平台属性自动分流：Windows 终端拉取约 43 KB 的合约 B 载荷，macOS 终端拉取合约 C 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本阶段全部在浏览器后台静默完成校验与路由）。

#### 阶段 3：高仿 reCAPTCHA 假验证弹窗与剪贴板命令劫持

* **行为序列与强迫交互**：
  1. 浏览器全屏覆盖两段式高仿 Google reCAPTCHA 弹窗（热链 Wikimedia 官方图标并附带隐私/条款假链接，macOS 变体额外嵌入 Yandex Metrika 埋点跟踪点击交互）。
  2. 受害者勾选「我不是机器人」瞬间，页面调用 `navigator.clipboard.writeText()` 静默覆写系统剪贴板，同时切出第二面板诱导跨端手动执行：Windows 端引导按 `Win + R` 调出运行框粘贴回车（拉起 `rundll32.exe` 访问 WebDAV 共享或经由 `wscript.exe` 调用 `SyncAppvPublishingServer.vbs` 间接拉起脚本），macOS 端引导打开「终端」执行 `Command + V` 与回车；执行成功后回写合约 D `addtoList()` 并移除页面 DOM 诱饵。
  3. 在关联本地样本 `48ff473b`（`ClearFake-ZigClipper-PS1`）中，二阶段投放约 `1.36 MB` 的超长伪造微软官方 PowerShell 部署帮助文档脚本，借巨量合规注释混淆视觉审查。
* **真实诱骗原话 / 界面文案**：

> **【跨平台假 reCAPTCHA 弹窗及本地样本伪装注释文案】**
> * `"verify you’re human"`（Vega 报告披露诱饵核心诉求：“验证您是真人”）
> * `「私はロボットではありません」`（Trend Micro 日文报告记录复选框原话：“我不是机器人”）
> * `".SYNOPSIS Deployment Configuration Tool"` / `"This script is part of the Windows Management Framework and provides essential system configuration and monitoring capabilities."` / `"Copyright (c) 2026 Microsoft Corporation"`（本地样本 `48ff473b` 伪造微软帮助头：“概要：部署配置工具 / 此脚本属于 Windows Management Framework 的组成部分，提供关键系统配置与监控能力 / 版权所有 (c) 2026 微软公司”）
>
> **【原文转述话术】**
> * Trend Micro 披露的 macOS 假验证第二面板操作引导：要求用户依次打开 Mac 上的「终端」应用（应用程序 ＞ ユーティリティ/实用工具 ＞ ターミナル/终端），在窗口中按下 `Command + V` 并按 `Enter` 键完成验证。

#### 阶段 4：多跳反沙箱规避、BYOI 运行时投递与全量钱包收割

* **行为序列与强迫交互**：
  1. **多跳加载与反分析**：Windows 链经 jsDelivr CDN、`.in[.]net` 膨胀混淆脚本（`12 MB` 仅不足 50 行有效逻辑）及硬件/显示适配器检查（要求物理内存 > 3 GB、显存 > 384 MB 并比对 36 项虚拟化显卡特征），随后向 129 个合法公开接口发起掩护 HTTPS 请求以混淆网络行为分析，并在 `212.34.138[.]4` 完成首轮预窃密回传。
  2. **自带解释器（BYOI）与进程注入**：攻击链根据系统唯一标识派生 144 种 `%APPDATA%` 伪装子路径，投递独立 Python 3.13/3.15 环境（如合法微软签名的 `AcPowerNotification.exe` 或 FileZilla 伪装目录下的 `pythonw.exe` + `helper.py`），并将 `.NET` 形态的 `SectopRAT` 直接注入内存或由 `rundll32.exe` 跨进程注入 `chrome.exe` / `msedge.exe`；同步在伪装 Firefox 目录通过 `vlc.exe` 侧载恶意 `libvlccore.dll` 释放 `ACRStealer`。
  3. **多链资产与凭据收割**：`SectopRAT` 创建不可见第二桌面暗中操控浏览器会话，重点窃取 24 款加密货币钱包扩展（MetaMask、Coinbase、Binance Chain、TronLink、Ronin、Atomic、Brave Wallet 等）、20 余款浏览器保存的密码/Cookie/信用卡数据、Discord/Telegram/Steam/VPN/FTP 凭据，并具备键盘记录与剪贴板监控替换能力（关联样本 `48ff473b` 亦指向 `ZigClipper` 加密地址劫持）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Trend Micro 绘制的 ClearFake 滥用 BSC 测试网四阶段攻击流至 SectopRAT 与 ACRStealer 落地示意图](../assets/report_screenshots/p4_cf/www-trendmicro-com-4712776093_b526e846.png)

---

### 真实样本静态逆向与代码对抗特征

* **链上持久化与手动 ABI 解包架构**：初始注入脚本不引入第三方 Web3 库，手工按偏移与长度切片解析 EVM ABI 响应并配置空异常捕获回调 `.catch(() => {})` 实现静默降级；利用免费 BSC 测试网合约存储完整前端诱饵与感染去重状态，使传统域名查封与 Sinkhole 失效。
* **白签名组件滥用与多层次混淆膨胀**：入口借助 `SyncAppvPublishingServer.vbs` 或 `rundll32.exe` + WebDAV UNC 路径规避常见命令审计；中间加载器结合通配符别名重构（`gal`/`gcm`）、反射调用跳过 ScriptBlock 日志、12 MB 死代码膨胀、以及伪造微软 2026 文档头与内存动态 P/Invoke 装配（本地实样 `48ff473b`）削弱静态特征与运行时扫描。
* **高危权限规避与防御重点**：通过带合法信任签名的便携 Python 解释器（BYOI）脱离脚本引擎扫描视野，配合 `libvlccore.dll` `.reloc` 段加密解密执行与隐藏桌面控制实现无感知接管。防御侧建议按「浏览器网络策略、终端服务加固、运行交互管控」三类父类控制收敛风险：阻断非 Web3 业务主机外连 BSC 测试网公开 RPC 及异常 JSON-RPC `eth_call` 请求；禁用非必要 `WebClient` 服务并严格限制/审计 `Win+R` 运行框及网页自动写入剪贴板权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [C&Cサーバとして悪用されるブロックチェーン：BSCテストネットに「堂々と」隠しこまれたClearFake攻撃 - Trend Micro](https://www.trendmicro.com/ja_jp/research/26/f/smart-contracts-for-command-and-control.html)
  * [Fake CAPTCHAs, Real Risk: A ClickFix Campaign Delivering SectopRAT - Vega](https://vega.io/blog/clickfix-sectoprat-campaign)
* **真实下载样本**：
  * MalwareBazaar 样本检索（`ClearFake-ZigClipper-PS1`，SHA-256：`48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be`）：[bazaar.abuse.ch/sample/48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be/](https://bazaar.abuse.ch/sample/48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be/)
  * 本地样本总库原始归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-ZigClipper-PS1_48ff473b3f8e_48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-ZigClipper-PS1_48ff473b3f8ec097.ps1`
  * 关联单包解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] Windows_202609_ClearFake_ZigClipper_136MB_ForgedMSCorp2026_ReflectionEmitPInvoke_PS1_48ff473b.md`
