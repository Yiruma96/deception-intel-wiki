# [sample] Hook 家族意大利语安全检测应用 `Sicurezza APP` 权限诱导与扫描遮罩样本（`2b332adf4e52`）

* **攻击类型**：密码框诱导 · Android 移动网银 WebView 覆盖层钓鱼与无障碍/录屏窃密（`Hook` 家族意大利语安全软件伪装变体）
* **活跃时间与地区**：2025 年 5 月 27 日首次在 MalwareBazaar 捕获（`2025-05-27 08:56:44`） · 面向意大利语地区 Android 用户（全套冷启动引导与安全分析遮罩页均采用地道意大利语文案）
* **涉事软件与样本**：
  * **恶意家族**：`Hook`（Android 平台，MalwareBazaar 标签 `apk, hook, signed, Spy-Agent-DUD`）
  * **伪装名称 / 包名**：应用名与系统无障碍服务名伪装为 `Sicurezza APP`（意为“安全应用”，配带 `2025` 字样的清理刷盾牌状图标），真实包名为混淆后的随机前缀命名 `p31e2586d.p0e6e1473.pca88ca83`（原始文件名 `ce361748bed2a8cb5e023eccb1736a17.apk`，`minSdk=28` / `targetSdk=33`）
  * **高危权限（Manifest 声明 26 项权限，DEX 明文命中关键控制 API）**：`BIND_ACCESSIBILITY_SERVICE`（`AccessibilityService` / `AccessibilityNodeInfo`）、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`
  * **样本 SHA-256**：`2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa`（APK 体积 `23,340,828` 字节；本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_2b332adf4e52_2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_2b332adf4e52168c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安全软件 `Sicurezza APP` 伪装投放与金色盾牌权限引导页

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装成意大利语安全检测应用 `Sicurezza APP` 并带有签名（`signed`），诱使意大利语受害者侧载安装。
  2. 冷启动后，应用展示白底全屏权限引导页，中央放置金色边框蓝底的对勾盾牌图标，以“为正确启用本应用必须允许所有权限”的合规提示强迫用户点击底部的橙色边框 `Prosegui`（继续）按钮，未提供任何跳过或拒绝选项。
* **真实诱骗原话 / 界面文案**：

> **【意大利语金色盾牌冷启动引导页原话】**
> * `"Per abilitare correttamente l'app è necessario consentire tutti i permessi. Clicca sul pulsante \"Prosegui\" in basso per continuare."`（为了正确启用该应用，必须允许所有权限。请点击下方的“继续”按钮以继续。）
> * `"Prosegui"`（继续）

![阶段 1 实景（本样本模拟器实测首屏画面）：白底页面展示金色盾牌对勾图标、意大利语全权限必须同意提示以及底部橙框 `Prosegui` 按钮](../../assets/samples/android/2b332adf4e52_emu_step1.png)

#### 阶段 2：跳转系统无障碍列表与“安全扫描进行中”防操作遮罩

* **行为序列与强迫交互**：
  1. 点击 `Prosegui` 后，应用直接拉起 Android 系统「无障碍（Accessibility）」设置列表，在「已下载的应用」中呈现名为 `Sicurezza APP`（状态 `Off`）的条目（绑定 `res/xml/accessibility_service_description.xml` 描述文件），诱导用户授予完整无障碍控制权限及电池优化豁免（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）。
  2. 在执行后台控制、权限收割或阻断用户操作时，木马内置的浅蓝底色 WebView 覆盖层可渲染“安全分析（`ANALISI SICUREZZA`）”页面，中央显示动态渐变无限符号，明文警告用户正在扫描、“请勿以任何方式与设备交互以免断开连接”，借此防止用户打断后台窃密与控制动作。
* **真实诱骗原话 / 界面文案**：

> **【意大利语 `ANALISI SICUREZZA` WebView 遮罩页原话】**
> * `"ANALISI SICUREZZA"`（安全分析）
> * `"Scansione in corso."`（扫描正在进行中。）
> * `"Ti invitiamo a non interagire in alcun modo con il dispositivo per evitare disconnessioni."`（请您不要以任何方式与设备交互，以免断开连接。）

![阶段 2 实景（本样本模拟器实测画面）：Android 无障碍设置列表页显示伪装条目 `Sicurezza APP`（Off），旁含清理刷状图标](../../assets/samples/android/2b332adf4e52_emu_step2.png)

![阶段 2 实景（本样本包内真实提取的 WebView 遮罩画面）：浅蓝色 `ANALISI SICUREZZA` 页面显示扫描进行中与禁止交互提示，用于在后台操作期间稳住受害者](../../assets/samples/android/2b332adf4e52_apk_webview_overlay.png)

#### 阶段 3：目标网银应用切前台监测与 WebView 账号密码覆盖层压栈

* **行为序列与强迫交互**：
  1. 取得无障碍与 `QUERY_ALL_PACKAGES` 权限后，木马驻留前台服务（`FOREGROUND_SERVICE`）持续监测设备内目标银行或金融应用切入前台的时机。
  2. 一旦侦测到目标金融应用启动，木马立即在合法窗口上方渲染全屏 WebView 动态 HTML 覆盖层，伪装登录界面诱导受害者输入账户凭证，并可同步结合 `MediaProjection` 捕获屏幕内容。
* **真实诱骗原话 / 界面文案**：

> **【同序列移动网银 WebView 覆盖层典型索密文案（参照实景）】**
> * `"Hey, Login Now"` / `"Next"` / `"Forgot password?"`（嘿，立即登录 / 下一步 / 忘记密码？）

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层实拍参照）：目标金融应用切前台瞬时压栈的全屏 WebView 登录框，诱导用户输入账号口令并提交](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：二阶段银行卡密套取、短信验证码拦截与设备管理器防卸载

* **行为序列与强迫交互**：
  1. 在套取登录口令后，恶意覆盖层可串联二阶段银行卡详情校验表单，骗取卡号、CVV、PIN 等支付敏感字段。
  2. 利用清单声明的 `READ_SMS`、`RECEIVE_SMS` 与 `SEND_SMS` 权限在后台截获银行 OTP 短信验证码，同时借助 `BIND_DEVICE_ADMIN` 权限阻断用户常规卸载流程。
* **真实诱骗原话 / 界面文案**：

> **【同序列二阶段卡密核验覆盖层表单原话（参照实景）】**
> * `"Enter card details"` / `"Card number"` / `"Continue"`（输入银行卡详情 / 卡号 / 继续）

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：仿冒卡组织与银行卡号输入框页面，诱导受害者补全支付卡片凭据](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构与高度混淆命名**：
  * 样本为已签名（`signed`）且未加壳的标准 APK，包含 1 个明文 `classes.dex`（体积 `11,052,784` 字节），无商用加壳器特征，内嵌 3 份 HTML/JS 资产（含上述意大利语引导与 `ANALISI SICUREZZA` 遮罩资源）。
  * 包名与四大组件类名全部采用十六进制散列式随机标识符混淆（如包名 `p31e2586d.p0e6e1473.pca88ca83`），注册的混淆 Activity 包括 `peb24d4a3`、`pe3f1ee8f`、`peb8326e9`、`pb6fe4b38`、`pe5d6af1a`、`p1c831545`、`p6cb6535c`，混淆 Service 包括 `p7a0ef209`、`p4245a391`、`pdc90e637`、`p4c1a2400`、`p216456e4`。
* **无障碍与核心权限静态特征**：
  * `AndroidManifest.xml` 声明 26 项权限，并绑定无障碍配置描述文件 `res/xml/accessibility_service_description.xml`。
  * DEX 与 Manifest 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`。
* **外联加密隐匿与诱骗关键词**：
  * 静态字符提取未见明文 C2 URL（推断相关远控地址经加密处理或存放于原生 `.so` 库中）；DEX 字符串集中命中 `accessibility`、`update`、`password`、`密码`、`pin`、`cvv`、`otp`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`loan`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（2b332adf4e52168c）](https://bazaar.abuse.ch/sample/2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa)
* **真实下载样本**：
  * **SHA-256**：`2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa`（[MalwareBazaar 归档页](https://bazaar.abuse.ch/sample/2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa)）
  * **本地样本总库路径**：
    * 加密归档包：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_2b332adf4e52_2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.zip`（原始落盘：[2b332adf4e52168c.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.zip)）
    * 解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_2b332adf4e52168c.apk`（原始落盘：[2b332adf4e52168c.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2b332adf4e52168c/2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.apk)）
