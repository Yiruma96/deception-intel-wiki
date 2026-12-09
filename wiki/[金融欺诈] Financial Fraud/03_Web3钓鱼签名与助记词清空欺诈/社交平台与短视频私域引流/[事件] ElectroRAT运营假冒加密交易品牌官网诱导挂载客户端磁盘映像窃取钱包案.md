# [事件] ElectroRAT运营假冒加密交易品牌官网诱导挂载客户端磁盘映像窃取钱包案

* **攻击类型**：跨平台木马化加密货币应用投毒（Trojanized Applications / 假冒品牌官网 + 桌面客户端捆绑 Golang 远控窃密木马）
* **活跃时间与地区**：2020 年 1 月 8 日（首个 Pastebin C2 跳板页面发布）至 2021 年 1 月 5 日（Intezer 发现时间为 2020 年 12 月，披露时间为 2021 年 1 月 5 日） · 全球范围针对加密货币与区块链用户（含 PeakD 平台中文 Hive 论坛等社群） · 据控制端 Pastebin 用户页（`pastebin.com/u/execmac`）独立访客统计约 **6,500（6.5K）** 名潜在受害者；涉案木马化应用与二进制载荷在披露时于 VirusTotal 上处于极低检出或 **0/62 完全免杀（Undetected）** 状态
* **涉事软件与样本**：
  * **假冒品牌、应用与官网域名**（均使用 Electron 框架构建，同时分发 Windows、Linux 与 macOS 客户端）：
    * `Jamm`（加密货币交易管理应用）：`jamm[.]to`
    * `eTrade`（加密货币交易管理应用，托管于 `Kintum` 官网）：`kintum[.]io`
    * `DaoPoker`（加密货币扑克应用，含代码签名样本 MD5：`2c35bfabc6f441a90c8cc584e834eb59`）：`daopoker[.]com`
  * **社媒与社区推广账号**：Twitter `@daopoker`、Telegram `DaoPoker_Official`、PeakD 中文 Hive 论坛发帖账号 `anri.rixardinh`、Bitcointalk 与 SteemCoinPan 论坛虚假账号、Twitter 上拥有超 25,000（25K+）粉丝的付费推广账号
  * **恶意家族与进程伪装**：`ElectroRAT`（从零编写的 Golang 跨平台 RAT，运行时在后台伪装为 `mdworker` 进程）；同一 Pastebin 账号 `Execmac` 亦关联暗网成品窃密木马 `Amadey` 与 `KPOT Stealer`
  * **C2 与 Pastebin 跳板**：
    * C2 IP：`193[.]38[.]55[.]131`、`193[.]38[.]55[.]4`、`213[.]226[.]100[.]140`
    * Pastebin 配置跳板：`pastebin[.]com/u/execmac`、`pastebin[.]com/raw/r12wBrC7`、`pastebin[.]com/raw/DF8Gikrk`、`pastebin[.]com/raw/bfQiiqyv`、`pastebin[.]com/raw/UbTZx6kd`、`pastebin[.]com/raw/U45SvK4K`、`pastebin[.]com/raw/zrZA4L3e`
  * **SHA-256 哈希清单**：
    * `ElectroRAT — Windows`（13 个）：`170cb5ea1a6b4af3c27358ba267a1309ed5118481619fc874f717262cb91fb77`、`881be95a9632fa44deeeca23e4e19390d600ad817b2f66671d3f21453a16c7b7`、`41ad7a6b8c410738ea8e826e503ec9bdd222a490db097b643cd94bbd62a12276`、`a4a68a51ed0a6ecf9146f75d405e50cfc58473d20220915b489b5fece03c4f55`、`ddd15dcc89416a61001c10ed9002df854fb4d92089e5388264b8af02654c778e`、`568326883f9157fe8f1a7c681e2df341973a75205cf81d627040d101ce24f1bb`、`2ad12f75695ec4f63d7b35a79d118d7ed2eccc42f9cfa8fb75ec738f86f6ab99`、`13ac090fa99b1dce7f45e4aed07a0359b73815fc38dbe02bf976e088060990a8`、`da7c4975d75ffe17d6ff1352e239c6841d4b1523f9ea43c8124d732c48dfabba`、`1416f8c40663d51191e8bd03c885e1f4f1c6b7c63d3068721bf386d621783917`、`c1aaf691608f1f2a0517e2c57cc4c6ff4e46d3ae1b592e939a0bc9b89a3a04cf`、`cf77727aa2cfcd3d6dd85cb492ddee28ff9191def60a9e00ea08ccddf817d143`、`a32ef780ba235f8222c05302f7537b4123c41b048449c6ec8744d64103d428a3`
    * `ElectroRAT — Linux`（2 个）：`e9b83d5cdefd4486b32a927d7505cdeebb43e6977759ba069d9373e46ca7d0f2`、`e547872761d81c3afc9c2a42cac3931e2a1defc2c56a0a3c57b28ea91e7686cd`
    * `ElectroRAT — macOS`（2 个）：`17b0b1a9271683f30e5bfd92eec9c0a917755f54060ef40d9bd0f12e927f540f`、`5c884be3635eb55ce02e141d6fb07f760b6dbcace54f2217c69f287292ce59f6`
    * 关联 `KPOT Stealer`（5 个）：`f33c78cddcf99dd999b065644a17dcbac1b222a7f3342b3fe3293ddb6ecf0060`、`2f83e130e52cb13944899e81f4ecf49decf52e3949f6d41b45e8b1a19a658ed6`、`587a4463673093554cd75b5c9ccb6c254a9d6e8769b1e45ea0390eb2b9d57bff`、`adeba13b358ea8be691fd7f4d025a6ea27b9b120d97d312ea875d6067434d77e`、`dd1792bcdf560ebaa633f72de4037e78fe1ada5c8694b9d4879554aedc323ac9`
    * 关联 `Amadey`（3 个）：`279524f17f8dd8753f57c2e3e91d21ad84db10316dfbf925cc19556cef55b99d`、`18fd6b193be1d5416a3188f5d9e4047cca719fa067d7d0169cf2df5c7fed54c0`、`5545f31c832c8bde6cf7563cdc0f4a4b9b15416480e14f15420b1691444c376d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造加密品牌矩阵与论坛 KOL 精准引流

* **行为序列与强迫交互**：
  1. 攻击者耗时近一年注册域名并构建完整虚假品牌生态，推出三款看似正规的加密货币桌面软件：`Jamm`（`jamm.to`）、`eTrade`（托管于 `Kintum` 网站 `kintum.io`）以及加密货币扑克工具 `DaoPoker`（`daopoker.com`）。
  2. 为塑造真实产品公信力，攻击者专门运营 `DaoPoker` 的 Twitter 账号（`@daopoker`）和 Telegram 官方群组（`DaoPoker_Official`），并在 `bitcointalk`、`SteemCoinPan` 以及 PeakD 上的中文 Hive 论坛等区块链垂直社区注册虚假账号（如 `anri.rixardinh`）发布推广帖。
  3. 此外，攻击者还付费雇佣拥有超过 25,000 名关注者的 Twitter 营销号为 `eTrade`（`Kintum`）打广告，引导加密货币投资者与牌手点击进入官网下载试用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者操纵的虚假论坛账号与付费社媒推广账号在 `bitcointalk`、`SteemCoinPan` 及 PeakD 中文 Hive 论坛发帖宣传 `eTrade`、`Jamm` 与 `DaoPoker`，诱使读者访问对应品牌官网并下载安装桌面端应用。

![阶段 1 实景（报告原图）：Intezer 绘制的 Operation ElectroRAT 全景图，展示受众群体、三平台覆盖、伪装网站与社媒账号、约 6.5K 受害规模及 Go+Electron 技术栈](../../../assets/report_screenshots/p1_perm/intezer-com-c364051839_a0f68bca.png)

#### 阶段 2：假冒官网诱导下载三平台木马化桌面客户端

* **行为序列与强迫交互**：
  1. 受害者通过论坛帖或社媒推广链接进入 `kintum.io`、`jamm.to` 或 `daopoker.com` 官网页面。
  2. 官网界面采用现代 SaaS 风格设计，将 Windows、macOS（磁盘映像）与 Linux 三大桌面平台下载按钮并列置于首页醒目位置，提供对应的原生桌面安装包。
  3. 鉴于安装包包含真实的 Electron 应用程序界面且部分版本（如 `DaoPoker` 样本）带有签名并在 VirusTotal 上表现为 0/62 未检出，受害者下载并手动允许安装、挂载或运行客户端时不会触发常规安全软件告警。
* **真实诱骗原话 / 界面文案**：

> **【Kintum（eTrade）官网首页英文原话】**
> * `"Best app to trade and manage your crypto"`（用于交易和管理加密货币的最佳应用）
> * `"Powerful, yet easy-to-use tools to help you manage your crypto and maximize your profit"`（强大且易于使用的工具，助您管理加密货币并最大化收益）
> * `"Download for:"`（下载适用平台：并列展示 Windows / Apple / Linux 图标按钮）

![阶段 2 实景（报告原图）：假冒品牌 Kintum 官网首页，以交易管理宣传文案诱导点击 Windows、macOS 与 Linux 三平台客户端下载按钮](../../../assets/report_screenshots/p1_perm/intezer-com-c364051839_e4c3046b.png)

#### 阶段 3：正常交易 GUI 掩护下后台静默启动 ElectroRAT

* **行为序列与强迫交互**：
  1. 受害者在 Windows、Linux（如 Ubuntu 桌面）或 macOS 上启动安装好的 `Jamm`、`eTrade` 或 `DaoPoker` 客户端。
  2. 应用前台如期打开功能逼真的 Electron 图形交互界面（例如 `eTrade` 展示正常的加密资产交易与管理面板），让受害者误以为安装成功。
  3. 与此同时，内嵌于应用包中的 Golang 远控木马 `ElectroRAT` 在后台悄然执行，将自身进程伪装为系统索引进程名 **`mdworker`** 以逃避人工排查。
  4. `ElectroRAT` 随后主动访问硬编码的 `pastebin.com/raw/...` 公开文本页面（由账号 `Execmac` 维护），从中动态解析并获取真实 C2 服务器 IP 地址。
* **真实诱骗原话 / 界面文案**：原文未披露应用内嵌 Electron 前台图形界面的具体中文/英文交互文案。

#### 阶段 4：全功能远控窃取私钥并清空受害者钱包

* **行为序列与强迫交互**：
  1. 与 C2 服务器（`193.38.55.131`、`193.38.55.4`、`213.226.100.140`）建立通信后，Windows、Linux 与 macOS 三平台变种均可执行高度一致的高危远控指令。
  2. 木马持续实施键盘记录（Keylogging）、屏幕截图（Screenshots）、本地磁盘文件上传（搜刮钱包密钥与配置）、恶意文件下载以及直接在受害者终端执行任意控制台命令。
  3. 攻击者借此窃取受害者数字钱包私钥与账号凭据并迅速转移钱包资产，部分受损用户在 MetaMask 官方 Twitter 评论区留言曝光 `DaoPoker` 等应用盗币行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方对话或弹窗话术。

---


![阶段 2 实景（报告原图）：虚假加密交易应用 Jamm 官网页面，展示投资组合面板并提供 Windows、Mac 与 Linux 三端木马客户端下载按钮](../../../assets/report_screenshots/p1_perm/threatpost-com-114803ea91_dc2b495d.png)

### 真实样本静态逆向与代码对抗特征

* **Electron 合法壳与 Golang 从零开发多平台木马**：三款诱饵应用均基于 Electron 打包以快速生成看似专业的桌面图形界面，内部捆绑从零编写的 Golang 原生二进制 `ElectroRAT`。凭借原生 Golang 跨平台编译特性与非公开代码库，该木马在近一年周期内（含已签名的 `DaoPoker` 样本）于 VirusTotal 维持极低检出甚至 `0/62` 免杀状态。
* **进程名伪装与 Pastebin 动态寻址**：`ElectroRAT` 在后台运行期间伪装为 macOS Spotlight 索引服务进程名 `mdworker`，并借助 `pastebin.com/u/execmac` 下的多个 `/raw/` 页面作为 C2 地址跳板，方便攻击者随时切换后端服务器 IP。
* **历史窃密工具同源关联**：安全人员在排查 `Execmac` 的 Pastebin 账户时，发现其早期发布过指向暗网成品窃密木马 `Amadey` 与 `KPOT Stealer` 的 C2 记录，表明同一运营者由采购成品窃密木马转向自主定制跨平台 Golang 远控工具。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Operation ElectroRAT: Attacker Creates Fake Companies to Drain Your Crypto Wallets - Intezer](https://intezer.com/blog/operation-electrorat-attacker-creates-fake-companies-to-drain-your-crypto-wallets)
* [Operation ElectroRAT: Attacker Creates Fake Crypto Apps Jamm and DaoPoker to Drain Wallets](https://threatpost.com/electrorat-drains-cryptocurrency-wallet-funds-of-thousands/162705)
* [MBC Malware Behavior Catalog: ElectroRAT macOS Keylogging and Screenshot Analysis](https://github.com/MBCProject/mbc-markdown/blob/main/xample-malware/electrorat.md)
* 本地真实样本总库归档（SHA-256 `17b0b1a9271683f30e5bfd92eec9c0a917755f54060ef40d9bd0f12e927f540f`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_17b0b1a9271683f30e5bfd92eec9c0a917755f54060ef40d9bd0f12e927f540f.zip`
