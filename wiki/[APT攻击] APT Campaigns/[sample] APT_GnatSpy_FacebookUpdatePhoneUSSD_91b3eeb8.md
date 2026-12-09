# [sample] APT_GnatSpy_FacebookUpdatePhoneUSSD_91b3eeb8（Arid Viper GnatSpy：假 Facebook Update 不可取消 Snackbar 索权与监听 USSD 窃号实样）

* **攻击类型**：APT 移动间谍软件与无障碍权限诱导（品牌仿冒更新器 + 不可取消弹窗逼权 + USSD 窃取本机号码）
* **活跃时间与地区**：2017 年首次发现 · 中东定向行动（Arid Viper / APT-C-23） · 本地单包实测 APK 1 枚（2,894,394 字节）
* **涉事软件与样本**：恶意家族 `GnatSpy`（Arid Viper / APT-C-23）；伪装应用桌面名 `Facebook Update`，包名 `com.facebookupdate`；仿冒品牌 `Facebook Inc.`（伪造 `© 2017–2018 Facebook Inc.` 版权及 Messenger / Instagram / WhatsApp / GooglePlay 假更新弹窗）；关联高危权限/组件 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；关联母事件档案 `[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号`；本地实样 SHA-256 `91b3eeb8ba6853cab5f2669267cf9bccdba389149cc8b2c32656af62bd016b04`（样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GnatSpy_91b3eeb8ba6853ca.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：品牌伪装安装与冷启动强制索权

* **行为序列与强迫交互**：
  1. 恶意应用包名设为 `com.facebookupdate`，桌面显示名为 `Facebook Update`，并伪造 `© 2017–2018 Facebook Inc.` 版权标识，与 Facebook 官方无任何签名或域名关联。
  2. 应用在内部未设置常规无障碍引导页或分步教学页面，冷启动后直接弹出权限请求并伴随 Messenger、Instagram、WhatsApp 或 GooglePlay 等仿冒更新弹窗向用户施压。
* **真实诱骗原话 / 界面文案**：

> **【仿冒品牌版权与更新弹窗原文转述】**
> * 界面内嵌入伪造的版权声明 `© 2017–2018 Facebook Inc.`，并以 Messenger、Instagram、WhatsApp 及 GooglePlay 假更新弹窗诱导用户配合授权。

#### 阶段 2：拒权后不可取消 Snackbar 持续逼权

* **行为序列与强迫交互**：
  1. 当用户拒绝授予应用申请的高危权限时，应用立即触发不可取消（non-cancelable）的 Snackbar 提示条反复拦截交互。
  2. 若用户未完成授权或退回，界面继续通过反复拉起提示形成拒绝回环，迫使用户前往设置开启权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统无障碍设置列表内嵌免费使用诱饵

* **行为序列与强迫交互**：
  1. 应用的 `AccessibilityService` 未声明独立的 `android:label`，在系统无障碍服务列表中直接回退显示为应用名 `Facebook Update`，利用品牌信任降低戒备。
  2. 攻击者将核心诱导语直接写入系统无障碍服务列表的描述字段（`android:description`），宣称开启该服务可“免费使用 Facebook 应用”，从而在系统设置页完成临门诱导。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表说明文案】**
> * `"You should Turn on this service for free using Facebook App."`（您应当开启此服务以免费使用 Facebook 应用。）

#### 阶段 4：定向监听拨号界面与窃取 USSD 号码及通信隐私

* **行为序列与强迫交互**：
  1. 获权后，无障碍服务专门面向 `com.android.phone` 包运行监听逻辑，捕获拨号/USSD 弹窗内容以窃取受害者本机号码。
  2. 同时依托 `AndroidManifest.xml` 声明的 23 项权限（含读取联系人及收发/读取短信权限），收集设备通讯录与短信等敏感信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 与 Manifest 明文取证**：APK 体积 2,894,394 字节，内含 1 个未加壳标准 DEX（4,727,444 字节，无商用加壳特征），`AndroidManifest.xml` 明文声明 23 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。
* **无障碍配置伪造与模板残留**：无障碍服务未配置 `android:label` 以直接借用 `Facebook Update` 桌面名称；其 `config_service.xml` 中的 `settingsActivity` 属性指向不存在的 `com.example.android.accessibility.ServiceSettingsActivity`，既伪造了服务设置入口，又保留了与同期 GnatSpy 变体一致的模板开发残留。
* **无应用内引导页规避策略**：摒弃应用内教学页设计，仅通过冷启动权限强索、不可取消 Snackbar 与系统无障碍列表 `android:description` 完成诱导，避免在自身 Activity 界面暴露大段引导文字。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实测单包 APK 逆向档案，无独立外部网页报告 URL（样本来源池：`local_android_pool`；关联母事件：`wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md`）。
* **真实下载样本**：
  * SHA-256：`91b3eeb8ba6853cab5f2669267cf9bccdba389149cc8b2c32656af62bd016b04`
  * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GnatSpy_91b3eeb8ba6853ca.apk`
  * 本地 APK 与真机 UTG 目录：[GnatSpy__91b3eeb8ba.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GnatSpy__91b3eeb8ba.apk)、[GnatSpy__91b3eeb8ba](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GnatSpy__91b3eeb8ba)
