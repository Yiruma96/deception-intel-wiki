# [sample] GodFather 极简 7 权限、空白应用名与增强 Web 无障碍窃密样本（`com.melting.mantaught` / `20116083`）

* **攻击类型**：其他用户行为诱骗（无障碍诱导与静默窃密） · 极简低危权限面、空字符串桌面伪装、多语种无障碍自动放行与 `TYPE_ACCESSIBILITY_OVERLAY` 窃密 Android 木马
* **活跃时间与地区**：2024 年 1 月 22 日（MalwareBazaar 捕获，由 PrivateloaderAPK 渠道投递） · 多语种区域（内置英语、日语、波兰语、阿拉伯语自动点击按钮锚点） · 样本文件大小 `5,061,037` 字节，`targetSdk=33`（适配 Android 13），仅声明 `7` 项常规低危权限
* **涉事软件与样本**：
  * **恶意家族**：`GodFather`
  * **样本元数据**：原始文件名 `Chrome.apk`，包名 `com.melting.mantaught`，Manifest 解析应用名 `app_name=""`（空串），`strings.xml` 内伪装为 `Chrome`，双启动入口 `weepie (true)` 与 `unfountained (false)`，签名证书为 AOSP 2008 公开测试密钥 `Email: android@android.com, CN=Android, O=Android, L=Mountain View, C=US`（`META-INF/PLATFORM.RSA`，SHA-256: `C8:A2:E9:BC...`），样本 SHA-256 `20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3`
  * **极简声明权限（仅 7 项）**：`INTERNET`、`FOREGROUND_SERVICE`、`POST_NOTIFICATIONS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WAKE_LOCK`、`DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`（静态字节核验亦检出 `BIND_ACCESSIBILITY_SERVICE` 与 `QUERY_ALL_PACKAGES`）
  * **核心配置与资源**：增强 Web 无障碍服务 `com.melting.mantaught.paler`（`res/xml/preferences.xml`）；设备管理策略配置 `res/xml/device_admin_sample.xml`（含 9 项设备管理策略节点，但底层权限清单未见对应 `BIND_DEVICE_ADMIN` 声明）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GodFather_20116083565a_20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_20116083565a50f6.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简权限投递与空白桌面名称伪装

* **行为序列与强迫交互**：
  1. 样本经 PrivateloaderAPK 分发渠道投递，文件命名为 `Chrome.apk`，`targetSdk` 提升至 `33` 以适配 Android 13 环境。
  2. 为降低安装阶段权限警报与静态风险评分，Manifest 刻意不申请 `READ_SMS`、`SYSTEM_ALERT_WINDOW` 等敏感权限，仅声明 7 项常规低危权限。
  3. 应用采用 AOSP 公开测试密钥（`META-INF/PLATFORM.RSA`）签发，将 Manifest 应用名称置为空字符串 `app_name=""`（`strings.xml` 中则保留 `Chrome`），并预设主入口 `weepie`（启用）与休眠换壳别名 `unfountained`（未启用）。
* **真实诱骗原话 / 界面文案**：

> **【内部伪装应用名（`strings.xml`）】**
> * `"Chrome"`

#### 阶段 2：无障碍诱导与多语种“Allow”自动点击放行

* **行为序列与强迫交互**：
  1. 应用诱导受害者为无障碍服务 `com.melting.mantaught.paler` 授予无障碍权限。
  2. 一旦获权，服务借助 `res/xml/preferences.xml` 中全量开启的 `canRetrieveWindowContent="true"` 与 `canPerformGestures="true"`，依据宿主设备系统语言自动检索弹窗内的“允许”按钮文本并触发手势自动点击（`a11y_dispatch_gesture`、`a11y_find_by_id` / `a11y_find_by_text`、`a11y_global_action`），自动放行后续电池优化白名单与运行时权限弹窗。
* **真实诱骗原话 / 界面文案**：

> **【四语种自动点击目标按钮文案（`strings.xml#allow`）】**
> * `"Allow"`（英语：允许）
> * `"許可"`（日语：允许）
> * `"Zezwolić"`（波兰语：允许）
> * `"السماح"`（阿拉伯语：允许）

#### 阶段 3：增强型 Web 无障碍透视、锁屏探测与覆盖层窃密边界

* **行为序列与强迫交互**：
  1. 服务配置显式开启了较为罕见的 `canRequestEnhancedWebAccessibility="true"`，可在混合 WebView 网页内部透视并读取网页控件结构。
  2. 样本无需申请 `SYSTEM_ALERT_WINDOW` 权限，即可在 DEX 中调用无障碍专属窗口类型 `TYPE_ACCESSIBILITY_OVERLAY` 实现顶层覆盖，并结合 `keyguard_pin_check` 探测锁屏凭据；早期档案记载其面向 400 余款银行与加密钱包目标，同时配置文件 `res/xml/device_admin_sample.xml` 中包含 9 项完整设备管理策略（`reset-password`、`wipe-data`、`force-lock` 等）。
  3. **静态边界说明**：静态字节扫描证实该样本未加壳（单 `classes.dex` 约 9.61 MB），代码字符串命中 `password`、`cvv`，但包内 `html_assets` 与外联 `urls` 均为空（本地无预置网页覆盖层），且清单层面未见 `BIND_DEVICE_ADMIN` 权限声明；覆盖层载荷若存在需由远端动态下发并在运行时观测确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与签名结构**：文件大小 `5,061,037` 字节，ZIP 共 605 个条目，未加壳，含单一 `classes.dex`（约 `9.61 MB`）。签名证书为 AOSP 公开测试密钥 `META-INF/PLATFORM.RSA`（`Email: android@android.com, CN=Android, O=Android, L=Mountain View, C=US`）。
* **Manifest 极简权限与双入口**：仅声明 `INTERNET`、`FOREGROUND_SERVICE`、`POST_NOTIFICATIONS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WAKE_LOCK`、`DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`（静态核验另含 `BIND_ACCESSIBILITY_SERVICE`），配合空白 `app_name=""` 与 `weepie`/`unfountained` 双启动入口。
* **增强型 Web 无障碍配置（`res/xml/preferences.xml`）**：
  * 服务类 `com.melting.mantaught.paler`：`eventTypes=0xFFFFFFFF`、`notificationTimeout=50ms`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canRequestEnhancedWebAccessibility="true"`。
* **设备管理器策略配置文件（`res/xml/device_admin_sample.xml`）**：
  * 声明了全套 9 项设备管理策略节点：`<limit-password/>`、`<watch-login/>`、`<reset-password/>`、`<disable-keyguard-features/>`、`<force-lock/>`、`<wipe-data/>`、`<expire-password/>`、`<encrypted-storage/>`、`<disable-camera/>`（注：底层权限扫描未在 Manifest 权限列表中检出 `BIND_DEVICE_ADMIN`）。
* **DEX 高危 API 命中（7 项）**：`a11y_dispatch_gesture`、`a11y_find_by_id/text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`type_accessibility_overlay`；密码相关字符串命中 `password`、`cvv`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇基于 MalwareBazaar 捕获样本及本地深度字节静态逆向分析档案整理）
* **真实下载样本**：
  * **样本来源与 SHA-256**：MalwareBazaar（捕获日期 `2024-01-22`，渠道 `PrivateloaderAPK`） · `20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GodFather_20116083565a_20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_20116083565a50f6.apk`
  * **关联归档文件与真机目录**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\20116083565a50f6\20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\20116083565a50f6\20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.zip`（归档解压密码 `infected`）；真机 UTG 审计目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GodFather__2011608356`
