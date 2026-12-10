# [sample] BTMobRat 冒充系统 Notificações 与零亮度黑屏虚拟屏全栈远控实测逆向（com.infoworks.notificationhub / 2320b50f）

* **攻击类型**：Android 高危权限诱导（无障碍远控木马 RAT、系统通知中心冒名伪装、屏幕亮度归零黑屏隐匿操控、虚拟屏/录屏与 WebView 覆盖层钓鱼）
* **活跃时间与地区**：2025–2026 年捕获于 MalwareBazaar；应用名采用葡萄牙语 `Notificações` 面向葡语地区目标用户；本机静态字节取证与模拟器动态实测于 2026-12-06 至 2026-12-07；原始单包档案未披露具体感染量与涉案金额
* **涉事软件与样本**：
  * 恶意家族：`BTMobRat`
  * 包名与伪装名称：`com.infoworks.notificationhub` / **`Notificações`**（系统设置页面亦显示 `update` / `Notificações`）
  * `minSdk` / `targetSdk`：`minSdk=24 -> targetSdk=34`（适配 Android 14）
  * 签名证书：Android 调试证书签发（`Common Name: Android Debug, Organizational Unit: Android, Organization: US, Locality: US, State/Province: US, Country: US`）
  * 无障碍服务组件：`com.infoworks.notificationhub.xtvrfkprasrpqlibl`（随机字母命名）
  * Manifest 权限（实测声明 35 项，覆盖无障碍与全栈数据访问）：`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS` 等（DEX 同步命中 `MediaProjection`）
  * 内嵌资产：含 HTML/JS 覆盖层资产 1 份
  * SHA-256 哈希：`2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127`
  * 样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMobRat_2320b50f40847173.apk`；原始加密归档 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMobRat_2320b50f4084_2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充系统 `Notificações`（通知中心）与 Debug 证书安装落地

* **行为序列与强迫交互**：
  1. 恶意 APK 使用公开标准 `Android Debug` 调试证书签发并适配 `targetSdk=34`，以葡萄牙语系统组件名 **`Notificações`**（通知中心）伪装外观落地设备。
  2. 安装包在清单中注册随机字符串命名的无障碍服务 `com.infoworks.notificationhub.xtvrfkprasrpqlibl`，并申报多达 35 项系统与敏感数据权限。
* **真实诱骗原话 / 界面文案**：

> **【桌面与系统设置伪装标识】**
> * `"Notificações"`（中文直译：“通知”）
> * `"update"`（系统通知类别界面显示的应用标签，中文直译：“更新”）

#### 阶段 2：诱导放行通知、无障碍服务与屏幕捕获权限

* **行为序列与强迫交互**：
  1. 模拟器动态实测启动样本后，界面直接进入系统「Notification category」通知类别管理页，上方以铃铛图标与 `update / Notificações` 标题伪装系统更新与通知组件，引导用户维持 `Show notifications` 等通知状态。
  2. 在此基础上，样本进一步诱导用户授予无障碍服务权限（`BIND_ACCESSIBILITY_SERVICE`）以及 `MediaProjection` 屏幕录制/捕获权限，为后台实时控屏奠定条件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本借系统通知中心 `Notificações` 与 `update` 标签建立系统组件可信度，引导用户开启通知管理、无障碍服务与屏幕捕获权限；现有静态与模拟器采样未独立提取额外对话弹窗逐字文本。

![阶段 2 实景 1（本机模拟器实拍）：Android 系统设置 Notification category 页，展示铃铛图标、update / Notificações 标题及 Show notifications 与 Pop on screen 开关](../../../../assets/samples/android/2320b50f4084_emu_step1.png)

![阶段 2 实景 2（本机模拟器实拍）：Android 系统设置 Notification category 页切换至 Silent 与 Minimize 选项状态](../../../../assets/samples/android/2320b50f4084_emu_step2.png)

#### 阶段 3：零亮度黑屏遮蔽、虚拟屏远控与 WebView 钓鱼窃密

* **行为序列与强迫交互**：
  1. 获权后，样本即可调用将设备屏幕亮度调零的隐藏控制能力（`screen_brightness_zero`），在物理屏幕上制造黑屏或息屏假象，掩护攻击者在后台持续操作而不被受害者察觉。
  2. 同时联动 `MediaProjection` 实时录屏、`VirtualDisplay` 虚拟显示、`dispatchGesture` 模拟手势点击滑动、`performGlobalAction` 执行全局导航，以及 `AccessibilityNodeInfo` 控件查找（按 ID 与文本）和窗口内容读取，实现全自动后台隐蔽远控。
  3. 攻击者还可在目标金融/钱包应用前利用内嵌 HTML/JS 资产与 `WebView` JS 接口实施覆盖层钓鱼，并检测锁屏状态（`Keyguard`）以伺机窃取账号、密码与资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳多 DEX 结构与权限明细**：静态字节取证确认 APK 含 5 个未加壳 DEX（总计 4,382,864 字节），`packer_hits` 为空；`AndroidManifest` 实测声明 35 项权限，并命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`，同时内置 HTML/JS 资产 1 份。
* **全栈控屏与黑屏远控 10 项 DEX API 命中**：DEX 字节级分析一次性明文检出以下 10 类高危行为能力：
  * 无障碍控制：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`
  * 隐蔽控屏与锁屏感知：`screen_brightness_zero`（屏幕亮度归零）、`mediaprojection_capture`（屏幕录制）、`virtual_display`（虚拟显示）、`keyguard_pin_check`（锁屏状态/PIN 检测）
  * 覆盖层交互：`webview_js_interface`
* **签名与命名对抗**：利用 `CN=Android Debug, O=US` 调试证书签发，桌面采用系统级词汇 `Notificações` 伪装，而无障碍服务类名采用随机字母 `xtvrfkprasrpqlibl` 规避基于固定组件名的特征查杀。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为本地单包样本静态字节取证与模拟器运行实测分析，样本来源于 2025–2026 年 MalwareBazaar 捕获，原始旧档案未附外部网页报告 URL。
* **真实下载样本**：
  * 完整 SHA-256：`2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMobRat_2320b50f40847173.apk` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMobRat_2320b50f4084_2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.zip`
