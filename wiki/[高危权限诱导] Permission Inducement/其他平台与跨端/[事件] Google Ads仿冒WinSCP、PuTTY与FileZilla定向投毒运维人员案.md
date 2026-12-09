# [事件] Google Ads仿冒WinSCP、PuTTY与FileZilla定向投毒运维人员案

* **攻击类型**：高危权限诱导 / 搜索引擎恶意广告投毒（Malvertising）、品牌词竞价叠加斗篷欺骗（Cloaking）、形近域名仿冒运维工具（Typosquatting）及借管理员高权限执行重命名签名可执行文件 DLL 侧加载植入初始访问木马与勒索软件
* **活跃时间与地区**：2024年4月 – 2024年6月集中披露（2024年4月 ThreatDown by Malwarebytes 披露针对北美地区本地化投放的 PuTTY 与 FileZilla 虚假 Google 广告；2024年5月 Rapid7 披露通过搜索引擎恶意广告分发的木马化 WinSCP 与 PuTTY 安装包；2024年6月17日 Bkav 发布 Windows 管理员受攻击预警；Devolutions 亦实测披露自身品牌遭同类广告仿冒，且在 Rapid7 追踪的至少一起案例中已演进至勒索软件部署企图） · 北美及全球企业 IT 系统管理员（Windows 环境）
* **涉事软件与样本**：
  * 被仿冒的运维与管理工具：PuTTY（正版官网 `https://www.chiark.greenend.org.uk/~sgtatham/putty/`）、WinSCP（正版官网 `winscp.net`）、FileZilla、Devolutions Remote Desktop Manager（正版官网 `devolutions.net`）、UniGetUI（正版入口 `devolutions.net/unigetui` 等）；报告另列举近年同类搜索引擎广告仿冒高频软件包括 Keepass、CPU-Z、Notepad++、Grammarly、MSI Afterburner、Slack、Dashlane、7-Zip、CCleaner、VLC、Malwarebytes、Audacity、μTorrent、OBS、Ring、AnyDesk、Libre Office、Teamviewer、Thunderbird 与 Brave
  * 仿冒形近域名：`puutty.org` / `puutty[.]org`、`wnscp[.]net`、`vvinscp[.]net`、`deevolution[.]app`、`remotedeskmanager[.]com`；以及第三方非官方仿冒站点 `wingetui[.]com`、`unigetui[.]org`、`unigetui[.]com`
  * 恶意家族与载荷形态：Nitrogen 初始访问木马（Initial Access Malware）、ZIP 压缩包内捆绑重命名后的合法 Python 可执行文件 `setup.exe`（DLL 侧加载恶意 DLL）及静默下载执行数据加密勒索病毒（Ransomware）
  * 报告未披露具体样本 SHA-256/MD5 哈希或 C2 IP

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（品牌词竞价置顶广告与广告审核斗篷绕过）

* **行为序列与强迫交互**：
  1. 攻击者不再被动等待用户输入错别字域名，而是直接在 Google 搜索针对运维人员日常高频工具的品牌词与产品名（如 `PuTTY`、`WinSCP`、`FileZilla`、`devolutions`）购买搜索竞价广告，使恶意链接以「赞助商（Sponsored）」结果形式排在真实官网之前的搜索最顶端。
  2. 为通过广告平台的合规审核与自动化安全扫描，攻击者在仿冒站点部署「斗篷（Cloaking）」机制：当审核员或自动化爬虫访问时展示完全无害的正常内容（例如 Devolutions CEO David Hervieux 实测搜索 `devolutions` 时点入的赞助广告形近域 `deevolution[.]app`，对普通或审查流量仅展示一篇 2013 年的 Remote Desktop Manager 旧评测页面，而该团队同时发现了另一个仿冒域 `remotedeskmanager[.]com`）。
  3. 当被定向圈定的目标访客（如 ThreatDown 观测到的北美地区企业 IT 运维人员）点击广告时，斗篷后端将其重定向至伪装的恶意下载页面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 搜索引擎顶部广告位以 `"Sponsored"`（赞助商/广告）标识呈现品牌名称并绑定视觉高度相似的形近域名（如 `puutty.org`、`wnscp[.]net`、`vvinscp[.]net`、`deevolution[.]app`、`remotedeskmanager[.]com`），诱导检索官方下载入口的运维人员点击；审核流量下则展示旧版软件评测等无害诱饵页以伪装正常站点。

