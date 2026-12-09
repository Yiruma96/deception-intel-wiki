# [APT] Arid Viper搭建巴勒斯坦民政登记与LapizaChat聊天网诱导开启未知来源侧载AridSpy监控案

* **攻击类型**：APT 移动间谍软件攻击（高仿政务/通讯/求职网站动态 JS 分发 + 诱导开启未知来源安装侧载 + 合法业务功能掩护与两阶段动态载荷加载）
* **活跃时间与地区**：自 2022 年起共发现 5 轮定向活动，截至 2024 年 6 月 13 日报告发布时仍有 3 轮活动持续活跃 · 巴勒斯坦与埃及（ESET 在两地均检测到 `AridSpy` 感染实例，其中巴勒斯坦境内检测到的多数实例均为伪装的「巴勒斯坦民政登记」恶意应用） · ESET 以中等置信度（medium confidence）归因于中东 APT 组织 `Arid Viper`（又名 `APT-C-23`、`Desert Falcons`、`Two-tailed Scorpion`）
* **涉事软件与样本**：
  * **恶意家族**：`AridSpy`（多阶段 Android 远程控制木马 / 间谍软件）
  * **伪装应用与被木马化正版载体（5 类）**：
    1. **巴勒斯坦民政登记应用（Palestinian Civil Registry app）**：仿照此前曾在 Google Play 上架的正版应用，但非原包重打包，而是攻击者疑似逆向正版应用后自建客户端层并直连原正版服务器获取真实查询数据
    2. **`LapizaChat`**：基于正版加密通讯应用 `StealthChat: Private Messaging` 捆绑植入 `AridSpy` 恶意代码的木马化版本
    3. **`NortirChat`**：在 `LapizaChat` 之后启动的另一轮活动，基于正版加密通讯应用 `Session` 植入 `AridSpy`
    4. **`ReblyChat`**：同期针对通讯软件的另一轮活动，基于正版通讯应用 `Voxer Walkie Talkie Messenger` 植入 `AridSpy`
    5. **求职招聘应用（job offering app）**：冒充提供工作机会的招聘类 Android 应用
  * **分发载体与 C2 基础设施**：5 个未上架 Google Play 的独立专用仿冒网站（前端同源执行 `myScript.js` 生成恶意 APK 下载路径）；后端采用 **Firebase C&C 服务器**（下发控制指令）与**文件上传 C&C 服务器（File upload C&C server）**分离架构
  * **高危权限与窃密范围**：设备位置、通讯录、通话记录、短信内容、照片缩略图、录制视频缩略图、通话录音、环境周围录音、恶意程序偷拍照片、WhatsApp 数据库（含聊天记录与联系人）、默认浏览器/Chrome/Samsung Browser/Firefox 的书签与搜索历史、外部存储文件、Facebook Messenger 与 WhatsApp 通信记录、全部收到的通知等
  * **包名与哈希**：本篇 ESET 官方新闻通稿原文未直接披露具体 APK 包名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：架设专属仿冒网站与同源 `myScript.js` 动态投递

* **行为序列与强迫交互**：
  1. 攻击者搭建 5 个独立网站，分别冒充私密聊天应用（`LapizaChat`、`NortirChat`、`ReblyChat`）、求职招聘应用以及「巴勒斯坦民政登记处（Palestinian Civil Registry）」应用；上述应用从未通过 Google Play 上架，仅通过第三方专用网站独家分发。
  2. 其中三款通讯载体（`LapizaChat`、`NortirChat`、`ReblyChat`）直接基于正版 `StealthChat: Private Messaging`、`Session` 与 `Voxer Walkie Talkie Messenger` 捆绑植入 `AridSpy` 代码；而「巴勒斯坦民政登记」应用则由攻击者疑似逆向原 Google Play 应用后自建客户端层实现。
  3. 当受害者访问仿冒网站并点击页面上的下载按钮（download button）时，站点同源托管的脚本 `myScript.js` 随即被执行，动态生成并返回对应恶意 APK 安装包的真实下载 URL，启动文件下载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者通过 5 个专门架设的仿冒官网，分别以「巴勒斯坦民政登记查询服务」、求职招聘平台及高安全性私密聊天软件（`LapizaChat`、`NortirChat`、`ReblyChat`）为名义，说服潜在受害者点击网页下载按钮获取并安装功能看似完全正常的应用。

#### 阶段 2：诱导用户手动开启「允许安装未知来源应用」完成侧载

