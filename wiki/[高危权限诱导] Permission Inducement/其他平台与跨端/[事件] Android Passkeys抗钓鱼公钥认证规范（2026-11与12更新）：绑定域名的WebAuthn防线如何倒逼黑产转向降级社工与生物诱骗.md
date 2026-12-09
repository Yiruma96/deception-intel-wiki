# [事件] Android Passkeys抗钓鱼公钥认证规范（2026-11与12更新）：绑定域名的WebAuthn防线如何倒逼黑产转向降级社工与生物诱骗

* **攻击类型**：抗钓鱼认证边界对抗与社工绕过（基于 WebAuthn / Android `Credential Manager API` 的域名绑定公钥防线阻断传统密码与覆盖层钓鱼后，黑产转向认证降级诱导与跨设备扫码生物确认诈骗）
* **活跃时间与地区**：2026-11-18 与 2026-12-01（Android Developers 官方 Passkeys 规范指南更新节点） · 全球适用 Android 9（API Level 28）及以上设备，并覆盖 Windows、macOS、iOS、Wear OS、Android XR 及 Chrome、Microsoft Edge、Safari 等跨平台环境
* **涉事软件与样本**：Android 官方 `Credential Manager API`（`GetPublicKeyCredentialOption`、`GetPasswordOption`、`GetCredentialRequest`、`prepareGetCredential()`、`getCredential()`、`PublicKeyCredential`、`PasswordCredential`、`CustomCredential`）；凭据提供方（如 `Google Password Manager`）；依赖方服务端挑战与公钥验签机制（`rpId`、`challenge`、`clientDataJSON`、`authenticatorData`、`signature`、`userHandle`）；无已挂载本地样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标服务部署域名绑定 Passkeys 防线，传统密码钓鱼失效

* **行为序列与强迫交互**：
  1. 目标银行或主流平台依据 Android Developers 规范（兼容 Android 9 / API 28 及以上）接入 `Credential Manager API` 与 WebAuthn 公钥认证体系：注册阶段由应用向服务端请求创建选项，在设备端凭据提供方（如 Google Password Manager）内安全生成并保存私钥，服务端仅存储公钥；登录阶段服务端下发唯一 `challenge` 及 `rpId`（绑定真实应用服务端域名）。
  2. 系统级 `GetCredentialRequest` 默认自动绑定调用方应用的真实 `origin`（普通 Android 应用须将其留空，仅浏览器等特权应用可显式指定），且 Passkeys 支持跨设备同步与 `Restore Credentials` 无缝迁移。
  3. 当用户通过指纹、人脸、PIN、图案或锁屏密码解锁并授权使用 Passkey 时，设备端私钥仅对绑定真实域名的挑战签名生成断言，导致传统仿冒登录页、覆盖层（Overlay）密码窃取及反向代理中间件难以直接截获可异地复用的明文凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Android Passkeys 公私钥分离架构与挑战-签名认证机制示意（服务端存公钥、设备端存私钥）](../../assets/report_screenshots/p1_perm/developer-android-com-83792cd23a_86673068.png)

#### 阶段 2：黑产调整剧本，发起认证降级诱导或跨设备扫码绑定诱骗

* **行为序列与强迫交互**：
  1. 面对目标账户默认启用 Passkeys 导致常规钓鱼页面无法获取有效凭据的局面，攻击者将攻击重心从“直接骗取口令”转移至外围社工与带外话术协同。
  2. **路径 A（认证降级社工）**：攻击者在仿冒网页或假冒客服通话中制造认证故障借口，引导受害者放弃 Passkey 登录流程，转而点击降级回传统密码与短信验证码认证（对应应用中同时保留 `GetPasswordOption` 与 `GetPublicKeyCredentialOption` 的兼容窗口）。
  3. **路径 B（跨设备扫码生物确认诱骗）**：攻击者在己方受控终端打开目标平台真实登录页并触发跨设备混合（Hybrid）Passkey 登录二维码，随后在聊天或客服通话中诱骗受害者使用随身已存储私钥的手机扫码，并诱导其亲手按压指纹或刷脸完成确认。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在仿冒网页或假冒客服通话中诱导受害者选择“无法使用通行密钥/改用短信与密码登录”或“换用密码与短信验证码登录”以实施认证降级。
