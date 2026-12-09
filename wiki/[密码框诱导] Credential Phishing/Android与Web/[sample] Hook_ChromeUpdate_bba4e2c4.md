# [sample] Hook v3伪装Chrome Update降级targetSdk=28并内嵌7组随机HTML覆盖资产样本（bba4e2c4）

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan，`Hook v3` 家族）· 仿冒浏览器更新包 `Chrome Update`，通过压低 `targetSdk=28` 规避 Android 13+ 受限设置与后台启动限制，叠加无障碍、设备管理器与通知监听三组件权限，并在 `assets/` 目录内置 7 份随机命名的本地 HTML/文本覆盖层模板窃取银行凭据。
* **活跃时间与地区**：2025 年 1 月 10 日捕获（来源池 `live_malwarebazaar`）· 面向全球 Android 用户广撒网投放（原档案未披露该单包具体感染规模、定向地区及涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`Hook`（`Hook v3` 分支）
  * **伪装应用与桌面名**：`Chrome Update`（冒充 Google Chrome 浏览器更新程序）
  * **包名**：`com.pxqqxxcnm.osmcneyig`
  * **SDK 与权限规模**：`minSdk=27`、`targetSdk=28`（刻意降级锁定至 Android 9 API 级别）；Manifest 声明 `33` 项权限
  * **签名证书**：`Common Name: autotypicPapilionaceae, Organizational Unit: AU, Organization: autotypicPapilionaceae, Locality: autotypicPapilionaceae, State/Province: autotypicPapilionaceae, Country: AU`
  * **核心恶意组件与资产**：无障碍服务 `com.kegilujojiwa.yogilave.bexabibisa.zocuyihasa`、设备管理器接收器、通知监听服务（`NotificationListenerService`）；`assets/` 内嵌 7 份随机命名 HTML/文本覆盖资产（含 `assets/eixrdjnj.html`、`assets/yrvbfrhb/ugiyvybx.html`、`assets/quunypxx/qfrqxwtc.html` 等）
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`ACTION_MANAGE_OVERLAY_PERMISSION`（悬浮窗）、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`SEND_SMS`、`CAMERA`、`QUERY_ALL_PACKAGES`
  * **SHA-256**：`bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b`（`5,040,312` 字节，约 `5.04 MB`）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_bba4e2c4bcd1_bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_bba4e2c4bcd19f41.apk`；本地实样实体 `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bba4e2c4bcd19f41\bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 `Chrome Update` 浏览器更新投放并降级 `targetSdk=28`

* **行为序列与强迫交互**：
  1. 样本以常见系统组件维护名义伪装为 `Chrome Update` 诱导用户侧载安装，底层包名为随机字符串 `com.pxqqxxcnm.osmcneyig`，使用自签名证书（`CN=autotypicPapilionaceae, C=AU`）。
  2. 安装包刻意将 `targetSdkVersion` 锁定为 `28`（对应 Android 9），以此规避 Android 10–14 在后台拉起 Activity、受限设置与权限收紧方面的部分兼容性约束。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装名称】**
> * 应用展示名称：`"Chrome Update"`

#### 阶段 2：叠加申请无障碍、设备管理器、通知监听与电池豁免权限

* **行为序列与强迫交互**：
  1. 应用运行后依托 Manifest 声明的 33 项权限，围绕“系统/浏览器更新必需权限”话术依次要求用户开启悬浮窗（`ACTION_MANAGE_OVERLAY_PERMISSION`）、电池优化白名单（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）、短信读写（`READ_SMS`、`SEND_SMS`）、相机（`CAMERA`）及应用列表读取（`QUERY_ALL_PACKAGES`）。
  2. 同时在组件层同步注册无障碍服务（`com.kegilujojiwa.yogilave.bexabibisa.zocuyihasa`）、设备管理器与通知监听服务，形成监听通知、拦截短信、常驻保活与防止卸载的三组件权限底座。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内引导弹窗具体文字（主 DEX 经混淆/加壳处理，动态引导文案需运行期抓取）。

#### 阶段 3：引导进入系统无障碍设置授权全控能力

