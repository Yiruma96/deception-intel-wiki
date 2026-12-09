# [sample] Hook 家族伪装 Ultraviewer 远程桌面协议页与 WebView 凭据诱导样本（`6ca691c97ab0`）

* **攻击类型**：密码框诱导 · Android 移动网银 WebView 覆盖层钓鱼与伪装远程桌面诱导分发（`Hook` 家族远程控制壳变体）
* **活跃时间与地区**：2025 年 11 月 7 日首次在 MalwareBazaar 捕获（`2025-11-07 06:45:49`） · 面向全球移动端用户（内含英文协议欢迎页及第三方支付/广告 SDK 外联路径）
* **涉事软件与样本**：
  * **恶意家族**：`Hook`（Android 平台，MalwareBazaar 标签 `apk, hook`）
  * **伪装名称 / 包名**：伪装远程协助工具 `Ultraviewer`，真实包名为 `com.half.powder`（主 Activity 为 `com.olympic.hen.Dbiologygadget`；原始上传文件名 `7ec62d3c50d033b0857fe6f7e1e09de219001cf3bcc25fe5ddac25596b0c2922.apk`，`minSdk=26` / `targetSdk=31`）
  * **高危权限（Manifest 显式声明）**：`android.permission.REQUEST_INSTALL_PACKAGES`（允许引导或静默拉起二阶段恶意 APK 安装）
  * **样本 SHA-256**：`6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509`（APK 体积 `8,711,027` 字节；本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_6ca691c97ab0_6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_6ca691c97ab0028c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：远程桌面工具 `Ultraviewer` 外壳伪装与服务条款同意门控

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷伪装为知名远程桌面/协助软件 `Ultraviewer`（包名 `com.half.powder`）在外部渠道分发。
  2. 受害者安装并冷启动应用后，入口 `Dbiologygadget` 呈现高仿的蓝色显示器图标与 `Welcome to UltraViewer` 欢迎页，以服务条款协议与“向 Google 发送使用统计与崩溃报告”的合规外观掩盖真实意图，诱导用户点击醒目的蓝色 `Accept & Continue` 按钮继续流程。
* **真实诱骗原话 / 界面文案**：

> **【`Ultraviewer` 伪装欢迎页原话】**
> * `"Welcome to UltraViewer"`（欢迎使用 UltraViewer）
> * `"By using UltraViewer, you agree to the UltraViewer Terms of Service, and the UltraViewer UltraViewer and UltraViewer OS Additional Terms of Service"`（使用 UltraViewer 即表示您同意 UltraViewer 服务条款以及 UltraViewer OS 附加服务条款）
> * `"Help make UltraViewer better by sending usage statistics and crash reports to Google."`（通过向 Google 发送使用统计数据和崩溃报告来帮助改进 UltraViewer。）
> * `"Accept & Continue"`（接受并继续）

![阶段 1 实景（本样本模拟器实测首屏画面）：`Welcome to UltraViewer` 欢迎页展示蓝色显示器图标、仿制服务条款文本、统计上报复选框及蓝色 `Accept & Continue` 按钮](../../assets/samples/android/6ca691c97ab0_emu_step1.png)

#### 阶段 2：安装未知应用权限引导与二阶段载荷加载准备

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中显式声明 `REQUEST_INSTALL_PACKAGES` 权限（且未在当前外壳静态声明无障碍服务），为后续通过滴管（Dropper）释放二阶段功能载荷或诱导安装带完整无障碍权限的衍生包预留通路。
  2. 同时包内预置了 WebView 资产及内嵌 HTML/JS 资源，并在 DEX 字符串中携带大量金融核验与凭据诱导语义关键词（`accessibility`、`update`、`password`、`密码`、`pin`、`cvv`、`otp`、`wallet`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`loan`、`credit`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：目标金融应用覆盖层与账密凭据诱导

* **行为序列与强迫交互**：
  1. 遵循 `Hook` 家族银行覆盖层木马的标准执行序列，当触发目标网银、支付或账户登录场景时，载荷通过内置 WebView 渲染全屏登录覆盖层页面。
  2. 仿冒登录框要求受害者输入账户名、登录口令或员工/客户编号并点击提交，从而截取登录凭据。
* **真实诱骗原话 / 界面文案**：

