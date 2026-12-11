# [事件] Google 赞助商广告伪装 Loom 录屏工具官网投递 AMOS 变种窃取 macOS 钥匙串

* **攻击类型**：macOS 信息窃密（Google 搜索竞价恶意广告 Malvertising + 多跳重定向高仿官网 + 未公证 DMG 侧载 + AMOS 变种弹窗窃取钥匙串 + LedgerLive 恶意克隆替换）
* **活跃时间与地区**：2024 年 7 月下旬至 2024 年 8 月（高关联恶意 IP `85[.]28[.]0[.]47` 最早于 2024-07-23 出现相关 macOS 载荷；Moonlock Lab 于 2024-08-01 披露；关联本地同族 `AmosStealer` 实样首次捕获于 2024-04-26） · 全球 macOS 办公人群、开发者与 YouTube 内容创作者 · **定量指标**：Moonlock Lab 关联基础设施 IP `85[.]28[.]0[.]47` 在 VirusTotal 检出率为 0，但 Memory Pattern Parents 字段关联高达 **93 个** 恶意样本；同期行动批量仿冒 **Loom、Figma、TunnelBlick (VPN)、Callzy、Firefox** 及针对游戏博主的 **`BlackDesertPersonalContractforYouTubepartners.dmg`** 等多类应用与合同诱饵。
* **涉事软件与样本**：
  * **威胁归属与家族**：疑似关联暗网/Telegram 犯罪团伙 **Crazy Evil**（在暗网以 `"CRYPTOSCAM project"` / `"RECRUITMENT IS OPEN"` 招募推广成员）；恶意软件家族为 **Atomic macOS Stealer（AMOS）变种**。
  * **被仿冒应用与诱饵载体**：热门录屏应用 **Loom**（`LoomDMG`、`process_l00m.php`），同步仿冒 **Figma**（`FigmaDMG`）、**TunnelBlick**（`TunnelBlick Mach-O`）、**Callzy**（`CallzyDMG`）、**Firefox**（`Firefox Mach-O`）、《黑色沙漠 Online》YouTube 创作者合同诱饵（`BlackDesertPersonalContractforYouTubepartnersDMG`），并在端内针对性克隆替换加密钱包客户端 **LedgerLive**。
  * **钓鱼域名、下载接口与关联 IP**：仿冒 Loom 官网域名 **`smokecoffeeshop[.]com`**（带 Google Ads 追踪参数 `?gad_source=1&gclid=...`）、恶意载荷下载地址 **`hxxps://wouldyougunna[.]com/yvfiubhferwewf/process_l00m.php`**、高关联恶意样本托管 IP **`85[.]28[.]0[.]47`**（归属某政府实体关联 IP 地址）、本地实样外链图床 **`hxxps://store15[.]gofile[.]io/download/af7e4757-06db-4dac-a1cf-48eeff30cb9f/backm[.]png`**。
  * **披露样本与本地实样 SHA-256**：
    * `LoomDMG`（IoC 1）：`f2ce2113938b923add1c9c338e438966a1c5783aba3e42d46b2c52b97d3d1753`
    * `LoomDMG`（IoC 2）：`5a31c8ee2f76fadc9d9900f02573d809ff8fc01c066331928533d74afa3be02c`
    * `Firefox Mach-O`：`ed3245c6a3e2bcb11dd22f65e9c397f8bf6cffcf4280e3f16a30b7c8b362bd09`
    * `TunnelBlick Mach-O`：`e2e36eb97bbfe6696ca1ed472b573af76d1a50dc8ecf456ae582fa0feee436a`
    * `BlackDesertPersonalContractforYouTubepartnersDMG`：`856043eae6c9c9cfdca108076eda47e1abd3c3f17d44434eff299693dbf323ab`
    * `FigmaDMG`：`ad32880c7f0e814d175b8170e3cef8459752b6c5818819d6d55512d948e24626`
    * `CallzyDMG`：`0a0ff972ea5c16f0ad3e090613d32b873768367b47f2f4e26737fec2c5168556`
    * 本地归档实样 `installer.dmg`（`AmosStealer_5e4346270c59a09c.dmg`）：`5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7`（[样本总库路径](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_5e4346270c59a09c.dmg)）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 搜索赞助商广告投流与平行合作邮件引流

