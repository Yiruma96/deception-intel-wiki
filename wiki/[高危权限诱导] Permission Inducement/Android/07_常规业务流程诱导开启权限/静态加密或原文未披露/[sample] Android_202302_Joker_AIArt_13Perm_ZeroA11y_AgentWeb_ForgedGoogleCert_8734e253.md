# [sample] Android 2023-02 Joker 恶意计费与短信木马 Divergent imagination-AI Art（零无障碍高仿谷歌证书与 AgentWeb 实样）

* **攻击类型**：密码框诱导 / 移动恶意计费与短信 OTP 窃取 · 热点 AI 绘画应用伪装、动态 DEX 加载、不可见 WebView（`AgentWeb`）自动化点击与短信验证码窃取
* **活跃时间与地区**：2023-02-28（MalwareBazaar 首次捕获） · Android 移动端平台（标签 `apk, harly, joker, signed`，未限定特定地区） · 原旧档案未披露具体感染量或扣费金额
* **涉事软件与样本**：伪装应用名 `Divergent imagination-AI Art`；包名 `com.pude.archo.aiart`（原始文件名 `com.pude.archo.aiart.apk`，`7,248,797` 字节，`targetSdk=31`，`minSdk=21`）；恶意家族 `Joker`（`Bread` / `Joker-Fleeceware-SmsSpy`）；伪造签名证书主体 `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（SHA-256 `52 ED D0 E9 B5 38 90 BF 8E 5C 53 2B D3 F8 4C FB EC D0 A6 F2 28 97 0E FF 82 3E 27 15 B0 E0 BE F3`）；高危组件与 DEX 原语：`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`package_installer_session`、`webview_js_interface`（`AgentWeb`）、`AccessibilityNodeInfo`、`MediaProjection`；SHA-256 `8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Joker-Fleeceware-SmsSpy_8734e2533ae5_8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Joker-Fleeceware-SmsSpy_8734e2533ae53516.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：蹭 AI 绘画热点分发低权限伪装壳应用

* **行为序列与强迫交互**：
  1. 攻击者蹭 AI 绘画工具热点，上架并分发名为 `Divergent imagination-AI Art`（`com.pude.archo.aiart`）的 Android 应用，并使用伪造 `O=Google Inc., L=Mountain View` 主体的自签名证书（2022–2052）进行签名。
  2. 为规避官方应用商店及单纯以“申请无障碍/设备管理器”作为判黑阈值的检测规则，该样本在 Manifest 中刻意零申请无障碍服务（`Accessibility=0`）、设备管理器（`DeviceAdmin=0`）及通知监听（`NotificationListener=0`），仅保留精简权限集（核心权限 13 项，Manifest 全量声明 17 项），表面提供 AI 绘画壳界面以蒙混过关。
* **真实诱骗原话 / 界面文案**：原文未披露应用商店或分发落地页具体诱骗话术。

#### 阶段 2：后台动态拉取配置与切前台行为链铺垫

* **行为序列与强迫交互**：
  1. 受害者启动应用后，恶意模块在后台静默通过 `dynamic_dex_loader` 拉取远端配置及后续载荷，并内置 `package_installer_session`、`keyguard_pin_check` 与 `MediaProjection` 等高敏原语。
  2. 在同序列移动金融与网银覆盖层攻击流中，恶意软件常以系统安全或辅助能力授权为前置铺垫，实时监听目标金融或支付 App 切至前台的时机（本样本采取低权限零 Manifest 无障碍声明路径绕过商店审查，改由内嵌 DEX 原语与 WebView JS 接口执行自动化交互）。
* **真实诱骗原话 / 界面文案**：原文未披露本样本弹窗话术；同序列移动端系统辅助服务授权流转可参见下方参照图。

![阶段 2 实景（同序列系统权限授权参照）：Android 移动恶意软件诱导跳转系统 Accessibility 列表并弹出允许完全控制设备授权框的通用流转参照（非本样本自身 UI）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：不可见 `AgentWeb` 自动化交互与 WebView 覆盖层凭据收集

* **行为序列与强迫交互**：
  1. 恶意代码通过 `AgentWeb`（`webview_js_interface`）在不可见或全屏 WebView 中打开运营商 WAP 付费订阅页或钓鱼界面，包内嵌入 14 份 HTML/JS 资产，并结合 `a11y_find_by_text` / `AccessibilityNodeInfo` 原语在页面 DOM 中定位并操作交互控件。
  2. 在同序列移动网银覆盖层攻击流中，木马在目标应用切前台或接收 C2 指令后压栈渲染全屏 WebView 登录框或二阶段银行卡核验表单，诱导受害者输入账户口令及银行卡号等敏感信息。
* **真实诱骗原话 / 界面文案**：原文未披露本样本具体诱骗原话；同序列 WebView 登录覆盖层与绑卡核验覆盖层页面交互形态参见下方参照图。

![阶段 3 实景（同序列通用登录覆盖层参照）：WebView 渲染通用登录页面（Hey, Login Now）诱导输入凭据流程参照（非本样本自身 UI）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同序列通用绑卡覆盖层参照）：WebView 渲染 Enter card details 银行卡信息填写覆盖层参照（非本样本自身 UI）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：短信 OTP 自动截取与静默订阅扣费

* **行为序列与强迫交互**：
  1. 后台 `AgentWeb` 浏览器自动模拟点击完成运营商 WAP 付费订阅确认操作。
  2. 木马截取受害者手机收到的短信一次性验证码（OTP）并自动回填至隐藏 WebView 表单，在不惊动受害者的情况下完成恶意扣费订阅或凭据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳包体与内嵌资产**：标准未加壳 APK（`7,248,797` 字节），内含 2 个未加壳 DEX 文件（总计 `9,843,736` 字节，无商用加壳特征），包内嵌入 HTML/JS 资产 14 份。
* **低权限“零无障碍”过审结构**：
  * 包名 / 应用名：`com.pude.archo.aiart` / `Divergent imagination-AI Art`（`targetSdk=31`, `minSdk=21`）。
  * Manifest 全量声明 17 项权限（核心功能权限 13 项），`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`。
* **DEX 高敏行为原语与组件命中**：`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`package_installer_session`、`webview_js_interface`（`AgentWeb`），以及明文符号 `AccessibilityNodeInfo`、`MediaProjection`。
* **伪造 Google 主体自签名证书**：
  ```text
  Common Name: Android
  Organizational Unit: Android
  Organization: Google Inc.
  Locality: Mountain View
  State/Province: California
  Country: US
  SHA-256: 52 ED D0 E9 B5 38 90 BF 8E 5C 53 2B D3 F8 4C FB EC D0 A6 F2 28 97 0E FF 82 3E 27 15 B0 E0 BE F3
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部权威网页报告链接（本篇为基于本地真实归档样本整理的分析档案，原始样本来源标注为 MalwareBazaar `apk, harly, joker, signed` 标签归档）。
* **真实下载样本**：
  * SHA-256：`8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Joker-Fleeceware-SmsSpy_8734e2533ae5_8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Joker-Fleeceware-SmsSpy_8734e2533ae53516.apk`
