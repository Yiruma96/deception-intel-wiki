# [sample] MonitorMinor 伪装 Google Service 红绿九权限清单与隐蔽入口样本（com.udxlbuno.plwnnhop / 57881f38）

* **攻击类型**：高危权限诱导 · 商业跟踪软件（Stalkerware）伪系统服务红绿权限清单强迫授权与无障碍服务诱导
* **活跃时间与地区**：2020 年首次捕获 · 面向移动端用户的商业监控软件（Stalkerware）样本，原档案未披露具体受害地域与感染规模
* **涉事软件与样本**：
  * **伪装应用与品牌**：桌面显示名 `Google Service`（应用内界面同时呈现 `SpyKontrol`、`Settings`、`Permission Request` 等名称）
  * **包名与组件入口**：`com.udxlbuno.plwnnhop`；主入口 `xAnOvZoepF`、协议页 `cECkPSKOZf`、授权引导页 `AllowPermissionActivity`、`wcBSKjPZDV`；隐蔽启动别名 `activity-alias` `"WiFi"`（`targetActivity` 为 `com.udxlbuno.plwnnhop.QaOUNIFQMU`，采用 `Theme.Transparent` 透明主题），另有多个显示名为 `"Log i..."` 的别名入口
  * **恶意家族**：MonitorMinor（软件界面自称 `SpyKontrol` 家长监控与数字监控应用）
  * **关联域名/URL**：`http://spykontrol.com`、`https://pc.spykontrol.com/mul15/legal-info.jsp`（实采页面显示 `https://pc.spykontrol.com/mul15/legal-info.jsp?imei=null`）
  * **高危权限与特权服务**：Manifest 声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`（系统无障碍列表服务名为 `Google Service`，`android:description` 仅为空洞的 `"Receiver"`）、`BIND_DEVICE_ADMIN`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`MediaProjection`、悬浮窗（Draw over other app）、相机、位置、麦克风、电话与日历等
  * **样本哈希与本地总库**：SHA-256 `57881f388f12f7f07e2f42dec5d1c965a83045b16d2ea418a6316ee30888ec19`（APK 大小 `1,448,219` 字节，本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MonitorMinor_57881f388f12f7f0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 Google Service 启动与「SpyKontrol」免费试用/协议弹窗拦截

* **行为序列与强迫交互**：
  1. 应用安装后以 `Google Service` 名称出现在桌面，启动进入入口页面 `xAnOvZoepF`（标题栏仍显示 `Google Service`），实采画面显示其以绿色/蓝色盾形与手机图标展示 `SpyKontrol` 家长监控功能介绍与 1 天免费试用说明，底部仅设 `Continue` 按钮。
  2. 点击 `Continue` 后跳转至 `cECkPSKOZf`（背景设有 `I'm already registered user` 与 `I'm new user` 选项），并立即弹出模态 `License Agreement` 协议对话框，仅提供 `Don't Accept` 与 `Accept` 两个按钮（离线测试环境下其内置 WebView 尝试加载 `https://pc.spykontrol.com/mul15/legal-info.jsp?imei=null`）。
* **真实诱骗原话 / 界面文案**（直接提取自本样本 `57881f388f12` 真机实采运行截图）：

> **【应用冷启动介绍页（顶部标题显示 `Google Service`）】**
> * `"SpyKontrol is a Parental Monitoring and control (digital surveillance) software application. using which you can access current phone's text message, call history, call recording, location , audio recording, camera and more from any web browser. After you register you will be able to do it using Dashboard, accessible at http://spykontrol.com"`（“SpyKontrol 是一款家长监控与控制（数字监控）软件应用。使用它，您可以从任意网页浏览器访问当前手机的短信、通话记录、通话录音、位置、音频录制、相机等更多内容。注册后，您即可通过 http://spykontrol.com 上的控制面板使用该功能。”）
> * `"SpyKontrol provide full access to it's functionality for free during 1 day."`（“SpyKontrol 在 1 天内免费提供全部功能的完整访问权限。”）
> * `"Before using service read Term & Condition \"https://pc.spykontrol.com/mul15/legal-info.jsp\""`（“使用服务前请阅读条款与条件 "https://pc.spykontrol.com/mul15/legal-info.jsp"。”）
> * 按钮文案：`"Continue"`（“继续”）
>
> **【协议拦截弹窗】**
> * 弹窗标题与选项：`"License Agreement"`（“许可协议”），按钮：`"Don't Accept"`（“不接受”） / `"Accept"`（“接受”）
> * 底层登录选项：`"I'm already registered user"`（“我已是注册用户”） / `"I'm new user"`（“我是新用户”）

#### 阶段 2：红绿九权限清单强索悬浮窗与多项运行时高敏权限

* **行为序列与强迫交互**：
  1. 同意协议后进入 `Permission Request` 红绿清单界面（逐项以红色叉号列出 `Draw over other app`、`Phone`、`Microphone`、`Calendar` 等共 9 项高危权限与悬浮窗状态，未全部勾选时无法顺畅推进），页面底部提示确保开启所有功能后点击 `OK`。
  2. 随后应用连续调用系统运行时权限弹窗，所有系统对话框均显示伪装应用名 `Google Service`：依次索取相机拍照录像（`While using the app` / `Only this time` / `Deny`）、设备定位（弹窗提示应用可能始终访问位置）、麦克风录音以及读取通讯录联系人权限（联系人弹窗在真机实测中被连续重复弹出并跳转应用内 `AllowPermissionActivity`）。
