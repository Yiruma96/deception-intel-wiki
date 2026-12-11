# [sample] Android CraxsRAT（CraxsApp）仿 Google Play 悬浮窗提示、ARSC 伪装「System Keyboard」及 150 字符超长类名挂载无障碍/设备管理/VPN 三组件案

* **攻击类型**：高危权限诱导 · Android 商业远控木马、无障碍服务劫持、设备管理器锁机擦除、VPN 流量劫持与虚拟屏幕录屏窃密
* **活跃时间与地区**：2026 年 11 月 18 日首次捕获（`MalwareBazaar_Live_2026` 样本池；同期 `2026-11-14` 存在同构变体 `blackjack.realm.sony`） · 跨区传播（内含印度银行手机绑定异常类诱饵字符串） · 未加壳标准 APK，体积 `8,903,341` 字节（单一 `classes.dex` 体积 `4,204,228` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 原始交付文件名 / 包名**：外层显示 `CraxsApp`（ARSC 资源 `app_name` 伪装为 `System Keyboard`）/ `ready.apk` / `red.mountains.partner`（`targetSdkVersion=29`）
  * **签名证书**：泄露的 AOSP 测试签名证书（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`）
  * **恶意家族**：`CraxsRAT`
  * **关键高危组件声明**：同时挂载无障碍服务（150 字符超长随机类名）、设备管理器（`BIND_DEVICE_ADMIN`）与 VPN 服务（`VpnService`）三大高危组件
  * **声明高危权限（Manifest 实测 32 项权限，精简核心权限口径 20 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_VPN_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`READ_CONTACTS` 等，以及运行时 `MediaProjection` 录屏授权
  * **样本 SHA-256**：`18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140`（原始 ZIP 归档 SHA-256：`18a7fe38803996c44806036db6b66074c896ffb232618292b5c9472126dde277`；本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CraxsRAT_18f4cc720254371f.apk`；原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/CraxsRAT_18f4cc720254_18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒「System Keyboard」与银行设备绑定异常借口诱导安装

* **行为序列与强迫交互**：
  1. 样本以 `ready.apk` 作为投递文件名（包名 `red.mountains.partner`），采用双面身份伪装策略：外层组件标识显示为 `CraxsApp`，而 `resources.arsc` 资源中的 `app_name` 则伪装为系统组件 `System Keyboard`，以降低受害者在安装及系统权限列表排查时的警惕性。
  2. 应用资源与字符串中同时夹带印度移动银行场景下的设备手机号绑定校验失败提示字段（`device_binding_failure_reason_mobile_number_mismatch`），配合“工具/键盘修复”或“银行账户绑定异常排查”等借口诱骗受害者侧载并启动应用。
* **真实诱骗原话 / 界面文案**：

> **【应用资源伪装显示名称（`AndroidManifest.xml` 与 `resources.arsc`）】**
> * `"CraxsApp"`（外层应用标识）
> * `"System Keyboard"`（`app_name` 资源伪装系统键盘名称）
>
> **【内置银行设备绑定失败诱饵字符串键名（`resources.arsc` / `classes.dex`）】**
> * `"device_binding_failure_reason_mobile_number_mismatch"`（用于模拟手机银行设备绑定手机号不匹配报错场景的提示字段）

#### 阶段 2：冷启动冒充 Google Play 弹窗诱导授予悬浮窗（Draw Over Apps）权限

* **行为序列与强迫交互**：
  1. 受害者启动应用后，在真机/模拟器运行实采中，应用在全黑背景界面（底部标注版权字样 `"© 2023 CraxsApp. All rights reserved."`）中央直接弹出仿冒 `Google Play` 样式的白色权限请求对话框。
  2. 对话框左侧附带蓝底白网格 Android 图标与 `"Google Play"` 标题，正文要求为 `"CraxsApp"` 开启「显示在其他应用上层」（Draw Over Apps / `SYSTEM_ALERT_WINDOW`）权限，并提供 `"Cancel"` 与 `"Enable"` 两个按钮，借 `Google Play` 官方权威背书诱导用户点击 `"Enable"`。
* **真实诱骗原话 / 界面文案**：