* **行为序列与强迫交互**：
  1. 攻击者通过 Google Ads 投放冒充正版录屏软件 **Loom** 官网的赞助商广告，在用户检索 `"loom extension"` 等关键词时占据搜索结果顶部展示位，广告卡片直接展示 `"loom.com"` 与 `"https://www.loom.com"` 官网地址及完整的产品功能描述，极具欺骗性。
  2. 同一传播矩阵下，攻击者还针对 YouTube 游戏内容创作者投递平行钓鱼邮件，谎称提供《黑色沙漠 Online》（Black Desert Online）个人推广合作合同，诱导创作者点击下载伪装合同镜像 `BlackDesertPersonalContractforYouTubepartners.dmg`。
* **真实诱骗原话 / 界面文案**：

> **【Google 搜索仿冒 Loom 赞助商广告文案】**
> * `"Sponsored · loom.com · https://www.loom.com"`（赞助商广告展示名与伪装官方网址）
> * `"Free Screen Recorder"`（广告主标题：「免费屏幕录制工具」）
> * `"The Easiest Screen Recorder — More Than 25 Million People Across 400,000 Companies Choose Loom. Personalize Your Pitch With Video Outreach To Close More Deals. Download Mobile Apps. Check Pricing. Read Blog. Features: Video Privacy Controls, Download And Upload, Custom Background."`（完整盗用正版 Loom 官方介绍与子栏目链接：`Free Screen Recorder · Desktop App · Sign Up For Loom · Introducing Loom AI`）

![阶段 1 实景（报告原图）：Google 搜索 loom extension 结果页顶部出现标注 Sponsored、展示 loom.com 的恶意竞价广告](../../../../assets/report_screenshots/p2_cred/moonlock-com-a61b5cc7aa_5e74d910.png)

#### 阶段 2：多跳动态重定向逃逸与高仿 Loom 官网下载伪装 DMG

* **行为序列与强迫交互**：
  1. 受害者点击 Google 赞助商广告后，浏览器触发多次连续动态重定向（利用多跳跳转链规避自动化安全扫描系统识别），最终落地至与 Loom 毫无关联的域名 **`smokecoffeeshop[.]com/?gad_source=1&gclid=...`**。
  2. 该站点在页面视觉上 1:1 复刻正版 Loom 官网，展示 Loom 品牌 Logo、宣传视频画面及居中的紫色 **`"Get Loom for free"`** 下载按钮。
  3. 受害者点击下载按钮后，浏览器并非拉取官方 Loom 客户端，而是从 **`hxxps://wouldyougunna[.]com/yvfiubhferwewf/process_l00m.php`** 接口下发伪装的恶意 `.dmg` 安装镜像（`LoomDMG`）。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Loom 官网（`smokecoffeeshop[.]com`）下载诱导文案】**
> * `"Easily record and share AI-powered video messages with your teammates and customers to supercharge productivity"`（主视觉标语：「轻松录制并与队友和客户分享 AI 驱动的视频消息，大幅提升生产力」）
> * `"Sign In"` / `"Get Loom For Free"` / `"Contact Sales"` / `"Get Loom for free"`（顶部导航与中央核心下载按钮）

![阶段 2 实景（报告原图）：广告重定向落地至 smokecoffeeshop.com 承载的高仿 Loom 官网，中央展示 Get Loom for free 下载按钮](../../../../assets/report_screenshots/p2_cred/moonlock-com-a61b5cc7aa_eaaf5b37.png)

#### 阶段 3：安装镜像诱导运行与 AMOS 变种窃取系统密码及钥匙串

* **行为序列与强迫交互**：
  1. 受害者打开下载的伪装 `.dmg` 镜像（因载荷无合法 Apple 开发者公证，通常配合镜像内的定制安装背景图诱导用户右键「打开」绕过 Gatekeeper 拦截）。
  2. 恶意程序启动后触发 AMOS 家族典型的系统认证弹窗诱导机制（通过伪造系统口令输入提示框诱骗用户输入 macOS 开机登录密码），随后调用底层能力批量读取并转储 **macOS 钥匙串（Keychain）凭据**、**硬件设备信息**、**系统口令**、**本地敏感文件** 以及 **主流浏览器存储的密码与 Cookie 数据**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗逐字原话（Moonlock 报告重点记录了其抓取钥匙串凭据、密码与浏览器数据的 AMOS 核心窃密行为；本事件旧档案亦记录其以高仿系统密码弹窗诱导用户输入 Mac 开机密码）。

