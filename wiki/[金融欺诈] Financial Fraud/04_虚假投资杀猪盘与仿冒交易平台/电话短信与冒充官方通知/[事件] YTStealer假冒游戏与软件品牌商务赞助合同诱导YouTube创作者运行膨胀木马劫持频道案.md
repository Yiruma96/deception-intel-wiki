# [事件] YTStealer假冒游戏与软件品牌商务赞助合同诱导YouTube创作者运行膨胀木马劫持频道案

* **攻击类型**：金融欺诈与账号劫持 · 假冒品牌商务赞助钓鱼、破解软件伪装诱导运行膨胀型窃密木马、Pass-the-Cookie 会话令牌劫持与虚假加密货币直播诈骗 / 频道勒索
* **活跃时间与地区**：2019 年起持续活跃（Google 于 2021 年发布专题研究，2023 年前后多起案例由 Kaspersky 与 CloudSEK 披露） · 全球（面向 YouTube 内容创作者及媒体娱乐营销行业） · 定量指标：知名科技博主 Linus Tech 名下全部 3 个 YouTube 频道被劫持（其中最大频道订阅量超 1,500 万，频道遭平台短暂封禁并损失当日商业化收益）；Kaspersky 分析人员在撰写报告期间亦直接发现 3 个明显被盗频道正在播送 Elon Musk 加密货币骗局直播；Google 披露已检测并自动恢复超 99% 的受侵频道
* **涉事软件与样本**：
  * **恶意家族**：`YTStealer`（针对 YouTube 创作者的信息窃密木马，常与 `RedLine` Stealer、`Vidar` Stealer 联合投递）
  * **伪装载体与诱饵品牌**：商务合作邮件伪装为 VPN 服务商、游戏开发商或杀毒软件厂商发送含密码的“赞助合同”压缩包（内含伪装为 Word 或 PDF 文档、体积填充至超过 700 MB 的可执行木马）；破解与外挂分发渠道伪装为剪辑/音频软件（`OBS Studio`、`Adobe Premiere Pro`、`Adobe Pro`、`Filmora`、`FL Studio`、`Ableton Live`、`Antares`）、游戏及外挂（`Grand Theft Auto V`、`Counter-Strike Go` 与 `Call of Duty` 外挂、`Valorant`、`Roblox` 外挂）及付费软件破解版（`Norton Security`、`Malwarebytes`、`Discord Nitro`、`Spotify Premium`）
  * **集成开源组件**：`Chacal`（反沙箱检测）、`Rod`（无头浏览器自动化提取 Cookie）
  * **涉案 C2 与网络指标**：C2 域名 `youbot[.]solutions`（2021 年注册，关联 Google Business 上登记于墨西哥的 `Youbots Solutions LLC`）；IP 地址 `149.154.167.99`、`185.200.191.18`；VirusTotal 报告关联 URL `http://pki.goog/gsr1/gsr1.crt`
  * **样本 SHA-256 哈希**：`132f868aabbd82b36b283f0b6768133b6297de0acd5f47e6cb9a76dc07fd276a`、`0ceda63f30a539d25356dbf5c2893fb56bb66daec3c1484ca84a18b692639d83`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商务合作邮件邀约或破解软件诱导接触

* **行为序列与强迫交互**：
  1. **商务赞助邮件路径（Kaspersky 披露）**：攻击者向 YouTube 创作者或其团队对外公开的商务邮箱发送第一封合作邀约邮件，冒充真实存在的 VPN 服务商、游戏开发商甚至杀毒软件厂商洽谈产品植入推广合作。首封邮件内容正常且不附带可疑文件，创作者团队通常会按常规流程回复一份包含产品植入报价标准的邮件。
  2. **软件与游戏外挂下载路径（CloudSEK 披露）**：除商务邮件诱骗外，攻击者亦将 `YTStealer` 伪装为创作者高频使用的音视频软件（如 `Adobe Pro`、`Filmora`、`OBS Studio`、`Adobe Premiere Pro`、`FL Studio`、`Ableton Live`、`Antares`）、热门游戏及外挂（`Grand Theft Auto V`、`Counter-Strike Go`、`Call of Duty`、`Valorant`、`Roblox`）或破解软件（`Norton Security`、`Malwarebytes`、`Discord Nitro`、`Spotify Premium`），诱导受害者主动下载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（商务邮件首轮邀约）】**
> * 攻击者冒充 VPN 服务商、游戏开发商或杀毒软件厂商向博主团队发送商务合作邀请邮件，询价产品植入与赞助推广费用，以此建立初步沟通信任。

#### 阶段 2：发送加密云盘压缩包与伪装赞助合同

* **行为序列与强迫交互**：
  1. 在收到博主团队的报价回复后，攻击者发送第二封跟进邮件，附带一个加密压缩包或指向云存储服务的下载链接，并在邮件中写明解压密码，以此规避邮件网关和部分终端安全软件对压缩包内容的自动查杀。
  2. 为提升可信度，邮件中还会附上待“推广”产品关联的官方网站或社交媒体账号链接，该链接有时指向正牌公司官网，有时指向攻击者搭建的仿冒网页。
  3. 博主或团队运营人员按照邮件指示下载压缩包并输入密码解压。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（含附件密码的二次邮件）】**
> * 攻击者在跟进邮件中声称附件或云盘链接内为本次品牌赞助的「合作合同（contract）」，并主动提供压缩包解压密码及推广产品的官网/社媒链接，诱导接收方下载并解压查验合同。

#### 阶段 3：诱导双击体积膨胀的伪装文档木马

