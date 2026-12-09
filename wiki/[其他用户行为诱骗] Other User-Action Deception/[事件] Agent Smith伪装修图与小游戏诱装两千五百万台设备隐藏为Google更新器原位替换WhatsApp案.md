# [事件] Agent Smith伪装修图与小游戏诱装两千五百万台设备隐藏为Google更新器原位替换WhatsApp案

* **攻击类型**：Android 多阶段投放与设备端即时重打包寄生攻击（第三方应用商店诱饵应用 + 隐藏桌面图标系统组件伪装 + 利用 Android 漏洞静默原位替换正版应用）
* **活跃时间与地区**：2019 年 7 月由 Check Point Research 公开披露 · 印度与南亚及全球范围（主要集中于印度约 1,500 万台设备，以及巴基斯坦、孟加拉国，并在美国、英国、澳大利亚等西方国家录得数千起感染） · 全球累计感染约 2,500 万台 Android 设备
* **涉事软件与样本**：传播平台（第三方应用商店 `9Apps` 为主，少量投放器曾上架 Google Play 后被谷歌下架） · 伪装诱饵应用（照片美化工具、休闲游戏及成人内容应用，含 `Ludo Master`、`Blockman Go`、`Color Phone Flash` 等） · 恶意核心伪装标识（`Google Updater`、`Google Update for U`、包名 `com.google.vending`） · 家族代号（`Agent Smith`，MITRE ATT&CK 软件编号 `S0440`） · 遭原位篡改替换的合法目标应用（`WhatsApp`、`Opera`、`Flipkart`、`MX Player`、`Lenovo AnyShare` 及 `Jio` 系列应用等） · 原文公开摘要未披露具体 SHA-256/MD5 哈希或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方市场投放伪装工具与休闲小游戏吸引侧载

* **行为序列与强迫交互**：
  1. 攻击者将看似无害的照片美化工具、休闲小游戏或成人主题应用作为第一阶段投放器（Dropper），大批量上传至受众广泛的第三方 Android 应用市场（以阿里巴巴旗下 UCWeb 运营的 `9Apps` 为主，另有少量尝试渗透 Google Play）。
  2. 用户在第三方应用市场下载并允许安装（侧载）诸如 `Ludo Master`、`Blockman Go`、`Color Phone Flash` 等诱饵应用。
  3. 诱饵应用在前台向用户提供正常的修图、游戏或工具功能作为掩护，降低受害者防备。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱饵应用在第三方应用商店以看似无害的修图工具、成人应用及 `"Ludo Master"`、`"Blockman Go"`、`"Color Phone Flash"` 等热门休闲游戏名义吸引用户主动下载安装。

#### 阶段 2：后台解密释放伪装为 Google 更新器的无图标核心包

* **行为序列与强迫交互**：
  1. 诱饵应用在后台悄悄解包其内置的加密核心恶意载荷。
  2. 核心恶意模块将自身名称与包名伪装成合法的 Google 系统更新组件（包括 `"Google Updater"`、`"Google Update for U"` 及 `com.google.vending`）。
  3. 核心模块隐藏自身在设备应用启动器（Application Launcher）中的桌面图标（对应 MITRE ATT&CK `S0440` 记录行为），使机主在桌面与应用列表中无法察觉其存在。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 核心恶意组件在设备端以 `"Google Updater"`、`"Google Update for U"` 及 `com.google.vending` 等仿冒 Google 官方更新程序的名称与包名存在，伪装成系统级更新组件以规避用户与系统怀疑。

#### 阶段 3：扫描本机热门应用并即时解包注入恶意广告模块

* **行为序列与强迫交互**：
  1. 伪装为“Google 更新器”的核心模块持续扫描受害者设备上已安装的应用程序，并与内置的硬编码热门应用目标清单比对。
  2. 一旦命中 `WhatsApp`、`Opera`、`Flipkart`、`MX Player`、`Lenovo AnyShare` 或 `Jio` 系列等高活跃度正版应用，恶意模块即在设备本地提取目标应用的基础 APK 文件。
  3. 恶意程序随后以自动化即时修补（Just-In-Time Patching）方式，将欺诈性广告展示代码直接注入合法 APK 中并重新打包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：利用 Android 漏洞静默原位替换正版应用实施广告变现

* **行为序列与强迫交互**：
  1. 恶意模块利用 Android 体系中的已知安全漏洞（包括 **Janus**、**Bundle** 与 **Man-in-the-Disk** 机制缺陷），在无需用户交互或额外确认授权的情况下，将本地重打包的篡改版 APK 以“更新覆盖”形式静默重装到设备上，原位替换正版 `WhatsApp` 等常用软件。
  2. 每当受害者像往常一样打开被替换的 `WhatsApp`、浏览器或电商应用时，被注入的恶意模块便触发强制、欺诈性广告展示并劫持合法广告分成收益。
  3. Check Point 研究人员指出，鉴于该恶意代码已具备绕过校验并接管 `WhatsApp` 等受信任应用代码的能力，其技术架构亦具备被进一步武器化用于银行凭据窃取、键盘记录、私密消息拦截与音视频窃听的高危风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Agent Smith: A New Species of Mobile Malware Infecting 25 Million Android Devices](https://research.checkpoint.com/2019/agent-smith-a-new-species-of-mobile-malware)
