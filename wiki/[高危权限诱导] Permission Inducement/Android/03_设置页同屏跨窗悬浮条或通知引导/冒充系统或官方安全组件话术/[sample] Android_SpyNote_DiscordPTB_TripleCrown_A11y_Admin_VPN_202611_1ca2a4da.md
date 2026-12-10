# [sample] Android SpyNote（仿 DiscordPTB）伪装 Google Play 弹窗诱导悬浮窗并挂载无障碍/设备管理/VPN 三组件案

* **攻击类型**：高危权限诱导 · Android 远控木马、仿冒社交应用客户端、悬浮窗/无障碍/设备管理/VPN 多高危权限集结与 GPS 快照回传窃密
* **活跃时间与地区**：2026 年 11 月 16 日首次捕获（`live_malwarebazaar` 样本池） · 跨区传播（资源内嵌银行设备绑定失败诱饵字符串） · 未加壳标准单 DEX APK，体积 `14,028,399` 字节（单一 `classes.dex` 体积 `4,199,388` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 原始交付文件名 / 包名**：外层显示 `DiscordPTB`（`resources.arsc` 内部 `app_name` 暗藏为 `System Keyboard`）/ `ready.apk` / `lou.cathedral.faced`
  * **签名证书**：泄露的 AOSP 测试签名证书（`leaked-aosp-testkey`）
  * **恶意家族**：`SpyNote`
  * **外联地图回传接口**：`https://static-maps.yandex.ru/1.x/?ll=%.6f`（原始分析记录脱敏形式 `hxxps://static-maps[.]yandex[.]ru/1[.]x/?ll=%[.]6f`）
  * **高危权限与组件**：同一 APK 内并发挂载 `AccessibilityService`、`DeviceAdminReceiver`（`BIND_DEVICE_ADMIN`）与 `VpnService` 三大高危组件；Manifest 离线字节清单共声明 `32` 项权限（精简核心权限口径 `20` 项），包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`READ_CONTACTS` 及运行时 `MediaProjection` 录屏授权
  * **样本 SHA-256**：`1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_1ca2a4da6bc63a71.apk`；原始压缩归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_1ca2a4da6bc6_1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒「DiscordPTB」侧载交付与「System Keyboard」表里双面伪装

* **行为序列与强迫交互**：
  1. 样本以通用文件名 `ready.apk` 投递（包名 `lou.cathedral.faced`），桌面外层名称仿冒 Discord 公共测试版客户端 `DiscordPTB`，诱导用户侧载安装。
  2. 其 `resources.arsc` 内部将 `app_name` 伪装为系统输入法名称 `System Keyboard`，实现应用图标外观与内部服务标识的双重错位；同时在资源中内嵌手机号码设备绑定失败的社工提示字段 `device_binding_failure_reason_mobile_number_mismatch`，为后续借“账号/设备绑定修复”索取高危权限铺垫。
* **真实诱骗原话 / 界面文案**：

> **【表里双面伪装名称与内置诱饵字段（`AndroidManifest.xml` / `resources.arsc`）】**
> * 外层应用名称：`"DiscordPTB"`
> * 内部 ARSC `app_name` 伪装名：`"System Keyboard"`（“系统键盘”）
> * 内置设备绑定失败提示键名：`"device_binding_failure_reason_mobile_number_mismatch"`（用于引导按步骤解锁权限以修复“设备绑定手机号不匹配”）

#### 阶段 2：冷启动全黑背景弹出仿冒「Google Play」弹窗诱导开启悬浮窗

* **行为序列与强迫交互**：
  1. 受害者启动应用后，真机/模拟器动态实采画面显示应用进入全黑背景界面，底部附带伪造版权声明 `"© 2023 DiscordPTB. All rights reserved."`。
  2. 屏幕中央直接悬浮弹出仿冒 `Google Play` 样式的白色权限请求框（左上角配蓝底白网格 Android 图标及 `"Google Play"` 标题），要求用户为 `"DiscordPTB"` 启用「显示在其他应用上层」（Draw Over Apps / `SYSTEM_ALERT_WINDOW`）权限，并提供 `"Cancel"` 与 `"Enable"` 两个按钮，借平台权威样式诱导点击 `"Enable"`。
* **真实诱骗原话 / 界面文案**：

> **【冷启动仿 Google Play 悬浮窗请求弹窗（`1ca2a4da6bc6` 真机实采画面）】**
> * 标题：`"Google Play"`
> * 正文：`"Enable Draw Over Apps For: DiscordPTB"`（“为 DiscordPTB 启用在其他应用上层显示：”）
> * 按钮：`"Cancel"` / `"Enable"`（“取消” / “启用”）
> * 页面底部版权落款：`"© 2023 DiscordPTB. All rights reserved."`（“© 2023 DiscordPTB 保留所有权利。”）