* **行为序列与强迫交互**：
  1. 由于木马化 APK 下载自第三方网页而非 Google Play 商店，Android 系统默认阻止非商店来源安装包执行。
  2. 下载与安装引导流程明确要求潜在受害者在系统设置中手动启用非默认安全选项——**允许安装来自未知来源的应用（enable the non-default Android option to install apps from unknown sources）**。
  3. 急需查询民政户籍、求职或使用私密通讯工具的目标用户按指引关闭侧载限制，手动完成木马化 APK 的本地安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 因应用均来自第三方网站且从未登陆 Google Play，引导流程要求潜在受害者手动开启 Android 系统的非默认选项「安装来自未知来源的应用（install apps from unknown sources）」，以放行恶意 APK 安装。

#### 阶段 3：合法前台业务功能掩护授权与一阶段载荷释放

* **行为序列与强迫交互**：
  1. 应用安装并打开后，由于其保留了正版应用界面（如 `LapizaChat` 等可提供真实聊天功能，「巴勒斯坦民政登记」甚至会直接请求原正版应用的合法服务器返回真实登记数据），用户在使用过程中会基于正常的聊天、求职或政务查询预期，顺畅授予应用所需的位置、通讯录、通话记录、短信、存储及音视频采集等权限。
  2. 在合法前台界面运行的同时，木马化应用在后台启动多阶段感染链：首先下载并请求用户安装一阶段载荷（First-stage payload），一阶段载荷随后连接 **Firebase C&C 服务器** 接收远程命令，以实现代码拆分与安全检测规避。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：自动加载二阶段载荷、事件驱动窃密与自停用隐匿

* **行为序列与强迫交互**：
  1. 一阶段载荷按照指令从远程下载、自动加载并直接控制二阶段核心间谍载荷（Second-stage payload）。
  2. 数据收集与上传通过两种机制触发：一是直接接收 Firebase C&C 服务器下发的控制命令；二是监听设备特定触发事件——包括**网络连通性变化、应用安装或卸载、接听或拨出电话、发送或接收短信、连接或断开充电器、以及设备重启**。
  3. 上述任一条件满足后，二阶段载荷立即采集设备位置、通讯录、通话记录、短信、照片与视频缩略图、通话及环境录音、恶意程序主动拍摄的照片、含聊天与联系人的 WhatsApp 数据库、默认浏览器/Chrome/Samsung Browser/Firefox 的书签与搜索历史、外部存储文件、Facebook Messenger 与 WhatsApp 聊天记录以及所有接收到的系统/应用通知，并将窃取内容持续回传至独立的**文件上传 C&C 服务器（File upload C&C server）**。
  4. 为逃避网络层检测（尤其是 C&C 通信特征识别），`AridSpy` 在代码中内建了自我停用（deactivate itself）机制，可在需要时主动暂停通信活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：ESET 披露的 AridSpy 全链路渗透架构图（包含 myScript.js 动态生成下载地址、手动安装木马化应用、一阶段连接 Firebase C&C 与二阶段上传至文件上传 C&C）](../../../../assets/report_screenshots/p1_perm/www-eset-com-b472ae3a05_96e3b5b9.png)

---

### 真实样本静态逆向与代码对抗特征

* **动态路径生成脚本（`myScript.js`）**：分发网站不直接暴露静态 APK 直链，而是在用户触发下载按钮时调用同源 `myScript.js` 动态构造并返回恶意安装包下载路径。
* **两类伪装实现机制**：针对 `StealthChat`（`LapizaChat`）、`Session`（`NortirChat`）、`Voxer`（`ReblyChat`）采用正版 APK 反编译后捆绑 `AridSpy` 恶意代码重打包的方式；针对「巴勒斯坦民政登记」应用则逆向原 Google Play 应用接口并重写客户端层，直连正版业务后端服务器拉取数据，从而兼具高仿真度与完整可用性。
* **分阶段载荷与双 C&C 分离**：恶意程序拆分为「木马宿主应用 → 一阶段加载器（对接 Firebase C&C 接收控制指令）→ 二阶段窃密载荷（自动加载执行，并将采集数据上传至独立的 File upload C&C 服务器）」以降低单包静态特征暴露风险。
* **广播事件驱动与自停用反检测逻辑**：代码内置网络变化、应用装卸、通话/短信事件、充电插拔与系统重启监听器以自动触发窃密；同时在代码层面实现自我停用开关（deactivate itself），专门用于规避 C&C 通信网络检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Arid Viper Group Poisons Palestinian Civil Registry & LapizaChat Apps with AridSpy - ESET](https://www.eset.com/us/about/newsroom/research/eset-research-arid-viper-group-targets-middle-east-again-poisons-palestinian-app-with-aridspy-spyware-1)
