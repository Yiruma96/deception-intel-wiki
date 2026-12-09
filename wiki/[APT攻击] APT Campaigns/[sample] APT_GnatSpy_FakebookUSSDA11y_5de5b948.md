# [sample] APT_GnatSpy_FakebookUSSDA11y_5de5b948（Arid Viper GnatSpy：包名 com.fakebook 三重身份错配与系统无障碍描述 MeetMe 诱饵窃取 USSD 实样）

* **攻击类型**：APT 移动间谍软件与无障碍权限诱导（多重身份伪装 + 系统描述字段外包诱骗 + USSD 静默窃号）
* **活跃时间与地区**：2017 年首次发现 · 中东定向行动（Arid Viper / APT-C-23） · 本地单包实测 APK 1 枚（4,499,152 字节）
* **涉事软件与样本**：恶意家族 `GnatSpy`（Arid Viper / APT-C-23）；包名 `com.fakebook`；桌面应用名 `App System Installer`；入口 Activity 名称 `Facebook`；无障碍服务类名 `com.fakebook.services.GetNumberUSSDService`；仿冒品牌涵盖 Facebook、MeetMe App、GooglePlay、Messenger、Instagram、WhatsApp；关联高危权限/组件 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；关联母事件档案 `[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号`；本地实样 SHA-256 `5de5b948aeca6e0811f9625dec48601133913c24e419ce99f75596cb04503141`（样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GnatSpy_5de5b948aeca6e08.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多重身份伪装与假更新弹窗诱导

* **行为序列与强迫交互**：
  1. 样本包名直白命名为 `com.fakebook`，但在桌面应用层伪装为系统组件 `App System Installer`，而入口 Activity 却显示为 `Facebook` 并仿冒其登录界面，形成多入口身份割裂。
  2. 应用内置 `Fb_dialog`、`FbM_dialog` 等多个对话弹窗 Activity，分别仿冒 GooglePlay、Messenger、Instagram 与 WhatsApp 的假更新/系统提示，诱使受害者交互。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装与多品牌假更新弹窗原文转述】**
> * 桌面应用名展示为 `App System Installer`，入口页面及弹窗以 `Facebook` 登录界面和 GooglePlay、Messenger、Instagram、WhatsApp 假更新提示实施诱导。

#### 阶段 2：冷启动静默拉活与零应用内引导

* **行为序列与强迫交互**：
  1. 应用冷启动后不展示任何无障碍教学页面或权限引导流程，而是静默调用 `startService` 并注册 240 秒周期闹钟维持后台存活。
  2. 借此规避依赖应用内引导页特征的动态检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统无障碍列表内嵌“免费使用 MeetMe”诱导

* **行为序列与强迫交互**：
  1. 当用户进入系统无障碍设置列表时，该服务（`com.fakebook.services.GetNumberUSSDService`）未单独声明服务标签，在列表中直接呈现服务类名。
  2. 应用将完整诱导话术外包写入系统无障碍服务配置字段 `android:description`，声称“为免费使用 MeetMe 应用”应当开启该服务（与桌面名及入口界面完全错配）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表说明文案】**
> * `"You should Turn on this service for free using MeetMe App."`（您应当开启此服务以免费使用 MeetMe 应用。）

#### 阶段 4：截获 USSD 弹窗窃取本机号码并自动按 BACK 隐藏

* **行为序列与强迫交互**：
  1. 获权后，无障碍服务依托 `AccessibilityNodeInfo` 监听并读取 `com.times.ussd` 相关 USSD 弹窗内容，从中提取受害者本机电话号码。
  2. 读取完成后，无障碍服务自动执行系统返回（BACK）操作关闭 USSD 弹窗以隐藏窃号痕迹，并同时借助清单中声明的短信、通讯录及悬浮窗权限实施进一步窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 与 Manifest 明文取证**：APK 体积 4,499,152 字节，包含 1 个未加壳标准 DEX（1,925,656 字节，无商用加壳特征）；`AndroidManifest.xml` 声明 29 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 与 `SYSTEM_ALERT_WINDOW`。
* **三重身份错配与外包诱导机制**：应用 `label`（`App System Installer`）、入口 Activity `label`（`Facebook`）与无障碍 `android:description`（`MeetMe App`）三者互相矛盾；`config_service.xml` 中 `packageNames` 指向 `com.times.ussd`，并将诱导文案完全置于系统设置渲染的 `android:description` 中，实现应用内零引导页规避。
* **弹窗隐藏与驻留机制**：结合 240 秒闹钟定时唤醒与无障碍自动模拟返回按键关闭 USSD 界面，减少用户察觉风险。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实测单包 APK 逆向档案，无独立外部网页报告 URL（样本来源池：`local_android_pool`；关联母事件：`wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md`）。
* **真实下载样本**：
  * SHA-256：`5de5b948aeca6e0811f9625dec48601133913c24e419ce99f75596cb04503141`
  * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GnatSpy_5de5b948aeca6e08.apk`
  * 本地 APK 与真机 UTG 目录：[GnatSpy__5de5b948ae.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GnatSpy__5de5b948ae.apk)、[GnatSpy__5de5b948ae](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GnatSpy__5de5b948ae)