> **【同序列移动网银 WebView 覆盖层典型索密文案（参照实景）】**
> * `"Hey, Login Now"` / `"Next"` / `"Forgot password?"`（嘿，立即登录 / 下一步 / 忘记密码？）

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层实拍参照）：目标应用切前台时压栈渲染的全屏 WebView 登录表单，诱导用户输入账号并点击下一步提交](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：二阶段银行卡详情与安全码套取

* **行为序列与强迫交互**：
  1. 在获取基础登录凭据后，覆盖层进一步衔接二阶段银行卡详情验证页，要求用户录入完整银行卡号及关联校验字段（如 CVV、3DS 认证响应等，DEX 中命中 `ThreeDSecureAuthenticationResponse` 及多条支付/金融相关字符串）。
  2. 收集到的登录口令与银行卡信息通过外联网络通道回传至攻击者基础设施，完成盗刷或账户接管。
* **真实诱骗原话 / 界面文案**：

> **【同序列二阶段卡密核验覆盖层表单原话（参照实景）】**
> * `"Enter card details"` / `"Card number"` / `"Continue"`（输入银行卡详情 / 卡号 / 继续）

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：仿制多卡组织图标与银行卡号输入框，诱导用户提交支付卡片信息](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **打包壳层与资产特征**：样本含 6 个 DEX 文件，未见商业加壳器特征，内置 WebView 资产与 1 份内嵌 HTML/JS 资源；`AndroidManifest.xml` 仅直接声明 `android.permission.REQUEST_INSTALL_PACKAGES`，未直接注册 `AccessibilityService`（体现典型“轻量外壳 + 诱导装包/WebView 加载”结构）。
* **核心组件与支付/诱骗字符串特征**：
  * 注册主 Activity `com.olympic.hen.Dbiologygadget`。
  * 静态提取命中支付认证类名/标识 `ThreeDSecureAuthenticationResponse`，以及覆盖层与凭据钓鱼关键语义词表：`accessibility`、`update`、`password`、`密码`、`pin`、`cvv`、`otp`、`wallet`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`loan`、`credit`。
* **静态提取的外部 URL 与第三方 SDK 端点（完整清单）**：
  * 本地调试回环地址：[http://10.0.2.2:3000](http://10.0.2.2:3000)
  * 支付网关与沙盒端点：[https://api.braintreegateway.com](https://api.braintreegateway.com)、[https://api.sandbox.braintreegateway.com](https://api.sandbox.braintreegateway.com)
  * 媒体与元数据关联 URL：[http://musicbrainz.org](http://musicbrainz.org)、[http://www.id3.org/dummy/ufid.html](http://www.id3.org/dummy/ufid.html)、[https://www.youtube.com/embed](https://www.youtube.com/embed)（及 `https://www.youtube.com/iframe_api`）
  * 崩溃日志与广告 SDK 上报地址：[https://errnewlog.umeng.com/api/crashsdk/logcollect](https://errnewlog.umeng.com/api/crashsdk/logcollect)、[https://errnewlogos.umeng.com/api/crashsdk/logcollect](https://errnewlogos.umeng.com/api/crashsdk/logcollect)、[https://gateway.unityads.unity3d.com/tools/convert_ad_response_to_ad_markup](https://gateway.unityads.unity3d.com/tools/convert_ad_response_to_ad_markup)、[https://gateway.unityads.unity3d.com/v1](https://gateway.unityads.unity3d.com/v1)、[https://scar.unityads.unity3d.com/v1/capture-scar-signals](https://scar.unityads.unity3d.com/v1/capture-scar-signals)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（6ca691c97ab0028c）](https://bazaar.abuse.ch/sample/6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509)
* **真实下载样本**：
  * **SHA-256**：`6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509`（[MalwareBazaar 归档页](https://bazaar.abuse.ch/sample/6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509)）
  * **本地样本总库路径**：
    * 加密归档包：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_6ca691c97ab0_6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509.zip`（原始落盘：[6ca691c97ab0028c.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509.zip)）
    * 解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_6ca691c97ab0028c.apk`（原始落盘：[6ca691c97ab0028c.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6ca691c97ab0028c/6ca691c97ab0028ce9acade5d079289668b1d0339ad330181c84fc7e7114c509.apk)）