* **行为序列与强迫交互**：
  1. 引导用户跳转系统无障碍设置列表开启 `com.kegilujojiwa.yogilave.bexabibisa.zocuyihasa` 服务，使木马获得跨应用窗口切换感知、屏幕文本读取及模拟点击授权。
  2. 结合设备管理器组件，在获权后阻碍用户前往设置页撤回权限或卸载应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段系统列表详情页具体描述全文。

![阶段 3 实景（同行为序列机制参照）：Android 无障碍权限诱导典型系统交互流转参照（图示为另一样本从系统 Accessibility 列表点击 "Protezione Cliente" 并弹出 "Allow Protezione Cliente to have full control of your device?" 系统确认框的 7 帧真机画面）](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：监测前台金融应用并加载本地随机命名 HTML 覆盖层窃密

* **行为序列与强迫交互**：
  1. 尽管主 DEX 静态敏感 API 调用被保护层隐藏，但安装包 `assets/` 目录中直接保留了 7 份随机命名的本地 HTML/文本覆盖注入模板（包括 `assets/eixrdjnj.html`、`assets/yrvbfrhb/ugiyvybx.html`、`assets/quunypxx/qfrqxwtc.html` 等）。
  2. 当无障碍服务侦测到受害者将目标移动网银或金融应用切至前台时，木马即调用 `ACTION_MANAGE_OVERLAY_PERMISSION` 权限在真实应用上层加载上述混淆命名的本地 WebView 表单，套取登录账号密码与银行卡信息，并配合通知监听与短信权限窃取二次验证口令。
* **真实诱骗原话 / 界面文案**：原文未披露 `assets/` 下随机命名本地 HTML 模板内部展示给用户的具体银行覆盖层表单正文。

![阶段 4 实景（同行为序列机制参照）：移动木马监测目标应用切前台后压栈的全屏 WebView 登录表单机制参照（图示为另一样本的 "Hey, Login Now" / "Employee ID" 输入框与 "Next"、"Forgot password?" 界面流转）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列机制参照）：网银覆盖层串联二阶段银行卡信息核验 WebView 覆盖层参照（白底网页展示 "Enter card details" 标题、卡组织标识、"Card number" 输入框与蓝色 "Continue" 按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

1. **`targetSdk=28` 降级与随机拼音化服务名**：
   * Manifest 指定 `minSdk=27 -> targetSdk=28`，包名 `com.pxqqxxcnm.osmcneyig` 与无障碍服务类名 `com.kegilujojiwa.yogilave.bexabibisa.zocuyihasa` 均采用随机字母组合命名，证书为 `CN=autotypicPapilionaceae, OU=AU, O=autotypicPapilionaceae, C=AU`。
2. **DEX 静态隐藏与 `assets/` 混淆 HTML 覆盖资产共存**：
   * 样本主逻辑对敏感 API 实施了加壳/混淆保护，导致静态明文敏感 API 检索命中数为 0；但在未加密的资源资产区 `assets/` 中仍可提取出 7 份随机命名的 HTML/文本覆盖文件（如 `assets/eixrdjnj.html`、`assets/yrvbfrhb/ugiyvybx.html`、`assets/quunypxx/qfrqxwtc.html`），暴露其本地离线 WebView 覆盖层注入机制。
   * **分析边界说明**：Manifest 中的三组件（无障碍、设备管理、通知监听）与 33 项权限及 `assets/` 内嵌 HTML 资产均可直接静态观测；主 DEX 运行期解密调度逻辑及各 HTML 模板与目标银行包名的对应映射需动态运行或解壳分析补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页报道 URL（本档案依据 `live_malwarebazaar` 样本池于 2025-01-10 捕获的实样静态分析整理）。
* **真实下载样本**：
  * **样本实体（`Hook v3` · `Chrome Update`）**：
    * 完整 SHA-256：`bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_bba4e2c4bcd1_bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_bba4e2c4bcd19f41.apk`
    * 本地落盘实体：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bba4e2c4bcd19f41\bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.apk`、`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.zip`