> **【冷启动仿 Google Play 悬浮窗授权弹窗（`18f4cc720254` 真机实采画面）】**
> * 标题：`"Google Play"`
> * 正文：`"Enable Draw Over Apps For: CraxsApp"`（“为 CraxsApp 启用在其他应用上层显示：”）
> * 按钮：`"Cancel"` / `"Enable"`（“取消” / “启用”）
> * 页面底部版权落款：`"© 2023 CraxsApp. All rights reserved."`（“© 2023 CraxsApp 保留所有权利。”）

![阶段 2 实景（本机实拍）：CraxsApp 冷启动黑底页面弹出仿冒「Google Play」标题弹窗，诱导点击 Enable 开启 Draw Over Apps 权限](../../../../assets/samples/android/18f4cc720254_emu_step1.png)

#### 阶段 3：跳转系统无障碍服务列表并联动诱导设备管理器与 VPN 授权

* **行为序列与强迫交互**：
  1. 在授予悬浮窗后，样本以冷启动零多余说明文字或直接跳转方式将用户引导至 Android 系统无障碍服务列表（`Accessibility`），诱导用户在已下载服务中找到并开启其无障碍开关，进而弹出系统高危警示框 `"Allow ... to have full control of your device?"`（允许读取屏幕内容并代为执行点击与手势操作）。
  2. 样本在 `AndroidManifest.xml` 中将无障碍服务类名构造为 `150` 个字符的超长随机混淆字符串，以干扰基于固定包名/类名的规则匹配，并同步配合设备管理器（`BIND_DEVICE_ADMIN`）与 `VpnService` 组件完成“无障碍 + 设备管理 + VPN”三件套权限集结。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内自定义弹窗文字。

![阶段 3 实景（同机制系统界面参照）：Android 系统 Accessibility 服务列表、服务详情页及「Allow ... to have full control of your device?」系统终态授权确认框参考流转](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：全套 DEX 远控原语接管设备、隐蔽录屏与远程锁擦

* **行为序列与强迫交互**：
  1. 尽管核心授权清单紧凑，但 `classes.dex` 静态实测一次性集齐 10 项全套 Android 劫持与远控原语：通过无障碍 `findAccessibilityNodeInfosByViewId` / `findAccessibilityNodeInfosByText` 与窗口内容检索读取银行、通讯及短信验证码界面；借助 `dispatchGesture` 与 `performGlobalAction` 自动执行手势点击、确认转账或阻断退栈操作。
  2. 攻击者同时具备通过 `TYPE_ACCESSIBILITY_OVERLAY` 叠加恶意遮罩、`MediaProjection` 与 `VirtualDisplay` 实时共享/录制屏幕、`KeyguardManager` 探测或绕过锁屏 PIN 状态、`VpnService` 拦截网络流量、动态加载 DEX 载荷，以及调用 `DevicePolicyManager` 的 `lockNow` 远程锁机与 `wipeData` 擦除全机数据等毁灭性控制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 三组件并发与超长类名对抗**：
  * **包名与身份背离**：Manifest 包名为 `red.mountains.partner`，应用声明显示名 `'CraxsApp'`，`resources.arsc` 中 `app_name` 伪装为 `System Keyboard`，签名使用泄露的 AOSP 测试证书（`CN=Android, O=Android, Email=android@android.com`）。
  * **150 字符随机无障碍类名**：声明的无障碍服务组件（`BIND_ACCESSIBILITY_SERVICE`）采用 150 字符长度的随机混淆类名，并罕见在同一 APK 中并发声明 `BIND_DEVICE_ADMIN` 与 `BIND_VPN_SERVICE`。
* **DEX 静态命中的全套控制与劫持原语**：
  * **无障碍控制原语**：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`。
  * **录屏与虚拟屏**：`mediaprojection_capture`、`virtual_display`。
  * **设备管理与持久化对抗**：`device_admin_lock`、`device_admin_wipe`、`keyguard_pin_check`、`dynamic_dex_loader`。
  * **敏感数据权限命中**：`READ_CONTACTS`、`READ_SMS`、`REQUEST_INSTALL_PACKAGES`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 在野实样静态逆向与真机实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_Live_2026` 样本池）
  * 样本 SHA-256：`18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CraxsRAT_18f4cc720254371f.apk`
  * 本地原始压缩归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/CraxsRAT_18f4cc720254_18f4cc720254371ff8096ef0d32939a362148359421cd2c1ba8bd0414c532140.zip`
