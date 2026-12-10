# [sample] Ermac 银行木马伪造 isAccessibilityTool 与 accessibilityDataSensitive 抹除受限警告样本（com.nisarexubunajo.xaroca / 692e7b0f）

* **攻击类型**：高危权限诱导 · Android 银行木马借远程 WebView 遮罩、2s/3s 拒权死循环重拉与双重声明属性伪造诱开无障碍权限
* **活跃时间与地区**：2024 年捕获（MalwareBazaar 2022–2026 样本池）· 具体涉案地区、感染量与损失金额原文未披露
* **涉事软件与样本**：恶意家族 `Ermac`；Android 包名 `com.nisarexubunajo.xaroca`、桌面默认显示名 `HookAPP`、系统无障碍服务名 `HookAPPService`；宣称伪装品牌 `Chrome Update Service`，内置 `12` 个 `activity-alias` 备用伪装身份（含 Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram、TikTok、Telegram 等）；高危权限与组件包括 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS` 等共 35 项权限；SHA-256 `692e7b0f657ac34635e0dcd633f9c73b37d0258457d161ec6dbee26820cb72dd`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_692e7b0f657ac346.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多品牌图标伪装与冷启动远程 WebView 悬浮遮罩

* **行为序列与强迫交互**：
  1. 样本安装后默认名为 `HookAPP`（包内另配置 12 个主流社交与系统应用 `activity-alias` 备用伪装身份），并通过常驻通知栏横幅持续提示用户启用 `Chrome Update Service`。
  2. 冷启动阶段通过 `WindowManager` 拉起全屏或底部悬浮 WebView，将远端下发的 HTML 页面渲染为伪造的「Chrome Update Service」启用引导界面。
* **真实诱骗原话 / 界面文案**：

> **【常驻通知栏伪装身份与引导文案】**
> * `"HookAPP"` / `"Enable Chrome Update Service"`（HookAPP / 启用 Chrome 更新服务）

![阶段 1 实景（本机真机实拍）：系统无障碍列表顶部持续悬挂「HookAPP / Enable Chrome Update Service」通知横幅，列表内暴露 HookAPPService 条目](../../../../assets/samples/android/692e7b0f657a_raw_frame.png)

#### 阶段 2：跳转系统无障碍设置并借 2s/3s PendingIntent 形成拒权循环

* **行为序列与强迫交互**：
  1. 样本直接拉起系统无障碍设置页面，并在「已下载的应用（DOWNLOADED APPS）」中暴露 `HookAPPService` 条目，与通知及引导页宣称的 `Chrome Update Service` 明显错配。
  2. 在 `HookAPPService` 服务详情页，描述栏不说明任何真实权限用途，而是诱导用户关闭再开启权限。
  3. 当用户未授权或试图退出时，样本依托 `2s`/`3s` 定时器与 `PendingIntent` 自拉起机制反复将用户重拉回设置界面，叠加遮罩阻断跳过。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页误导性描述原文】**
> * `"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已经开启，请先关闭然后再打开。）

![阶段 2 实景（本机真机实拍 UTG 全流转图）：记录系统无障碍列表、HookAPPService 详情页描述文案以及返回桌面后常驻「Enable Chrome Update Service」通知的状态](../../../../assets/samples/android/692e7b0f657a_utg_storyboard.png)

#### 阶段 3：协议级双属性伪造抹除 Android 13–14 受限警告

* **行为序列与强迫交互**：
  1. 样本在无障碍配置文件中同时伪造 `android:isAccessibilityTool="true"` 与 `accessibilityDataSensitive="no"`，试图在 Android 13–14+ 系统层面抹除「可查看屏幕内容/敏感数据」风险提示并绕过受限设置拦截。
  2. 结合权限清单中声明的 `BIND_DEVICE_ADMIN` 设备管理器权限，为获权后的防卸载与持久化驻留提供支撑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外文字话术。

#### 阶段 4：跨应用覆盖、屏幕捕获与敏感信息窃取

* **行为序列与强迫交互**：
  1. 获权后样本可结合 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`（屏幕捕获）、`PACKAGE_USAGE_STATS`（前台应用感知）、`QUERY_ALL_PACKAGES` 及 `READ_CONTACTS` 等 35 项权限，对目标银行与金融应用实施窗口识别、界面覆盖钓鱼及敏感数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳标准 DEX 结构**：本地 APK（`1,501,631` 字节）仅含 1 个未加壳 `classes.dex`（`1,997,300` 字节），无商用加壳特征，AndroidManifest 声明 `35` 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 与 `MediaProjection`。
* **无障碍协议属性双重伪造**：声明 `android:isAccessibilityTool="true"` 与 `accessibilityDataSensitive="no"`，对抗 Android 13–14+ 的无障碍敏感数据警示与受限设置拦截机制。
* **动态远端引导与身份错配**：利用 `WindowManager` 叠加远端 HTML WebView 引导层规避静态资源文本检测；应用名（`HookAPP`）、服务名（`HookAPPService`）、宣称品牌（`Chrome Update Service`）及 `12` 个 `activity-alias` 图标身份相互割裂。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部网页链接（本档案基于本地静态逆向与真机 UTG 实测取证生成）
* **真实下载样本**：
  * SHA-256：`692e7b0f657ac34635e0dcd633f9c73b37d0258457d161ec6dbee26820cb72dd`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_692e7b0f657ac346.apk`