#### 阶段 2：诱导进入与下载（形近域名下载木马化压缩包 / 安装器）

* **行为序列与强迫交互**：
  1. 目标 IT 管理员或系统运维人员误以为置顶广告即为官方下载通道，点击进入形近域名站后下载看似正常的 Windows 安装包（如 `.zip` 压缩包或 `setup.exe` 安装程序）。
  2. 2024 年 4 月 ThreatDown 报告指出北美受害者由此下载并被诱骗运行伪装为 PuTTY 和 FileZilla 的安装程序；5 月 Rapid7 进一步记录到针对 WinSCP 和 PuTTY 的木马化安装器；6 月 Bkav 报告确认受害者点击 `puutty.org`、`wnscp[.]net`、`vvinscp[.]net` 等链接后会下载并启动一个 ZIP 压缩包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Bkav 安全报告配图展示仿冒域名 puutty(.)org 借 Windows 运维工具下载实施勒索投毒的攻击关联](../../assets/report_screenshots/p1_perm/www-bkav-com-5e0bc16a45_2dd84d62.png)

#### 阶段 3：端内强迫交互与高权限落地（管理员权限执行重命名 Python 与正版程序障眼法）

* **行为序列与强迫交互**：
  1. 运维人员通常在其 Windows 工作站上持有本地管理员权限（administrator rights）且频繁操作远程连接与凭据管理工具，因此往往直接以高权限放行运行下载的安装包。
  2. 在 Rapid7 披露的 WinSCP/PuTTY 投毒链中，压缩包内包含一个名为 `setup.exe` 的文件，该文件实际上是经过重命名的合法 Python 可执行文件（附带合法数字签名），一旦运行即会自动侧加载置于同一文件夹下的恶意 DLL，借此绕过仅校验“文件是否有数字签名”而未核对“发布者身份”的人工检查。
  3. 与此同时，Bkav 报告指出该恶意 ZIP 启动后会在前台主动下载并运行正版的 PuTTY 或 WinSCP 软件以安抚并迷惑管理员（让受害者以为工具安装一切正常），而恶意进程则在后台静默执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意压缩包以 `setup.exe` 安装入口形式运行，并在前台自动下载启动正版 PuTTY / WinSCP 客户端界面作为掩护，使运维人员误以为完成了正常软件安装。

#### 阶段 4：窃密、横向移动与勒索软件部署（Nitrogen 初始访问与数据加密）

* **行为序列与强迫交互**：
  1. 借助运维终端本身具备的管理员高权限，上述执行链在受害者企业工作站静默植入 **Nitrogen** 初始访问恶意软件（initial access malware），或直接静默下载执行数据加密勒索病毒。
  2. 攻击者依托在企业 IT 管理员终端获取的高权限立足点（elevated foothold）接入内网凭证与生产系统，进一步窃取企业敏感数据，并向内网横向渗透部署勒索软件加密数据（Rapid7 观测到至少一起案例直接导致了勒索软件部署企图）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **合法签名文件重命名与 DLL 侧加载（DLL Side-loading）**：根据 Devolutions 引述 Rapid7 的样本分析，下载压缩包内的 `setup.exe` 并非原生安装器，而是将合法签名的 Python 官方可执行文件重命名后的副本；该可执行文件在管理员运行后直接加载同目录下的恶意 DLL，以此对抗 Windows 属性面板中“是否具备数字签名（Digital Signatures）”的浅层人工核验。
* **真假双路执行障眼法（Legitimate Decoy Execution）**：Bkav 分析指出，恶意 `.zip` 启动后同时执行两套逻辑——前台下载并拉起正版 PuTTY/WinSCP 客户端欺骗用户感知，后台静默拉取并执行控制终端与加密数据的恶意载荷。
* **服务端斗篷分流（Server-side Cloaking）**：形近域网站依据访客指纹/来源动态分流，向广告审查员与自动化扫描器返回旧版软件评测等静态无害页面（如 `deevolution[.]app` 展示 2013 年 Remote Desktop Manager 评测），仅对定向目标流量下发恶意安装包。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malvertising: how fake ads target sysadmin tools - Devolutions](https://devolutions.net/blog/malvertising-how-fake-ads-target-sysadmin-tools)
  * [Ransomware attacks Windows administrators via Google Ads - Bkav](https://www.bkav.com/top-new/-/view-content/2040986/ransomware-virus-attacks-windows-administrators-by-taking-advantage-of-google-advertising)
