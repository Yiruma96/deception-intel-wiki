# [事件] Apple官方Authentication Services认证服务框架规范：ASWebAuthenticationSession、自动填充凭据提供者与Platform SSO对抗仿冒登录框

* **攻击类型**：高危权限诱导与凭证钓鱼 · 恶意应用规避 macOS 原生认证隔离框架（`ASWebAuthenticationSession` / Platform SSO）伪造登录框，以及自动填充/凭据迁移接口滥用风险
* **活跃时间与地区**：框架规范适用版本覆盖 iOS 12.0+、iPadOS 12.0+、Mac Catalyst 13.0+、macOS 10.15+、tvOS 13.0+、visionOS 1.0+、watchOS 6.0+（文档抓取与整理时间：2026-12） · 全球 · 原文为 Apple Developer 官方框架规范文档，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉及 Apple `Authentication Services` 官方框架组件 `ASAuthorizationController` / `AuthorizationController`、`ASAuthorizationResult`、`ASWebAuthenticationSession` / `WebAuthenticationSession`、`ASWebAuthenticationSessionWebBrowserSessionManager`、`ASWebAuthenticationSessionWebBrowserSupportCapabilities`、`ASAuthorizationAppleIDProvider` / `ASAuthorizationAppleIDCredential`、`SignInWithAppleButton`（Entitlement：`com.apple.developer.applesignin`）、`ASAuthorizationPasswordProvider` / `ASPasswordCredential`、`ASCredentialProviderViewController`（Entitlement：`com.apple.developer.authentication-services.autofill-credential-provider`）、`ASAutoFillURLScope`、`ASCredentialExportManager` / `ASCredentialImportManager`（`ASCredentialExchangeActivity`、`ASCredentialImportToken`）、`ASOneTimeCodeCredentialIdentity` / `ASDeliveredVerificationCodesManager`、`Platform Single Sign-on (Platform SSO)`（`ASAuthorizationProviderExtensionUserLoginConfiguration` 等）；攻击场景涉及伪装为办公插件、盗版软件的恶意 macOS 应用在进程内嵌入不受保护的 WebView 或自绘窗口仿冒 Apple ID、iCloud 或企业 SSO 登录界面；无关联恶意二进制样本 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装办公插件或盗版软件落地并制造身份核验借口

* **行为序列与强迫交互**：
  1. 攻击者通过假冒办公辅助插件、生产力软件或破解版应用等渠道在 macOS 终端落地并诱导用户运行。
  2. 应用启动或点击核心功能时，主动中断操作流程，声称需要核验受害者的 Apple ID 或企业单点登录（SSO）身份以完成软件授权激活，借此合理化后续弹出的账号密码输入框。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原有安全分析档案转述称，伪装为假办公插件或盗版软件的恶意 macOS 应用常以需要验证 Apple ID 或企业单点登录以激活授权为由，主动拉起伪造的身份认证页面。（注：Apple Developer 官方《Authentication Services》文档仅阐述系统认证 API 与安全架构，未收录在野攻击者原话。）

#### 阶段 2：刻意规避 `ASWebAuthenticationSession` 与 Platform SSO 系统隔离通道

* **行为序列与强迫交互**：
  1. 依据 Apple 官方 `Authentication Services` 设计规范，正规应用应当依赖系统原生托管的认证通道来隔绝宿主应用对用户明文凭据的窥探：网页 OAuth 与 Web 登录应使用 `ASWebAuthenticationSession`（或 `WebAuthenticationSession`）交由系统浏览器会话托管；Apple ID 登录应通过 `ASAuthorizationAppleIDProvider` 与 `com.apple.developer.applesignin` 权限由系统弹窗完成；企业级统一认证应接入 macOS `Platform Single Sign-on (Platform SSO)` 扩展。
  2. 恶意应用刻意绕过上述原生框架，既不调用 `ASWebAuthenticationSession` 也不使用 `ASAuthorizationController` 或 Platform SSO 系统扩展，而是在自身进程内展示无系统地址栏、隐藏真实 URL 的嵌入式 WebView，或使用无边框高仿自绘登录窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：展示高仿登录框诱骗输入明文口令与一次性验证码

* **行为序列与强迫交互**：
  1. 恶意自绘窗口或内嵌 WebView 高度模仿 macOS 系统认证弹窗、Apple ID 登录页或企业 SSO 门户外观。由于缺少 `ASWebAuthenticationSession` 提供的浏览器隔离上下文与可信来源域名展示，受害者难以从视觉上辨别该窗口实为普通第三方进程绘制。
  2. 受害者顺手在假输入框中键入 Apple ID 或企业账号的明文口令，并在收到二次验证提示后继续输入一次性验证码（OTP）。在正规框架下，AutoFill 依赖 `ASAutoFillURLScope` 校验受支持 URL 范围且支持通过通行密钥（Passkeys）完成无密码公钥认证，而自绘/未隔离 WebView 绕开了系统的域名绑定防呆提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：截获明文凭据并企图触及自动填充与凭据迁移通道

