# [APT] Bahamut组织WhatsApp投递伪装SafeChat聊天应用诱开无障碍窃密

* **攻击类型**：APT 鱼叉社交工程投递与无障碍服务自提权窃密（伪装安全加密聊天应用 `SafeChat`，内嵌 `Coverlm` / `CoverIm` 间谍软件变种）
* **活跃时间与地区**：2023 年 5 月（Meta 披露 Bahamut 虚假社交人设与恶意域名网络）至 2023 年 8 月（CYFIRMA 发现并由 Heimdal Security 与 The Hacker News 报道，Heimdal 技术分析页面更新至 2024 年 11 月 26 日） · **中东与南亚地区** · 报告未披露具体感染人数或涉案金额，但指出 Bahamut 与印度国家级黑客组织 DoNot APT（APT-C-35）存在战术技术与证书颁发机构重叠，且有强证据表明 Bahamut 代表印度特定政府部门开展行动
* **涉事软件与样本**：
  * **伪装应用**：`SafeChat`（报告中亦作 `Safe Chat`）
  * **恶意家族**：`Coverlm`（The Hacker News 文中拼写为 `CoverIm`）间谍软件变种，具备与 SpyNote 相似的无障碍自动授权及监控功能
  * **威胁组织**：`Bahamut` APT（雇佣黑客组织，TTP 与 `DoNot APT` / `APT-C-35` 高度相似）
  * **通信与加密特征**：C2 数据回传端口 **`2053`**；集成支持 `RSA`、`ECB` 与 `OAEPPadding` 的加密模块；使用 `letsencrypt` 证书以规避网络流量拦截监测
  * **实测声明高危权限（`AndroidManifest.xml`）**：无障碍服务权限（Accessibility Services）、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`OPEN_DOCUMENT_TREE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`READ_EXTERNAL_STORAGE`、`READ_SMS`、`READ_CALL_LOG`、`READ_CONTACTS`、`ACCESS_FINE_LOCATION`、`ACCESS_COARSE_LOCATION`、`READ_PHONE_STATE`、`READ_PRIVILEGED_PHONE_STATE`、`QUERY_ALL_PACKAGES`、`RECEIVE_BOOT_COMPLETED`、`FOREGROUND_SERVICE`、`POST_NOTIFICATIONS`、`ACCESS_WIFI_STATE`、`CHANGE_WIFI_STATE`、`INTERNET`、`ACCESS_NETWORK_STATE`，以及相机硬件特性 `android.hardware.camera2` 与 `android.hardware.camera.any`
  * *(注：原始安全报告未公开披露 SafeChat APK 样本的 SHA-256 或 MD5 哈希。)*

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚假人设社交建信与 WhatsApp 鱼叉投递

* **行为序列与强迫交互**：
  1. 根据 Meta 于 2023 年 5 月披露及 CYFIRMA 的关联分析，Bahamut 组织在 Facebook 与 Instagram 上长期注册并运营虚假社交账号，冒充大型科技公司的技术招聘人员、记者、学生或社会活动人士接近目标人物，以此建立信任关系。
  2. 同时，该组织运营着一张恶意域名网络，部分域名直接仿冒区域性媒体机构、政治组织或合法应用商店，宣称提供安全聊天、文件分享、网络连接服务或新闻客户端，使下载链接看上去更加可信。
  3. 在本轮针对南亚与中东目标的行动中，攻击者通过 **WhatsApp 鱼叉式网络钓鱼消息（spear phishing messages）** 直接向受害者投递恶意载荷，诱导受害者相信并下载一款名为 `SafeChat` 的聊天工具。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 据 Bleeping Computer 与 The Hacker News 转述，攻击者惯常冒充科技公司招聘官、记者、学生及活动人士与目标联络，并向受害者宣称 `SafeChat` 能为其日常对话提供“更安全的加密通信平台”（`"provides a safer platform for their conversations"`），或伪装成“安全聊天、文件共享、连接服务与新闻应用”（`"purporting to offer secure chat, file-sharing, connectivity services, or news applications"`），借此诱使受害者通过 WhatsApp 私信完成下载。

#### 阶段 2：诱导安装并借助拟真注册界面建立合法假象

* **行为序列与强迫交互**：
  1. 受害者点击 WhatsApp 中的钓鱼投递信息后，在 Android 设备上侧载安装 `SafeChat` 应用。
  2. 打开应用后，受害者看到一套高度模仿真实即时通讯软件的欺骗性交互界面（deceptive interface），应用逐步引导受害者完成看似完全正规的用户注册流程（user registration process），从而消除警觉并将其作为后台间谍模块的掩护外壳。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Heimdal Security 报告指出，`SafeChat` 拥有高度仿真的聊天应用外观，通过引导受害者走完看似合法的用户注册向导来提升可信度、掩护恶意软件驻留（原文未逐字摘录具体注册页英文或当地语言文案）。

#### 阶段 3：诱导开启无障碍服务与电池优化豁免，执行自动点击自提权

* **行为序列与强迫交互**：
  1. 在注册与初始化关键步骤中，`SafeChat` 向受害者弹出请求，诱导其为应用授予 **Android 无障碍服务（Accessibility Services）** 权限。
  2. 同时，应用请求用户同意将其排除在 **Android 电池优化子系统之外（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）**，确保即使用户未主动打开或操作聊天界面，后台恶意进程依然持续保持活跃。
  3. 一旦受害者开启无障碍服务，恶意软件即滥用该权限在系统弹窗界面上**自动点击批准**后续所有敏感权限，无需用户再次逐项确认，从而一次性攫取受害者的通讯录、短信、通话记录、外部存储及精确 GPS 定位权限。
* **真实诱骗原话 / 界面文案**：原文未逐字摘录端内请求开启无障碍服务及电池优化白名单的具体弹窗文案。

![阶段 3 实景（报告原图）：SafeChat 恶意 APK 的 AndroidManifest.xml 权限列表截图，显示其声明无障碍相关配合权限及电池优化豁免、短信、通话记录、通讯录、精准定位、全盘存储管理与安装卸载包权限](../../../../assets/report_screenshots/p1_perm/heimdalsecurity-com-b0786eb549_5b7bebda.png)

#### 阶段 4：跨应用定向窃密与加密外传 C2

* **行为序列与强迫交互**：
  1. 完成自提权后，`SafeChat`（Coverlm / CoverIm）全面采集设备上的**通讯录、短信内容、通话记录、外部存储文件与精确 GPS 地理位置**，并可利用 `REQUEST_INSTALL_PACKAGES` 等权限在受控设备上安装额外应用。
  2. 恶意软件同时在 `AndroidManifest.xml` 中设计了通过 `Intent` 与 `OPEN_DOCUMENT_TREE` 权限定位特定目录的交互机制，定向从受害者设备上已安装的主流通讯软件中窃取对话与用户数据，明确针对目标包括 **Telegram、Signal、WhatsApp、Viber、Facebook Messenger 与 imo**。
  3. 专有的数据外传模块将窃得数据经由支持 `RSA`、`ECB`、`OAEPPadding` 的加密模块封装后，通过采用 `letsencrypt` 证书的加密信道经由 C2 服务器的 **`2053` 端口**持续外传给攻击者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的端内界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 权限声明明细（依据报告截图实证）**：
  * 核心窃密与监控权限：`READ_SMS`、`READ_CALL_LOG`、`READ_CONTACTS`、`ACCESS_FINE_LOCATION`、`ACCESS_COARSE_LOCATION`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`MANAGE_EXTERNAL_STORAGE`、`READ_PHONE_STATE`、`READ_PRIVILEGED_PHONE_STATE`。
  * 持久化、自提权与包管理权限：`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（在清单中重复声明两次）、`RECEIVE_BOOT_COMPLETED`、`FOREGROUND_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`QUERY_ALL_PACKAGES`、`POST_NOTIFICATIONS`。
  * 网络与硬件特性声明：`INTERNET`、`ACCESS_NETWORK_STATE`、`ACCESS_WIFI_STATE`、`CHANGE_WIFI_STATE`，以及 `android.hardware.camera2` 与 `android.hardware.camera.any`。
* **跨应用目录访问与网络抗拦截特征**：
  * 在 `AndroidManifest.xml` 中配置针对已安装社交软件的 `Intent` 交互逻辑，配合 `OPEN_DOCUMENT_TREE` 权限选择特定存储目录并读取对应应用数据。
  * 数据回传阶段使用 `RSA` / `ECB` / `OAEPPadding` 算法对载荷加密，并部署 `letsencrypt` 证书通过 `2053` 端口连接 C2 服务器。
  * 归因指纹：与印度国家级黑客组织 DoNot APT（APT-C-35）在证书颁发机构（CA）、窃密手法、目标地域及 Android 应用投递模式上存在显著重叠。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Heimdal Security: Bahamut SafeChat Android Spyware Analysis](https://heimdalsecurity.com/blog/fake-android-app-used-to-exfiltrate-signal-and-whatsapp-user-data)
  * [The Hacker News: Bahamut SafeChat CoverIm Campaign](https://thehackernews.com/2023/08/european-bank-customers-targeted-in.html)