#### 阶段 4：加密钱包应用 LedgerLive 恶意替换与资产盗取

* **行为序列与强迫交互**：
  1. 除常规钥匙串与浏览器凭据回传外，Moonlock Lab 在该批次样本中检出针对加密货币持有者的定向高危持久化与资产劫持动作：恶意样本内置 `"Ledger"` 相关字符串逻辑，定位并 **使用高仿恶意克隆版本直接替换受害者 Mac 上原本合法安装的 `LedgerLive` 钱包管理应用**。
  2. 恶意克隆版 `LedgerLive` 在外观与常规操作流程上高度模仿正版应用，令受害者难以察觉软件已被掉包，一旦后续在伪造客户端内操作或解锁钱包，攻击者即可借机接管并盗空其加密货币资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（技术分析表明该变种通过直接替换 `LedgerLive` 二进制并复刻其官方 UI 外观实施欺骗）。

---

### 真实样本静态逆向与代码对抗特征

* **Moonlock Lab 公开分析与暗网情报锚点**：
  * **代码字符串与暗网招募佐证**：逆向人员在 `LoomDMG` 等受感染文件中发现包含 `"Ledger"` 的关键字符串，与暗网中 **Crazy Evil** 团伙发布的 `"RECRUITMENT IS OPEN"`（项目名 `"CRYPTOSCAM project"`）招募贴完全吻合——该招募帖公开宣称其提供的 macOS/Windows 窃密器具备可靠免杀保护、适配多类受害者诱饵格式，并明确列出了「替换 macOS 上的 Ledger（replacing Ledger on macOS）」核心卖点。
  * **全系 IoC 载荷分布**：该行动同时运营至少 7 组已核验 SHA-256 的恶意 DMG 与 Mach-O 样本（覆盖 `Loom`、`Figma`、`TunnelBlick`、`Callzy`、`Firefox` 与 `BlackDesertPersonalContractforYouTubepartners`），后台通过 `process_l00m.php` 等随机路径 PHP 接口动态分发。
* **本地归档同族实样 `installer.dmg`（`5e434627`）静态逆向实测**：
  * **容器与外部图床托管特征**：本地 `installer.dmg` 实测大小 `2,727,934` 字节（2.66 MB），经 UDIF（`0x80000005` zlib 块）解压后卷总体积 `4,012,032` 字节；元数据 `has_bg_image=true`（含引导背景图），而 `plists` 与 `scripts` 字段为空。解压数据流中提取出一条指向免费网盘的硬编码外链：**`hxxps://store15[.]gofile[.]io/download/af7e4757-06db-4dac-a1cf-48eeff30cb9f/backm[.]png`**，揭示部分 MaaS 打包流水线在构建 DMG 诱导安装窗口时直接引用云盘背景图素材，从而避免在包内静态打包高辨识度品牌位图。
  * **多架构 Mach-O 切片与伪装签名**：DMG 卷内包含 **3 个 Mach-O 可执行切片**（`x86_64` ×2 + `arm64`，每切片符号数均为 161），统一使用 ad-hoc 签名并伪造了 `setup-` 前缀的签名标识符 **`setup-555549445952f5ed9e9c32c9bb245148f74802f0`**，附带 `com.apple.application-identifier` 权限字段；符号表导入 `__ZNSt3__120__throw_system_errorEiPKc`、`_popen` 与 `_system`，具备通过派生子进程执行系统 shell 命令的能力（注：该静态 DMG 实样中未见明文 `osascript` 脚本字节）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Moonlock Lab: macOS Stealer Posing as Loom via Google Ads](https://moonlock.com/loom-macos-stealer)
* **真实下载样本（关联归档同族 DMG 实样）**：
  * MalwareBazaar 来源档案：[https://bazaar.abuse.ch/sample/5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7/](https://bazaar.abuse.ch/sample/5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7/)
  * 完整 SHA-256：`5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7`
  * 本地样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_5e4346270c59_5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_5e4346270c59a09c.dmg`
