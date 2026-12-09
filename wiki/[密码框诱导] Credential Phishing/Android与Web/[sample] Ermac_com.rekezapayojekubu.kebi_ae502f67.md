# [sample] Ermac（`com.rekezapayojekubu.kebi` / `ae502f67`）2024-05 15 项全栈 DEX 劫持 API 与 11 入口 `HookAPP` 变体剖析

* **攻击类型**：密码框诱导（Android 移动网银 WebView 覆盖层窃密 + 15 项全栈设备/通信劫持 API + 伪造 `isAccessibilityTool` 与 11 入口动态伪装矩阵）
* **活跃时间与地区**：2024 年 5 月捕获（MalwareBazaar 在野收录） · 主要面向 CIS（独联体）及多语种 Android 移动银行用户 · 未加壳 APK 体积 `1,500,103` 字节（1 个 DEX，大小 `1,992,332` 字节，Manifest 声明 `35` 项权限）
* **涉事软件与样本**：
  * **恶意家族**：Ermac / Hook（2024-05 演进变体）
  * **应用包名与 SDK**：`com.rekezapayojekubu.kebi`（`minSdk=27`、`targetSdk=29`）
  * **SHA-256**：`ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1`
  * **签名证书**：随机音节混淆自签名证书 `CN=kolifiroyomu, O=kazezovulorace, C=US`
  * **伪装身份与入口**：桌面默认显示 `HookAPP`（Manifest 内置 `11` 个 `launcher_activities` 品牌变形入口）；系统无障碍服务名 `HookAPPService`；设备管理器 `HookAPPAdmin`；通知与全屏引导层宣称 `Chrome Update Service`
  * **高危权限与劫持能力**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`，以及 `call_forwarding_ussd`（USSD 呼叫转移）、`RoleManager` 默认短信接管、`vpn_service_prepare`、`virtual_display` 等共 15 项全栈高危 API

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：11 入口品牌矩阵伪装与随机混淆自签名投递

* **行为序列与强迫交互**：
  1. 样本以随机音节包名 `com.rekezapayojekubu.kebi` 配合同风格自签名证书（`CN=kolifiroyomu, O=kazezovulorace, C=US`）封装投放，桌面默认呈现 `HookAPP`（鱼钩图标）。
  2. 安装包 Manifest 内置 `11` 个 `launcher_activities` 入口，用于在运行期按预设策略切换为不同常用应用图标与名称，混淆受害者对已安装应用的感知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪装“Chrome 更新服务”通知与无障碍合规标志

* **行为序列与强迫交互**：
  1. 样本在前端界面与常驻通知栏中以“Chrome 更新服务”（`Enable Chrome Update Service`）作为诱饵身份，制造浏览器安全或版本升级的紧迫假象。
  2. 同时在无障碍配置中伪造合规标志 `isAccessibilityTool` 以尝试规避系统限制，引导用户跳转至系统无障碍设置页开启名为 `HookAPPService` 的服务（界面宣称与实际服务名之间存在明显三方身份错配）。
* **真实诱骗原话 / 界面文案**：

> **【状态栏常驻通知横幅原文】**
> * `"HookAPP"` / `"Enable Chrome Update Service"`（HookAPP / 启用 Chrome 更新服务）

#### 阶段 3：无障碍详情页诱导开关与真机拒权实测表现

* **行为序列与强迫交互**：
  1. 真机 UTG 实测共采集 `7` 帧画面：进入系统无障碍设置列表后，`DOWNLOADED APPS` 中出现 `HookAPPService (Off)`，屏幕上方持续悬挂 `HookAPP / Enable Chrome Update Service` 通知横幅。
  2. 点击进入 `HookAPPService` 详情页，可见 `Use HookAPPService` 开关及 `HookAPPService shortcut (Hold volume keys)`，底部说明栏仅写入一句引导用户反复开关的提示文案。
  3. 测试人员在系统授权警告环节选择拒绝（Deny）并返回桌面后，应用未强行重弹阻塞页面或崩溃（`GRACEFUL_STAY_OR_DEGRADE`），仅维持顶部通知横幅驻留（`+2.0s` 时通知仍在，`+10.5s` 时停留在桌面）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页说明原文】**
> * `"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已经开启，请先关闭然后再打开。）

![阶段 3 实景（本机实拍）：真机 UTG 7 帧实采过程（无障碍设置页 HookAPPService Off、HookAPP / Enable Chrome Update Service 常驻通知横幅、服务详情页说明及拒权返回桌面状态）](../../assets/samples/android/ae502f67782e_utg_storyboard.png)

![阶段 3 实景（本机实拍）：无障碍设置列表页单帧高清画面（顶部 HookAPP / Enable Chrome Update Service 横幅与 HookAPPService Off 列表项）](../../assets/samples/android/ae502f67782e_raw_frame.png)

#### 阶段 4：全栈 15 项能力协同窃密（WebView 覆盖层 × USSD 呼叫转移 × 后台控屏）

* **行为序列与强迫交互**：
  1. 一旦完整激活权限，样本可借助 DEX 内置的 15 项全栈劫持能力实施多维收割：通过无障碍窗口内容读取与 `webview_js_interface` 监测目标银行/金融应用切前台并瞬时叠加 WebView 登录与银行卡核验覆盖层，窃取账密与卡号/CVV。
  2. 同步调用 `RoleManager` / 默认短信接管拦截 OTP 短信验证码，利用 `call_forwarding_ussd` 通过 USSD 码静默设置呼叫转移以劫持银行外呼核身电话，并结合 `vpn_service_prepare` 代理流量、`virtual_display` 与 `mediaprojection_capture` 实施后台隐蔽控屏及 `device_admin_lock` 远端锁屏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（以下两图为同类 Android WebView 账密及银行卡信息覆盖层行为序列参照）。

![阶段 4 实景（同序列参照实拍）：Android 恶意样本 WebView 登录表单覆盖层行为序列参照（页面显示 Hey, Login Now、输入框、Next 提交按钮及 Forgot password? 链接）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列参照实拍）：二阶段银行卡核验 WebView 覆盖层参照（白底页面显示 Enter card details、American Express/Visa/MasterCard 等卡组织图标、Card number 输入框及蓝色 Continue 按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 静态结构**：
  * 未加壳标准 APK（1 个 DEX，体积 `1,992,332` 字节，无加壳器命中），Manifest 声明 `35` 项权限，包含 `11` 个 `launcher_activities` 入口与 `HookAPPAdmin` 设备管理器；明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`。
* **DEX 实测命中的 15 项高危劫持 API 能力**：
  * 无障碍控制：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`notif_listener_jump`。
  * 通信与金融外呼劫持：`call_forwarding_ussd`、`default_sms_change`、`role_sms_default`、`vpn_service_prepare`。
  * 控屏与反制：`device_admin_lock`、`keyguard_pin_check`、`mediaprojection_capture`、`virtual_display`、`webview_js_interface`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页报告（本档案为本地在野 APK 静态逆向与真机 UTG 实测记录，母事件详见同目录 `[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md`）
* **真实下载样本**：
  * 完整 SHA-256：`ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Ermac_ae502f67782e_ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_ae502f67782e9cc2.apk`
  * 本地解包与 UTG 路径：[ae502f67...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ae502f67782e9cc2/ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.apk) ｜ [Ermac__ae502f6778](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__ae502f6778)
