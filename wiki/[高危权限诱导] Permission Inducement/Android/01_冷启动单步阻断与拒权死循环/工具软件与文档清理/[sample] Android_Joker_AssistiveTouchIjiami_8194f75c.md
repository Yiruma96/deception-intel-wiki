# [sample] Android Joker 爱加密壳仿冒 iOS 辅助触控诱导开启无障碍实样（2021 · 8194f75c）

* **攻击类型**：高危权限诱导 · 仿冒 iOS 辅助触控悬浮球功能门槛诱导、隐私免收集承诺与爱加密商业壳无障碍木马（Joker 家族）
* **活跃时间与地区**：2021 年在野捕获（来源：`MalRadar_2014_2021`，关联华为官方应用市场发现 Joker 恶意软件报道）；内置英语、越南语（`values-vi-rVN`）及印尼语（`values-in`）本地化诱导文案，面向东南亚等多语种移动用户
* **涉事软件与样本**：桌面伪装应用名 `Assistive Touch Control Centre`（宣称 iOS 风格辅助触控球/控制中心）；包名 `com.kong.toouch.ass.iphoea`（`targetSdk=29`，声明 `30` 项权限）；恶意家族 `Joker`；无障碍服务类 `com.kong.toouch.ass.iphoea.activity.AccessibilityServiceDungnv`（运行进程 `:QuickTouchService`）；配套悬浮球与窃密组件 `HomeServiceDungnv`、`NotifyServiceDungnv`、`com.das.nosd.AppService`、`MyDeviceAdminReceiverDungnv`；签名证书 `META-INF/SMIL.RSA`（原档案记录主题占位字段 `CN=2, OU=3, O=4, L=5, ST=6, C=3`）；高危权限与敏感接口含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA`、`RECORD_AUDIO`、`READ_PHONE_STATE`、`KILL_BACKGROUND_PROCESSES` 及 `MediaProjection`（`createVirtualDisplay`）；SHA-256 `8194f75cb34b742837b35c5693f5f2b95f518e34b2e0bd95c63075dd3cc8f0fb`（体积 `6,522,147` 字节）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_8194f75cb34b7428.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动桌面伪装与半透明引导入口

* **行为序列与强迫交互**：
  1. 用户点击桌面图标 `Assistive Touch Control Centre` 启动入口组件 `com.das.nosd.SplashActivity`（除声明 `MAIN/LAUNCHER` 外，还额外挂载 `category.HOME` 桌面属性）。
  2. 启动闪屏后随即拉起 `com.das.nosd.WelcomeGuildActivity`（`NoTitleTranslucentTheme` 半透明引导页），切入辅助触控功能的权限授权诱导流程。
* **真实诱骗原话 / 界面文案**：冷启动半透明引导页的具体动态文案封存于爱加密壳载荷内；包内资源层关联的悬浮提示文案为 `"Assistive Touch in here"`。

> **【悬浮球/通知栏位置提示文案（`res/values/strings.xml#notifi_touch_dot_is_here_title`）】**
> * `"Assistive Touch in here"`（Assistive Touch 在这里）

#### 阶段 2：功能门槛阻断弹窗与重试诱导

* **行为序列与强迫交互**：
  1. 在 `HelpActivity`（`DialogStyle`，空标签 `android:label=""`）、`DialogHelpPerDungnv`、`DialogPerDungnv` 与 `CheckPerDungnv` 等对话框页面中，应用以“必须启用 Assistive Touch 才能使用该功能”设置功能门槛，资源层未提供“跳过”或“稍后再说”出口。
  2. 当授权未成功激活时，弹出 `perm_title` 激活失败重试框，指令用户前往 `Settings > Permissions` 允许权限后重试；同时对相机、麦克风、存储等伴随权限采用“仅用于手电筒/录屏录音/保存媒体”等弱化敏感情节的表述。
* **真实诱骗原话 / 界面文案**：

> **【功能门槛阻断弹窗文案（`res/values/strings.xml#str_active_per`）】**
> * 英文原版：`"Find and activate \"<b>Assistive Touch</b>\" to use this feature"`（请找到并激活“Assistive Touch”以使用此功能）
> * 越南语本地化（`res/values-vi-rVN/strings.xml`）：`"Tìm và kích hoạt \"<b>Assistive Touch</b>\" để sử dụng tính năng này"`（请找到并激活“Assistive Touch”以使用此功能）
> * 印尼语本地化（`res/values-in/strings.xml`）：`"Temukan dan aktifkan <b> AssistiveTouch </b> untuk menggunakan fitur ini"`（请找到并激活“AssistiveTouch”以使用此功能）
>
> **【授权失败重试提示文案（`res/values/strings.xml#perm_title`）】**
> * `"Activation failed. Go to Settings > Permissions, then allow the following right and try again:"`（激活失败。请前往 设置 > 权限，允许以下权限后重试：）
>
> **【伴随敏感权限弱化说明文案（`perm_camera_content` / `perm_micro_content` / `perm_storage_content`）】**
> * `"- Only open the flashlight"`（仅用于打开手电筒）
> * `"- Use the microphone only to record sound when recording the screen"`（麦克风仅用于录屏录音）
> * `"- Only save videos and images to memory"`（仅将视频与图片保存到存储）