> * 诱骗受害者用手机扫描攻击者生成的跨设备 Passkey 认证二维码，并引导其亲手按压指纹完成确认。

#### 阶段 3：受害者在端侧交互中配合降级输入或完成生物解锁签名

* **行为序列与强迫交互**：
  1. 在**认证降级**场景下，受害者主动跳过或关闭通行密钥流程（触发或绕过原 `getCredential()` 中的 `PublicKeyCredential` 路径，如模拟 `NoCredentialException` 后引导手工输入），将账户密码及短信验证码直接输入攻击者控制的钓鱼页面。
  2. 在**跨设备扫码**场景下，受害者通过手机扫码唤醒系统级 Passkey 授权框后，使用本地生物特征（指纹或人脸）或锁屏凭证完成解锁同意，触发设备凭据提供方使用本地私钥对攻击者登录会话发起的 `challenge` 执行签名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：攻击者回传断言或降级凭据完成账户会话接管

* **行为序列与强迫交互**：
  1. 若受害者配合完成跨设备扫码与指纹确认，攻击者控制的登录会话即刻收到包含有效签名的 `PublicKeyCredential` 断言响应，目标平台服务端核验 `challenge` 与公钥签名一致后直接放行登录，攻击者无需窃取私钥即可完成账户接管。
  2. 若受害者被诱导完成密码与短信降级，攻击者则直接利用截获的静态口令与一次性验证码接管账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **服务端挑战与域名绑定请求选项**（来自 Android Developers 官方《Sign in with a passkey》规范）：应用须先从认证服务端获取绑定 `rpId`（应用服务器域名）与唯一 `challenge` 的请求 JSON，并封装为 `GetPublicKeyCredentialOption`：

```json
{
  "challenge": "<your app challenge>",
  "allowCredentials": [],
  "rpId": "<your app server domain>"
}
```

* **客户端 `Credential Manager` 并行凭据请求与混用降级面**：官方示例常同时构造 `GetPasswordOption()` 与 `GetPublicKeyCredentialOption(requestJson)` 并通过 `GetCredentialRequest` 提交（支持配置 `preferImmediatelyAvailableCredentials` 控制是否允许跨设备混合凭据，Android 14+ 可先调用 `prepareGetCredential()` 缓存账号选择器以降低延迟；且普通应用应保持 `origin` 为 `null` 由系统自动注入）：

```kotlin
val getPasswordOption = GetPasswordOption()
val getPublicKeyCredentialOption = GetPublicKeyCredentialOption(
    requestJson = requestJson
)

val credentialRequest = GetCredentialRequest(
    listOf(getPasswordOption, getPublicKeyCredentialOption),
    preferImmediatelyAvailableCredentials = preferImmediatelyAvailableCredentials
)

// 使用前台 Activity 的 MutableContextWrapper 调用 getCredential()
val context = MutableContextWrapper(activityContext)
result = credentialManager.getCredential(
    context = context,
    request = credentialRequest
)
```

* **`PublicKeyCredential` 签名断言返回结构**：用户通过设备锁屏或生物识别同意后，客户端返回 `PublicKeyCredential.authenticationResponseJson`（包含 `clientDataJSON`、`authenticatorData`、`signature` 与 `userHandle`）交由服务端验签；若用户无可用凭据或拒绝授权则抛出 `NoCredentialException` / `GetCredentialException`：

```json
{
  "id": "<credential ID>",
  "type": "public-key",
  "rawId": "<raw credential ID>",
  "response": {
    "clientDataJSON": "<signed client data containing challenge>",
    "authenticatorData": "<authenticator metadata>",
    "signature": "<digital signature to be verified>",
    "userHandle": "<user ID from credential registration>"
  }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [About passkeys | Identity - Android Developers](https://developer.android.com/identity/passkeys)
  * [Sign in with a passkey | Identity - Android Developers](https://developer.android.com/identity/passkeys/sign-in-with-passkeys)
