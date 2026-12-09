# [事件] OSX.Wirenet跨平台后门伪装常用工具诱导macOS用户运行窃取浏览器与客户端密码及击键记录案

* **攻击类型**：高危权限诱导 · 跨平台密码窃密后门与浏览器零日漏洞协同投递（凭据窃取、击键记录与屏幕截取）
* **活跃时间与地区**：2012 年 8 月 30 日（`Wirenet` 首次披露）及 2019 年 6 月 26 日（`OSX.Netwire/Wirenet` 联合攻击披露） · 全球范围（2019 年波次明确针对某加密货币交易所） · 定量指标：原文未披露具体感染设备数量或涉案金额
* **涉事软件与样本**：恶意家族：`Wirenet`（`BackDoor.Wirenet.1`）、2019 年新变体 `OSX.Netwire/Wirenet`（`Netwire.A`）及协同投递的 `OSX.Mokes`（`Mokes.B`）；利用漏洞：2 个 Firefox 零日漏洞（2019 年 6 月波次）；受针对应用：Firefox、Chrome、Chromium、Opera 浏览器（2012 年报告指出似乎未针对 Safari），以及 Thunderbird 邮件客户端、SeaMonkey 网络套件、Pidgin 即时通讯客户端；2019 年关联伪装持久化名称（`Mokes.B`）：`App Store`、`Chrome`、`Dropbox`、`Firefox`、`Spotlightd`、`Skype`（并在 `~/Library/Application Support` 目录释放以 MD5 字符串命名的零字节追踪文件）；C2 服务器：`212.7.208.65`（使用 AES 加密通信）；样本哈希（SHA-256，2019 年 SentinelOne 披露关联样本）：`97200b2b005e60a1c6077eea56fc4bb3e08196f14ed692b9422c96686fbfc3ad`；披露机构：Doctor Web（2012）、SentinelOne（2019）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与投递入口

* **行为序列与强迫交互**：
  1. **2012 年初版波次（`Wirenet`）**：俄罗斯安全厂商 Doctor Web 发现首款专门针对 Linux 与 Mac OS X 用户的跨平台密码窃密后门木马 `Wirenet`；报告发布时研究人员仍在调查其具体传播途径，尚未披露具体诱饵载体。
  2. **2019 年演进波次（`OSX.Netwire/Wirenet` / `Netwire.A`）**：2019 年 6 月 26 日披露的行动中，网络犯罪团伙定向针对一家加密货币交易所发起攻击，利用两个此前未公开的 Firefox 零日漏洞作为投递入口，向运行未打补丁版本 Firefox 的 macOS 用户植入此前未见的 `OSX.Mokes`（`Mokes.B`）与 `OSX.Netwire/Wirenet`（`Netwire.A`）两个后门变体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内载荷落地与隐蔽持久化驻留

* **行为序列与强迫交互**：
  1. 恶意载荷在受害者 macOS 设备落地后静默部署后台后门进程。
  2. 在 2019 年联合攻击波次中，协同投递的 `Mokes.B` 采用用户高度熟悉的系统或常用软件名称作为持久化代理名称以降低怀疑，包括 `App Store`、`Chrome`、`Dropbox`、`Firefox`、`Spotlightd` 与 `Skype`。
  3. 同时在 `~/Library/Application Support` 目录下写入一个零字节追踪文件，其文件名为与上述六组伪装名称对应的 MD5 字符串。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 2019 年协同驻留的 `Mokes.B` 后门将持久化代理伪装命名为 `App Store`、`Chrome`、`Dropbox`、`Firefox`、`Spotlightd` 与 `Skype` 等 macOS 用户熟悉的正规应用名称，以此规避用户疑心（原文描述为“installs persistence agents using familiar names to avoid user suspicions. These include ‘App Store’, ‘Chrome’, ‘Dropbox’, ‘Firefox’. ‘Spotlightd’ and ‘Skype’”）。

#### 阶段 3：跨应用凭据读取、击键监听与截屏窃密

* **行为序列与强迫交互**：
  1. **2012 年 `Wirenet` 窃密行为**：木马在后台记录用户在 Firefox、Chrome、Chromium 与 Opera 浏览器中实时输入的密码（Doctor Web 指出其似乎不记录 Safari 中的密码输入）。
  2. 同时扫描并窃取跨平台开源应用本地保存的凭据，覆盖邮件客户端 Thunderbird、网络套件 SeaMonkey 以及即时通讯客户端 Pidgin 中存储的账号密码。
  3. **2019 年 `Netwire.A` / `Mokes.B` 窃密能力**：SentinelOne 指出，受 `Mokes.B` 或 `Netwire.A` 感染的 macOS 设备均面临强力后门威胁，攻击者可在后台实施屏幕截图（capture screenshots）、记录键盘击键（record keystrokes）并批量外传用户数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：AES 加密通道回传与远控数据收割

* **行为序列与强迫交互**：
  1. 在 2012 年 `Wirenet` 样本中，木马使用高级加密标准（AES，Advanced Encryption Standard）与位于 `212.7.208.65` 的控制服务器建立加密通信信道，将窃取的浏览器输入密码与客户端存储凭据打包发送至该 C2 服务器。
  2. 在 2019 年针对加密货币交易所的攻击波次中，后门通过远控通道持续外传受害 macOS 用户的击键记录、屏幕快照与本地数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cross-platform Wirenet Trojan targets Mac and Linux users](https://www.helpnetsecurity.com/2012/08/30/cross-platform-wirenet-trojan-targets-mac-and-linux-users)
  * [10 macOS Malware Outbreaks from 2019: Mokes and Netwire/Wirenet](https://www.sentinelone.com/blog/macos-malware-2019-first-six-months)