* **行为序列与强迫交互**：
  1. 压缩包解压后，受害者会看到一个或多个外观及名称与常规 Word 或 PDF 文档高度相似的文件。
  2. 这些“合同文件”体积异常庞大（单个文件超过 700 MB），既让受害者误以为包内包含高清晰度推广素材，又因超出 VirusTotal 等在线扫描平台的文件大小上限而导致安全解决方案跳过扫描。
  3. 受害者双击运行伪装成 PDF/Word 合同的恶意可执行程序，触发 `YTStealer`（以及常随同投递的 `RedLine`、`Vidar` 窃密木马）在后台静默启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主要依靠 Word/PDF 文档图标与商务合同文件名制造视觉混淆）。

#### 阶段 4：会话令牌窃取、无密码劫持频道与双倍返币直播 / 勒索

* **行为序列与强迫交互**：
  1. 木马启动后先调用 `Chacal` 检测沙箱分析环境，确认非沙箱后利用 `Rod` 在无头模式（headless mode）下驱动本地已安装的浏览器，提取 YouTube 身份认证 Cookie（Session Tokens），同时收集 YouTube 频道名称、商业化开通状态（Monetization Status）、订阅者信息与 YouTube Studio 状态，并将数据加密外传至 C2 域名 `youbot[.]solutions`；部分被窃数据与 YouTube 凭据还会在网络犯罪论坛上公开售卖。
  2. 借助窃取的会话令牌，攻击者可直接实施 Pass-the-Cookie 攻击，在不知晓账号密码且无需通过多因素认证（2FA/MFA）的情况下直接接管受害者 YouTube 账号。
  3. 攻击者随后通过两种方式变现：一种是直接向原博主勒索赎金以换取归还频道；另一种（如 Linus Tech 3 个频道被盗案）则是利用 YouTube 修改频道名称、头像和删除全部视频时无需重新输入密码或二次验证码的设计缺陷，将原频道内容清空并把频道名与头像篡改为大型科技企业官方账号（最常仿冒 `Tesla`）。
  4. 接着攻击者在被盗频道开启虚假直播，播放 Elon Musk 谈论加密货币的录像，并在直播间聊天区投放钓鱼网站链接，谎称马斯克正在派发加密货币福利，要求观众先向指定钱包转账再获取双倍返还。
  5. 为防止观众在聊天区发声揭穿骗局，诈骗分子还会提前把聊天发言门槛设置为“仅订阅本频道超过 15 年甚至 20 年的用户可发言”（而 YouTube 自身成立于 2005 年，该限制使几乎所有真实观众均无法留言）。
  6. 此类诈骗直播通常很快因“违反 YouTube 社区准则（violating YouTube’s Community Guidelines）”连同博主原频道一起被平台封禁，导致博主损失当日广告分成并不得不耗费精力向平台自证清白以恢复频道。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（被盗频道虚假直播与钓鱼页面文案）】**
> * 攻击者将被盗频道改名为特斯拉（Tesla）等大厂账号并播送 Elon Musk 谈论加密货币的录像，在聊天区投放所谓「独特加密货币促销活动（"unique cryptocurrency promotion"）」链接，宣称马斯克本人正在赠送加密货币，诱导观众向指定钱包转账以获取双倍返还。
> * 钓鱼页/直播间核心诱骗承诺（据卡巴斯基披露截图说明）：向我们转入比特币，我们将双倍返还给你（"Transfer your bitcoins to us and we’ll give you back twice as many."）。

---

### 真实样本静态逆向与代码对抗特征

* **空字节膨胀规避查杀（Null-Byte Padding）**：根据 Kaspersky 对涉案伪装合同可执行文件的二进制分析，攻击者在恶意可执行文件内部填充了大量空字节（empty spaces），将单文件体积人为膨胀至超过 `700 MB`。该手法直接突破 VirusTotal 等在线查毒服务的上传体积限制，并迫使多款终端安全软件因文件过大而自动跳过静态扫描。
* **反沙箱检测与无头浏览器会话提取**：根据 CloudSEK 技术剖析，`YTStealer` 在落地执行后首先调用开源工具 `Chacal` 执行反沙箱检测（anti-sandbox checks），判断当前是否运行于安全分析沙箱内；确认处于真实主机后，调用工具 `Rod` 以无头模式（headless mode）拉起主机上已安装的浏览器进程，精准读取 YouTube 认证 Cookie 及频道名称、商业化状态、订阅信息与 YouTube Studio 状态。
* **多家族联动窃密与 C2 归因指标**：`YTStealer` 常与 `RedLine`、`Vidar` 窃密木马捆绑投递，窃取的凭据经加密后回传至关联域名 `youbot[.]solutions`（2021 年注册，关联 Google Business 上登记于墨西哥的实体 `Youbots Solutions LLC`）。已知 VirusTotal 样本与网络指标如下：
  * SHA-256：`132f868aabbd82b36b283f0b6768133b6297de0acd5f47e6cb9a76dc07fd276a`
  * SHA-256：`0ceda63f30a539d25356dbf5c2893fb56bb66daec3c1484ca84a18b692639d83`
  * C2 / 关联 IP：`149.154.167.99`、`185.200.191.18`
  * VirusTotal 关联 URL：`http://pki.goog/gsr1/gsr1.crt`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hijacking a YouTube channel without a password - Kaspersky](https://www.kaspersky.com/blog/youtubers-takeovers/48375)
  * [YTStealer Harvesting YouTube Account Credentials - CloudSEK](https://www.cloudsek.com/threatintelligence/ytstealer-harvesting-youtube-account-credentials)