![阶段 2 实景（同序列机制参照）：9 步真机 UTG 展示实用工具功能强绑无障碍引导流转——弹出 Attention 门槛提示框、跳转 Accessibility 列表定位目标服务、系统完全控制授权框及拒绝返回后重弹阻断](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 3：跳转系统无障碍设置与隐私免收集承诺

* **行为序列与强迫交互**：
  1. 应用通过运行期解密的加密载荷拉起系统无障碍设置页（`android.settings.ACCESSIBILITY_SETTINGS`），并具备结合 `HomeServiceDungnv` 前台服务与 `SYSTEM_ALERT_WINDOW` 权限在设置页上方叠加悬浮指引提示的技术条件。
  2. 系统无障碍服务列表中，`AccessibilityServiceDungnv` 未设专属 `android:label`，由系统显示应用名 `Assistive Touch Control Centre`，其 `android:description` / `android:summary` 宣称服务仅用于执行全局返回、电源菜单等操作，并作出“绝不收集任何个人信息”的隐私担保。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明文案（`res/values/strings.xml#per_accessibility`）】**
> * `"Enable Accessibility Service to perform a global action. For example Going Back, Opening Power popup, Opening Notification Center, Opening Recent, etc.\nPlease be assured that Assistive Touch will not collect any personal information."`（启用无障碍服务以执行全局操作，例如返回、打开电源菜单、打开通知中心、打开最近任务等。请放心，Assistive Touch 不会收集任何个人信息。）

#### 阶段 4：拒权反馈与多维高危组件接管

* **行为序列与强迫交互**：
  1. 若用户未授权并返回应用，加密载荷中的设置页监听逻辑配合 `perm_title` 激活失败叙事引导用户再次前往设置页授权。
  2. 一旦无障碍开关开启，加密载荷接管 `AccessibilityServiceDungnv`，并与通知监听服务（`NotifyServiceDungnv`、`com.das.nosd.AppService`）、设备管理器（`MyDeviceAdminReceiverDungnv`）及 `MediaProjection` 录屏接口协同运作，构成与“辅助触控悬浮球”完全背离的高危后台权限面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **爱加密商业壳剥离真实逻辑**：`AndroidManifest.xml` 指定 `android:name="s.h.e.l.l.S"`、`android:appComponentFactory="s.h.e.l.l.A"`，包内携带 `assets/ijiami.ajm`（`292KB`，`indl01` 魔数头）及 `assets/ijm_lib/{arm64-v8a,armeabi,x86,x86_64}/libexec.so` 与 `libnativelib.so`；单 `classes.dex` 结构中应用自身类方法体（如 `CheckPerDungnv.onCreate`、`AccessibilityServiceDungnv.onServiceConnected` / `onAccessibilityEvent` / `onInterrupt`）均为空壳，明文搜索 `ACCESSIBILITY_SETTINGS`、`str_active_per` 均无代码调用命中，真实跳转、遮罩叠层与拒权重试逻辑均于运行期解密执行。
* **空标签隐藏组件与竞品定向配置残留**：`HelpActivity`、`DialogRateActivity`、`TransparentActivity` 均设置 `android:label=""`；`SplashActivity` 额外挂载 `category.HOME`；资源目录另存有两份未被 Manifest 引用的 `res/xml/accessibility_service.xml` 与 `accessibility_service_dungnv.xml`，其中 `android:packageNames` 硬编码指向另一款辅助触控包名 `easytouch.easytouch.assistivetouch.assistivetouch.service`。
* **Manifest 与壳资源高危能力组合**：实测命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`MediaProjection`、`createVirtualDisplay`、`WRITE_SETTINGS`、`KILL_BACKGROUND_PROCESSES` 及 `READ_PHONE_STATE`；`res/xml/accessibilityservice.xml` 配置 `accessibilityFeedbackType="feedbackAllMask"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android malware found on Huawei's official app store（MalRadar 原始来源报道）](https://therecord.media/android-malware-found-on-huaweis-official-app-store/)
* **真实下载样本**：
  * `Joker` 实样（SHA-256：`8194f75cb34b742837b35c5693f5f2b95f518e34b2e0bd95c63075dd3cc8f0fb`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_8194f75cb34b7428.apk`（另存及静态审计目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Joker__8194f75cb3/静态审计报告.md`）