![阶段 2 实景（本机实拍）：DiscordPTB 冷启动黑底页面弹出仿冒 Google Play 标题对话框，诱导用户点击 Enable 开启悬浮窗权限](../../../../assets/samples/android/1ca2a4da6bc6_emu_step1.png)

#### 阶段 3：连续诱导开启无障碍（System Keyboard）、设备管理器与 VPN 三大高危权限

* **行为序列与强迫交互**：
  1. 完成悬浮窗铺垫后，样本结合“设备绑定手机号不匹配”报错修复等社工借口，将用户引导至系统无障碍服务列表与系统授权流，连续索取无障碍服务（`a11y=1`，底层对应 `System Keyboard` 服务名）、设备管理员（`admin=1`）与 VPN（`vpn=1`）三大最高危权限组件。
  2. 在同序列跨窗催权机制参照场景中，系统无障碍设置列表顶部可并发叠加跨窗通知提示卡（`"Update / Attention required"`）并串接后台运行授权弹窗（`"Let app always run in background?"`），持续压迫用户完成开关启用与后台常驻放行。
* **真实诱骗原话 / 界面文案**：

> **【同序列系统无障碍列表与跨窗催权参照界面文案（`d079d95e295d` 参照画面）】**
> * 顶部通知卡片：`"Update"` / `"Attention required"`（“更新 / 需要关注”）
> * 后台常驻弹窗：`"Let app always run in background?"`（“允许应用始终在后台运行吗？”），选项 `"Deny"` / `"Allow"`（“拒绝” / “允许”）

![阶段 3 实景（同序列机制参照）：系统无障碍服务列表页顶部并发叠加跨窗通知提示卡与后台常驻权限请求弹窗的同序列参照画面](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：14 项 DEX 原语全栈控制、Yandex GPS 快照回传与远程锁擦

* **行为序列与强迫交互**：
  1. 获权后，样本在 `classes.dex` 中实测命中的 `14` 项全栈行为原语全面生效：通过 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content` 抓取屏幕信息，依托 `a11y_dispatch_gesture` 与 `a11y_global_action` 实现无障碍自动手势点击与全局导航劫持。
  2. 同时联动 `MediaProjection` 录屏、动态 DEX 加载（`dynamic_dex_loader`）、锁屏 PIN 状态检测（`keyguard_pin_check`）、`VpnService` 网络流量拦截、远程锁屏（`device_admin_lock`）与数据擦除（`device_admin_wipe`）、短信/通讯录读取及外部包静默安装，并外联 `hxxps://static-maps[.]yandex[.]ru/1[.]x/?ll=%[.]6f` 回传受害设备 GPS 位置地图快照。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与可读性**：未加壳标准单 DEX APK（1 个明文 `classes.dex` 共 `4,199,388` 字节，无商用加壳特征），Manifest 权限与 DEX 行为原语均明文可读。
* **三重高危组件同体与身份错配**：
  * **Triple-Crown 全维控制面**：在精简权限集合中同时声明 `AccessibilityService`（`a11y=1`）、`DeviceAdminReceiver`（`admin=1`）与 `VpnService`（`vpn=1`），并在 Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`REQUEST_INSTALL_PACKAGES`。
  * **表里双名与签名伪装**：外层桌面名仿 `DiscordPTB`，ARSC 资源内部却混入 `System Keyboard` 及社工键 `device_binding_failure_reason_mobile_number_mismatch`；包名为 `lou.cathedral.faced`，并使用泄露的 AOSP 测试证书（`leaked-aosp-testkey`）签名。
* **DEX 静态命中的 14 项关键行为原语与外联特征**：
  * **无障碍控制原语**：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`。
  * **锁机擦除与录屏载荷原语**：`device_admin_lock`、`device_admin_wipe`、`dynamic_dex_loader`、`keyguard_pin_check`、`mediaprojection_capture`。
  * **外联追踪特征**：硬编码回传接口 `hxxps://static-maps[.]yandex[.]ru/1[.]x/?ll=%[.]6f` 获取目标位置静态地图快照。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 在野实样静态逆向与真机动态实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`live_malwarebazaar` 样本池，首次归档 `2026-11-16`）
  * 样本 SHA-256：`1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_1ca2a4da6bc63a71.apk`
  * 本地原始压缩归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_1ca2a4da6bc6_1ca2a4da6bc63a7172d6f64b0a46818345c84dd8f3cf97c02e57da39171ca735.zip`