* **行为序列与强迫交互**：
  1. 恶意进程直接拦截自身窗口内的键盘输入事件、JavaScript 表单提交内容或 WebView 请求数据，将受害者的明文账号密码与一次性验证码回传攻击者，完成 Apple ID 或企业身份接管。
  2. 在更深层的持久化与凭据搜刮场景中，未获可信资质或伪装过审的恶意应用还可能诱导用户授权启用第三方自动填充凭据提供者扩展（`AutoFill Credential Provider Entitlement` / `ASCredentialProviderViewController`），或借助凭据导入导出接口（`ASCredentialExportManager` / `ASCredentialImportManager`）尝试触发凭据迁移流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple `Authentication Services` 安全隔离与对抗基线**（摘自 Apple Developer 官方框架参考）：
  * **网页认证会话隔离（Web Authentication Sessions）**：
    * `ASWebAuthenticationSession` / `WebAuthenticationSession`：由系统提供的独立浏览器认证会话，用于 OAuth 及第三方 Web 登录，确保宿主应用无法读取用户在认证网页中输入的密码与会话 Cookie。
    * 第三方浏览器协同支持：`ASWebAuthenticationSessionWebBrowserSessionManager` 与 `Info.plist` 键 `ASWebAuthenticationSessionWebBrowserSupportCapabilities`，用于声明并管理合规浏览器处理跨应用认证请求的能力。
  * **原生身份与无密码认证（Sign In with Apple & Passkeys）**：
    * 授权请求控制器：`ASAuthorizationController`（AppKit/UIKit）、`AuthorizationController`（SwiftUI）及结果枚举 `ASAuthorizationResult`。
    * Apple ID 原生登录：`ASAuthorizationAppleIDProvider`、`ASAuthorizationAppleIDCredential`、`SignInWithAppleButton`，需声明 `com.apple.developer.applesignin` Entitlement。
    * 公私钥无密码认证（Passkeys）：基于 iCloud 钥匙串或物理安全密钥的 `Public-Private Key Authentication`、`ASAuthorizationAccountCreationPlatformPublicKeyCredential` 等，从机制上消除可被钓鱼框截获的静态明文口令。
  * **自动填充与一次性验证码域控（AutoFill & OTP）**：
    * 凭据提供者扩展：`ASCredentialProviderViewController`，须经用户显式授权且应用具备 `com.apple.developer.authentication-services.autofill-credential-provider` Entitlement 方可在 Safari 与其他应用中提供自动填充。
    * URL 作用域与验证码管理：`ASAutoFillURLScope` 约束自动填充支持的 URL 组件子集；`ASOneTimeCodeCredentialIdentity`、`ASDeliveredVerificationCodesManager` 与 `ASVerificationCode` 规范系统级 OTP 填充；`ASCredentialDataManager`、`ASGeneratePasswordsRequest`、`ASSavePasswordRequest` 管理密码生成与保存。
  * **凭据迁移与格式规范（Credential Migration）**：
    * 导出与导入管理：`ASCredentialExportManager`、`ASCredentialImportManager`，通过用户活动类型 `ASCredentialExchangeActivity` 与令牌键 `ASCredentialImportToken` 跨应用传递凭据数据，并支持 CXF 定义的 FIDO2 扩展数据结构（`ASImportableCredentialScope`、`ASImportableEditableField`、`ASImportableFIDO2Extensions`、`ASImportableFIDO2HMACCredential`、`ASImportableFIDO2LargeBlob`、`ASImportableExtension`）。
  * **企业单点登录与账户安全升级（SSO & Security Upgrades）**：
    * `Platform Single Sign-on (Platform SSO)`：供身份提供商扩展集成至 macOS 系统登录与企业 SSO（关联配置类 `ASAuthorizationProviderExtensionUserLoginConfiguration` 及加密/签名算法结构体 `ASAuthorizationProviderExtensionEncryptionAlgorithm`、`ASAuthorizationProviderExtensionSigningAlgorithm`）。
    * 账户自动升级扩展：`ASAccountAuthenticationModificationController`、`ASAccountAuthenticationModificationViewController`、`ASAccountAuthenticationModificationExtensionContext`（支持将弱密码自动升级为强密码或迁移至 Sign in with Apple）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Authentication Services | Apple Developer Documentation](https://developer.apple.com/documentation/authenticationservices)
