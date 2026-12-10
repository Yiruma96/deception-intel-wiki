# [事件] ESET首发披露阿联酋ProSpy与ToSpy间谍链（2025-10）：仿冒Signal加密插件与假三星商店ToTok侧载窃密

* **攻击类型**：Android 间谍软件侧载（虚构安全加密通信插件与高仿厂商应用商店页面分发恶意替代包）
* **活跃时间与地区**：2025-10-02 由 ESET 研究员 Lukáš Štefanko 披露 · 阿拉伯联合酋长国（UAE）及中东地区注重加密通信隐私的 Android 用户 · 依据当前归档来源，原文未披露具体感染数量或涉案金额
* **涉事软件与样本**：恶意家族 `Android/Spy.ProSpy`、`Android/Spy.ToSpy`；伪装载体与平台（虚构的「Signal Encryption Plugin（Signal 加密插件）」、ToTok 升级包，以及高仿 Samsung Galaxy Store 界面分发的恶意版 ToTok，均未上架官方应用商店）；涉事钓鱼域名（`signal.ct[.]ws`、`encryption-plug-in-signal.com-ae[.]net` 等 `*.com-ae[.]net` 地域定向域名）；高危权限与窃密目标（存储、联系人与后台运行权限，持续窃取本地文档、相册媒体、完整通讯录及加密通讯软件本地聊天备份文件并回传至活跃 C2 服务器；当前已抓取归档来源未包含具体包名或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：隐私刚需精准引流与专属钓鱼站仿冒

* **行为序列与强迫交互**：
  1. 攻击者针对阿联酋地区对端到端加密通讯与已下架通讯应用 ToTok 存在刚需的隐私敏感群体，同步发起两支未公开的 Android 间谍活动（`ProSpy` 与 `ToSpy`）。
  2. 在 `ProSpy` 行动中，攻击者注册 `signal.ct[.]ws`、`encryption-plug-in-signal.com-ae[.]net` 等具有阿联酋地域特征（`*.com-ae[.]net`）的钓鱼域名，虚构官方根本不存在的「Signal Encryption Plugin（Signal 加密插件）」或伪造 ToTok 升级包诱骗下载。
  3. 在 `ToSpy` 行动中，攻击者搭建高度仿冒 Samsung Galaxy Store（三星应用商店）的外部钓鱼页面，填补 ToTok 从官方应用商店下架后的下载空白，诱导用户侧载恶意版 ToTok APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼页面虚构「Signal Encryption Plugin（Signal 加密插件）」及 ToTok 升级包概念，或高仿 Samsung Galaxy Store 商店界面提供恶意版 ToTok 下载入口。

#### 阶段 2：借升级借口诱导开启“未知来源”手动侧载

* **行为序列与强迫交互**：
  1. 由于两款木马均未上架 Google Play 或真实 Samsung Galaxy Store，钓鱼页面以官方插件或更新包仅支持独立安装包升级为借口，引导用户在 Android 系统设置中手动开启允许安装未知来源应用权限。
  2. 用户确认安装后，完成 `ProSpy` 或 `ToSpy` 载荷的本地侧载落地。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 页面宣称该“官方插件”或更新仅支持独立安装包升级，引导用户手动放行未知来源安装权限完成侧载。

#### 阶段 3：以加密增强或同步记录为名申请权限并建立驻留

* **行为序列与强迫交互**：
  1. 恶意应用启动后，继续沿用“增强聊天加密安全性”或“同步恢复历史聊天记录”等借口，诱导受害者授予外部存储读写、通讯录读取及后台持久化运行权限。
  2. 应用随后在终端建立常驻后台监控能力，保持对外部存储与社交备份目录的持续访问。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用内以增强聊天加密或同步历史记录为由申请存储、联系人及后台运行权限。

#### 阶段 4：直取本地聊天备份与敏感文件加密外传

* **行为序列与强迫交互**：
  1. 获权后，间谍软件绕过通讯软件自身的传输层加密，直接扫描外部存储中其他即时通讯应用留存的本地聊天备份文件。
  2. 同步静默收集受害者设备中的敏感文档、相册媒体文件及完整通讯录。
  3. 上述敏感数据经加密打包后，持续回传至处于活跃运作状态的攻击者 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New spyware campaigns target privacy-conscious Android users in the UAE - ESET](https://www.eset.com/blog/en/research/new-spyware-campaigns-target-privacy-conscious-android-users-uae)
* [ESET Research discovers new spyware posing as messaging apps targeting users in the UAE](https://www.eset.com/us/about/newsroom/research/eset-research-new-spyware-messaging-apps-users-uae)
