# [事件] ESET 半年度威胁报告揭示 macOS 密码与钱包窃取木马暴涨 127% 及 Google 广告伪装正版软件诱导下载主航道案

* **攻击类型**：高危权限诱导与窃密木马投放 · 搜索引擎广告投毒（Google Ad Network 仿冒正版软件诱导下载）、MaaS 信息窃取木马（PSW）、人脸生物特征深度伪造过审及加密钱包钓鱼
* **活跃时间与地区**：2023 年 12 月至 2024 年 11 月遥测周期（报告发布于 2025 年 1 月 9 日，重点涵盖 2024 年 H1 与 H2） · 全球范围（macOS、Windows、Android 及服务器环境；其中 `GoldPickaxe` 定向针对东南亚金融服务客户与加密钱包持有者） · 定量指标：
  - 跨 Windows、Android 与 macOS 全平台加密窃密木马（cryptostealers）检出量在 2024 年 H2 较 H1 环比增长 `56%`；
  - **macOS 平台密码窃取木马（Password Stealing Ware, PSW）检出量在 2024 年 H2 暴涨 `127%`**；
  - Android 金融威胁（Android Financial threats，合并银行木马与加密窃密功能）在 2024 年 H2 整体上升 `20%`；
  - 2024 年 H1 期间，加密货币相关钓鱼网站占 ESET 观测到的全部钓鱼网站的 `8%`（位列前五大钓鱼类别）；
  - 比特币在 2024 年 12 月初历史性突破 `$100,000`（较美国大选夜涨幅超 `30%`）；同期援引 FBI 2023 年数据：加密金融欺诈公众投诉超 `69,000` 起（占金融欺诈投诉总量 `10%`，但损失占比接近一半达 `$56 亿 / $5.6 billion`，同比增长 `43%`），其中投资欺诈占 `71%`，含技术/客服支持冒充及政府冒充在内的呼叫中心欺诈占 `10%`；Chainalysis 2024 年 8 月报告显示与加密货币相关的诈骗流入资金达数十亿美元。
* **涉事软件与样本**：
  - **macOS 恶意家族与投放载体**：`AMOS`（又名 `Atomic Stealer`，在 Telegram 上以恶意软件即服务 MaaS 模式售卖）及其大量衍生版本与模仿者（imitators），伪装为合法桌面软件通过 Google 广告网络（Google Ad Network）仿冒站点分发；
  - **Windows 恶意家族**：`Lumma Stealer`（MaaS 窃密木马）、`Vidar` 信息窃取木马（经 Facebook 广告、Telegram 群组及暗网论坛伪装安装器传播）、`Red Line Stealer`（藏匿于 Discord 服务器与 BT 种子站点提供的破解游戏及作弊工具中）、新发现变种 `Win/Spy.Agent.QLD`；
  - **Android 与跨平台恶意家族**：`GoldPickaxe`（窃取人脸生物特征数据以生成深度伪造视频绕过身份核验）、木马化假冒加密钱包应用（Trojanized crypto wallet app）、整合加密窃密功能的 Android 银行木马（Android Financial threats）；
  - **服务器僵尸网络**：`Ebury` 僵尸网络（在受控服务器上发起中间人攻击窃取 SSH 凭据与加密钱包数据）；
  - 原文未披露具体样本包名、签名证书、C2 域名或 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借牛市热点与搜索广告网络精准引流

* **行为序列与强迫交互**：
  1. 2024 年加密货币行情升温（比特币在 2024 年 12 月突破 10 万美元），攻击者顺势围绕数字货币持有者与普通软件用户高频搜索场景铺设多渠道诱饵。
  2. 在 macOS 端主要路径中，攻击者依托 Google 广告网络（Google Ad Network）购买外观与正规推广几乎无异的恶意广告，在用户搜索常见软件时将其导流至高仿真诱骗站点。
  3. 在其他平行分发链条中，攻击者同步利用 Facebook 广告、Telegram 群组、暗网论坛投递伪装安装器（`Vidar`），在 Discord 服务器与种子站点打包破解游戏与作弊工具（`Red Line Stealer`、`Lumma Stealer`），或借加密钓鱼站点（占 2024 年 H1 全部钓鱼站点 8%）、“杀猪盘（pig butchering，结合恋爱诈骗与投资欺诈）”及假冒技术/客服与政府呼叫中心接触受害者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导下载并运行伪装正版软件或假冒加密钱包

* **行为序列与强迫交互**：
  1. macOS 用户点击 Google 恶意广告进入伪装站点后，页面立即提示用户下载表面上伪装为合法软件（malware posing as legitimate software）的恶意安装器，实为 Telegram 黑市兜售的 `AMOS`（`Atomic Stealer`）及其各类改版与模仿变种。
  2. 在 Windows 与 Android 生态中，受害者同样被诱导下载运行带有 `Vidar`、`Lumma Stealer` 载荷的恶意安装程序，或安装表面功能逼真的木马化假冒加密钱包应用（Trojanized crypto wallet app）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（macOS 仿冒下载站点交互诱导）】**
> * 诱骗页面向受害者提示下载“合法软件”，实则投递伪装为正版应用的 `AMOS (Atomic Stealer)` 及其模仿变种恶意安装器（`"luring people to a site that prompts them to download malware posing as legitimate software"`）。

#### 阶段 3：高危权限与敏感凭据/生物特征采集

* **行为序列与强迫交互**：
  1. `AMOS` 及其模仿变种、Windows 端 `Lumma Stealer` / `Vidar` 等密码窃取木马（PSW）在终端执行后，重点锁定与加密货币钱包相关的登录凭据及浏览器内存储的敏感认证信息。
  2. 在面向东南亚金融服务客户与加密钱包持有者的 `GoldPickaxe` 移动端攻击链中，木马进一步诱导受害者采集人脸生物特征数据（facial biometric data），用于后续生成深度伪造（deepfake）视频绕过金融机构或钱包平台的身份认证检查。
  3. 同步活跃的钓鱼页面与木马化假冒钱包应用则直接诱导用户输入钱包助记词、私钥或账户登录凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨端钱包凭据洗劫、深度伪造盗刷与规模化收割

* **行为序列与强迫交互**：
  1. 窃密木马与钓鱼体系利用截获的浏览器存储凭据、加密货币钱包凭证及生物特征伪造视频，快速转移难以追踪且交易不可逆的去中心化虚拟资产；在服务器端，`Ebury` 僵尸网络通过中间人攻击（adversary-in-the-middle）劫持网络流量至攻击者控制节点，截获 SSH 凭据并运行脚本批量外传托管在服务器上的加密钱包数据。
  2. ESET 全球遥测数据显示，上述端侧诱骗与窃密行动共同推动 2024 年 H2 跨 Windows、Android、macOS 三端加密窃密木马检出量环比攀升 `56%`，其中 macOS 端 PSW 检出量暴涨 `127%`，Android 金融威胁检出量上升 `20%`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：ESET Threat Report H2 2024 披露的 2023 年 12 月至 2024 年 11 月全平台加密窃密木马检出趋势（H2 环比增长 56%）](../../assets/report_screenshots/p1_perm/www-welivesecurity-com-b4d51dc7e5_85197ec1.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Threat Report: macOS Password Stealing Ware (PSW) Surges 127% Driven by Google Ad Network AMOS Lures - WeLiveSecurity](https://www.welivesecurity.com/en/cybersecurity/crypto-soaring-threats-how-keep-wallet-safe)
