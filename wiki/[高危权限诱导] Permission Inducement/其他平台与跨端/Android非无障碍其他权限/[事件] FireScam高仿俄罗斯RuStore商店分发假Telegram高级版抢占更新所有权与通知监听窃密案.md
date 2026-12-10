# [事件] FireScam高仿俄罗斯RuStore商店分发假Telegram高级版抢占更新所有权与通知监听窃密案

* **攻击类型**：高仿官方应用商店钓鱼分发 + 释放器两阶段侧载 + 滥用 `ENFORCE_UPDATE_OWNERSHIP` 持久化锁权 + 假 WebView 登录凭据窃取与多维权限（通知监听/短信/通话记录/剪贴板）实时监控
* **活跃时间与地区**：2025 年 1 月（Cyfirma、The Hacker News 与 ThaiCERT 于 2025 年 1 月 6 日公开披露） · 俄罗斯及俄语区为主并波及全球 Telegram 用户（仿冒俄罗斯科技巨头 VK 于 2022 年推出作为 Google Play 与 App Store 替代品的官方应用市场 RuStore，同站点还托管疑似仿冒俄罗斯快递物流服务 CDEK 的恶意构件） · 原文未披露具体受害设备数与涉案金额
* **涉事软件与样本**：
  * **恶意家族**：`FireScam`
  * **仿冒平台与钓鱼域名**：高仿 `RuStore` 商店网页 `rustore-apk.github[.]io`（托管于 GitHub Pages）
  * **一阶段释放器**：`GetAppsRu.apk`（使用 `DexGuard` 加密混淆）
  * **二阶段主载荷与关联诱饵**：`Telegram Premium.apk`（伪装 Telegram 高级版）、同域名关联样本 `CDEK`（Cyfirma 分析时暂未获取到该构件）
  * **C2 与数据外泄基础设施**：`Firebase Realtime Database`（实时数据库外泄与过滤转存）、`Firebase Cloud Messaging (FCM)`（隐蔽远控指令下发）、`Firebase C2`（WebSocket 双向通信连接）
  * **关键高危权限与系统机制**：外部存储写入权限、Android 8 及以上任意应用安装/更新/删除权限、`ENFORCE_UPDATE_OWNERSHIP`（强制更新所有权）、`NotificationListenerService`（通知监听）、通讯录、通话记录、短信读取、剪贴板与应用使用/屏幕状态监控

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：GitHub Pages 部署高仿 RuStore 商店引流下载释放器

* **行为序列与强迫交互**：
  1. 攻击者在 GitHub Pages 搭建域名为 `rustore-apk.github[.]io` 的钓鱼页面，界面像素级仿冒俄罗斯官方替代应用市场 RuStore（该钓鱼域同时还关联托管了另一款名为 `CDEK` 的恶意构件）。
  2. 当用户访问该高仿应用市场试图获取免费或高级版应用时，网页诱导用户点击下载一阶段安装器文件 `GetAppsRu.apk`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 高仿 RuStore 钓鱼页面以俄罗斯主流替代应用商店界面为伪装，引导访问者下载名为 `GetAppsRu.apk` 的商店安装包，进而获取伪装成「Telegram Premium」的应用程序。

#### 阶段 2：释放器诱导赋权并声明更新所有权锁定二阶段载荷

* **行为序列与强迫交互**：
  1. 受害者手动安装并启动 `GetAppsRu.apk` 后，该释放器向用户请求设备信息与已安装应用列表访问权、外部存储写入权限，以及在 Android 8 及以上设备上安装、更新或删除任意应用的权限。
  2. 获取安装能力后，释放器在端侧投递并安装二阶段主载荷 `Telegram Premium.apk`。
  3. 在安装过程中，释放器利用 `ENFORCE_UPDATE_OWNERSHIP` 权限将自身声明为目标应用的唯一“更新所有者（update owner）”，使得后续其他应用商店或正常来源尝试更新该应用时均需用户额外批准或被阻断，从而稳固恶意应用在设备上的持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：假 Telegram WebView 登录窃密与通讯录/短信/通知权限收割

* **行为序列与强迫交互**：
  1. 二阶段载荷 `Telegram Premium.apk` 启动后，主动向用户弹窗申请访问设备通讯录（contact lists）、通话记录（call logs）、短信（SMS messages）、通知监听及剪贴板等高危权限。
  2. 随后，应用通过内嵌 `WebView` 弹出高度仿真的正版 Telegram 官网登录页面，诱骗用户输入手机号、密码或验证码等登录凭据。
  3. 无论受害者最终是否在该假登录页完成登录操作，恶意软件的后台数据收集与窃密流程均已同步启动。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意应用内嵌 WebView 呈现高仿正版 Telegram 官网的登录界面，诱导用户输入账号凭据以完成「Telegram Premium」登录使用。

#### 阶段 4：全天候行为监听与 Firebase / WebSocket 双向远控窃密

* **行为序列与强迫交互**：
  1. 取得后台运行与监听能力后，FireScam 持续追踪入站系统通知、屏幕亮灭状态变化、应用使用情况、电商在线交易活动、剪贴板内容以及密码管理器输入数据，并具备从指定 URL 下载及处理图像数据的能力。
  2. 窃取到的通知、消息、凭据与其他应用数据首先被外泄至 `Firebase Realtime Database` 节点，经筛选过滤后再转存至其他后端端点。
  3. 与此同时，木马注册 `Firebase Cloud Messaging (FCM)` 服务以隐蔽接收远程指令，并与 `Firebase C2` 建立实时 WebSocket 双向连接，用于持续数据外泄及动态下载、执行新代码等后续攻击活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **两阶段加壳与反分析对抗**：一阶段释放器 `GetAppsRu.apk` 采用商业加固工具 `DexGuard` 进行加密与代码混淆，二阶段主载荷综合运用多层混淆与反分析技术规避静态特征检测。
* **滥用 `ENFORCE_UPDATE_OWNERSHIP` 持久化机制**：
  * 初始安装器 `GetAppsRu.apk` 借助 Android 的 `ENFORCE_UPDATE_OWNERSHIP` 权限将自身绑定为 `Telegram Premium.apk` 的合法更新所有者（update owner）。
  * 任何非指定更新所有者发起的覆盖升级均会触发额外用户确认拦截，从而防止正版应用市场或合法更新渠道替换掉设备上的恶意假包。
* **无登录依赖的数据窃取与多通道 C2**：
  * 恶意 WebView 仅作为账密凭据钓鱼入口，即使受害者放弃登录，后台的通讯录、通话记录、短信、剪贴板、电商交易与通知监听采集线程仍照常执行。
  * 外泄与远控架构结合了 Firebase 基础设施的三大组件：通过 `Firebase Realtime Database` 充当中转数据池、借助 `FCM` 实现静默唤醒与指令推送、利用长连接 `WebSocket` 执行实时命令并拉取追加载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FireScam Android Malware Poses as Telegram Premium via Fake RuStore to Steal Notifications & Data - The Hacker News](https://thehackernews.com/2025/01/firescam-android-malware-poses-as.html)
  * [Advisory: FireScam Malware Masquerades as RuStore & Telegram Premium App - ThaiCERT](https://www.thaicert.or.th/en/2025/01/06/firescam-malware-on-android-masquerades-as-telegram-premium-app-to-steal-user-data)