* **真实诱骗原话 / 界面文案**（直接提取自本样本 `57881f388f12` 真机实采运行截图）：

> **【红绿权限清单页文案】**
> * `"Permission Request"`（“权限请求”）
> * `"Please provide permission for the app to best use of this application."`（“请授予应用权限以最佳方式使用本应用程序。”）
> * 清单条目：`Draw over other app`、`Phone`、`Microphone`、`Calendar` 等
> * 底部提示与按钮：`"Make sure you choose all the features enabled."`（“请确保您选择启用所有功能。”）、`"OK"`
>
> **【系统运行时授权框（应用名伪装为 `Google Service`）】**
> * `"Allow Google Service to take pictures and record video?"`（“允许 Google Service 拍摄照片和录制视频吗？”）
> * `"Allow Google Service to access this device's location?"` / `"This app may want to access location all the time, even when you're not using the app. Allow in settings."`（“允许 Google Service 访问此设备的位置信息吗？此应用可能希望始终访问位置信息，即使您未使用该应用。”）
> * `"Allow Google Service to record audio?"`（“允许 Google Service 录制音频吗？”）
> * `"Allow Google Service to access your contacts?"`（“允许 Google Service 访问您的通讯录吗？”）

![阶段 2 实景（本机实拍）：MonitorMinor 样本 57881f388f12 动态运行 8 帧实采 UTG 画面，展示伪装 Google Service 的 SpyKontrol 启动说明页、License Agreement 协议框、Permission Request 红绿权限清单以及连续弹出的相机、定位、麦克风与联系人系统授权弹窗](../../../../assets/samples/android/57881f388f12_utg_storyboard.png)

#### 阶段 3：伪造 Settings 页诱导开启无障碍服务与拒权拉回死循环

* **行为序列与强迫交互**：
  1. 在完成基础运行时权限索取后，应用在伪装为 `Settings` 的偏好设置页中以勾选项形式诱导用户点击跳转至 Android 系统「无障碍」设置页面。
  2. 引导用户在系统无障碍列表中找到并开启名为 `Google Service` 的无障碍服务；该服务在 `AndroidManifest.xml` 中故意将 `android:description` 设为单调空洞的 `"Receiver"` 一词，以掩盖真实跨应用监听能力。
  3. 若用户拒绝授权或从系统设置页面返回而未开启服务，应用后台线程会反复将用户强行拉回诱导/设置界面，形成不可跳过、不授权即循环阻断的拒权死循环。
* **真实诱骗原话 / 界面文案**：

> **【伪系统设置与无障碍服务元数据】**
> * 伪装页面名称与清单服务名：`"Settings"` / `"Google Service"`
> * 系统无障碍列表描述字段：`android:description="Receiver"`

#### 阶段 4：隐藏 `WiFi` 别名隐身、设备管理器防卸载与全量数据窃密

* **行为序列与强迫交互**：
  1. 应用内置伪装为 `"WiFi"` 的透明主题 `activity-alias`（指向 `com.udxlbuno.plwnnhop.QaOUNIFQMU`）及多个 `"Log i..."` 别名入口，用于隐藏桌面图标并掩护真实监控主体。
  2. 结合清单与 DEX 中的 `BIND_DEVICE_ADMIN` 权限防止被普通用户直接卸载，并借助已获批的 `AccessibilityNodeInfo` / `AccessibilityService`、`MediaProjection` 录屏、`PACKAGE_USAGE_STATS`、`READ_SMS`、`READ_CONTACTS` 与通话/录音/定位能力，将设备数据持续同步至 `spykontrol.com` Web 控制面板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 静态取证特征**：
  * 本地落盘 APK 大小 `1,448,219` 字节，未加壳（`packer_hits` 为空），内含 1 个明文可读 DEX（`2,328,868` 字节）。
  * `AndroidManifest.xml` 共声明 `35` 项权限，明文命中：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`，DEX 层面明文命中 `AccessibilityNodeInfo`、`AccessibilityService` 与 `MediaProjection`。
* **多别名与身份混淆配置**：
  * **无障碍服务欺骗性描述**：无障碍服务 `label` 冒用系统常见服务名 `Google Service`，而 `android:description` 仅配置为单个无意义单词 `"Receiver"`，规避人工审查无障碍详情页时的警觉。
  * **多 `activity-alias` 伪装**：声明名为 `"WiFi"` 的 `activity-alias`（目标组件 `com.udxlbuno.plwnnhop.QaOUNIFQMU`，配置 `Theme.Transparent` 透明主题），并包含多个以 `"Log i..."` 命名的别名入口，实现桌面伪装与无感拉起。
* **实采动态入口与回调链路**：
  * 真机实测（`Pool02` 未在沙箱点穿无障碍分支）捕获到完整 UI 活动流转：`xAnOvZoepF`（启动介绍）→ `cECkPSKOZf`（协议框）→ `GrantPermissionsActivity`（红绿清单与系统权限弹窗）→ `AllowPermissionActivity` → `wcBSKjPZDV.onActivityResult` 回调并回跳入口页。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案未附带独立外部抓取网页链接，分析依据本地落盘 APK（MonitorMinor / `SpyKontrol`）静态字节取证与真机 UTG 实测运行界面整理（样本内嵌条款链接：`http://spykontrol.com`、`https://pc.spykontrol.com/mul15/legal-info.jsp`）。
* **真实下载样本**：
  * SHA-256：`57881f388f12f7f07e2f42dec5d1c965a83045b16d2ea418a6316ee30888ec19`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MonitorMinor_57881f388f12f7f0.apk`
