# [事件] Android反欺诈生物认证规范（BiometricPrompt显式确认，2026-12更新）：阻断无障碍自动化转账与强生物验证防线

* **攻击类型**：高危权限诱导与账户接管防御 / 锁屏后盗用、钓鱼应用窃密及生物认证回退绕过（针对银行与高敏应用交易环节）
* **活跃时间与地区**：2026-12 文档更新（适用 Android 4.4 / API 19 至最新 Android 版本；Passkeys 支持 Android 9 / API 28+；`invalidatedByBiometricEnrollment` 支持 Android 7.0 / API 24+） · 全球 · 原文未披露具体发案数或涉案金额，重点覆盖金融、银行、邮箱及高敏感信息类 Android 应用
* **涉事软件与样本**：涉及 Android 系统认证组件与开发者集成库 `androidx.biometric`（`BiometricPrompt`、`BiometricManager.Authenticators`、`CryptoObject`）、Credential Manager Jetpack 库（Passkeys / 密码 / Sign in with Google）、`AndroidKeyStore`（`KeyGenParameterSpec`）、`KeyguardManager.isDeviceSecure()`、Google Password Manager、Google Play Integrity API 与 SMS Retriever API；涉及高危权限 `RECEIVE_SMS`、`READ_SMS`（官方建议借 SMS Retriever API 替代以避免申请）；本篇为 Android Developers 官方安全规范与身份认证实施指南，无关联恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备未锁状态盗抢、恶意应用钓鱼或传统短信/密码模型暴露

* **行为序列与强迫交互**：
  1. 攻击者通过用户设备上已安装的不良应用尝试对用户实施钓鱼（phishing），或在手机失窃且处于已解锁状态时（phone theft targeting unlocked devices）直接接触受害者已登录的银行、现金支付或邮件类高敏应用。
  2. 若目标应用长期依赖传统密码模型或仅使用短信验证码（SMS OTP）作为唯一认证因子，或未设置合理的认证超时窗口（例如 15 分钟），已窃取密码、拦截/读取短信或拿到已解锁设备的攻击者即可在无额外本地核验的情况下直接进入应用。
  3. 当设备或应用未采用强生物认证及密码学密钥绑定时，攻击者还可利用“肩窥”（shoulder-surfing）获取的锁屏知识因子（LSKF，即 PIN、图案或密码），在生物识别回退路径上尝试冒充设备持有者完成验证。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱导话术或钓鱼界面文案。

#### 阶段 2：高敏资金交易触发 BiometricPrompt 显式确认与硬件密码学边界阻断

* **行为序列与强迫交互**：
  1. 当受害者或攻击者在金融/银行应用中发起资金转账（money transfers）或大额支付等高敏操作时，依照 Android 官方反欺诈规范，应用在交易前强制拉起系统级 `BiometricPrompt` 生物认证对话框，且默认开启显式用户确认动作（Explicit user action，即不将 `setConfirmationRequired()` 设为 `false`，要求用户在生物特征识别通过后还需主动点击确认按钮）。
  2. 官方同时建议面向银行和金融交易强制请求 `Class 3` 强生物认证（`BIOMETRIC_STRONG`）并绑定 `BiometricPrompt.CryptoObject`（支持 `Signature`、`Cipher`、`Mac`、`KeyAgreement`）以及 `AndroidKeyStore` 密钥。若配置为单次授权密钥（auth-per-use keys，`setUserAuthenticationParameters(0, ...)`），每次访问受保护密钥均须重新完成强生物或设备凭据验证；且当 `setInvalidatedByBiometricEnrollment(true)` 启用（Android 7.0+ 默认开启）时，一旦设备上新录入了指纹等生物凭据，旧密钥即自动作废，防止攻击者解锁设备后新增自身生物特征来解锁密钥。
  3. 由于缺乏设备机主本人的生物特征，仅掌握或未掌握 LSKF 的失窃设备窃贼均无法直接通过 `BiometricPrompt` 验证；同时，在仅允许 `BIOMETRIC_STRONG` 且禁用设备凭据回退（不设置 `DEVICE_CREDENTIAL`）的高敏配置下，攻击者无法利用肩窥所得 PIN 码替代生物认证完成交易。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗原话。

#### 阶段 3：转向 PIN 回退、OTP 手工输入或设备内账户重置通道绕过

* **行为序列与强迫交互**：
  1. 在生物认证界面受阻后，攻击者可能尝试两条绕过路径：其一，利用部分应用配置了回退至锁屏凭据（`BIOMETRIC_STRONG | DEVICE_CREDENTIAL`）的机制，通过此前肩窥获取的 PIN、图案或密码完成认证。
  2. 其二，攻击者转而触发应用的“账户重置（account reset）”流程，试图利用在已解锁设备上可直接读取的信息（例如设备本地邮箱或短信 OTP 重置链接）接管账户，从而绕开应用原有的生物认证防线。
  3. 若应用集成了 `SMS Retriever API` 且正常自动读取失败、转而需要用户手工输入 OTP 时，官方明确指出这可能意味着用户正在遭遇欺诈风险警告信号（warning sign that the user may be experiencing fraud）；此外，单纯依赖 SMS 仍无法防范已解锁设备的本地访问攻击或 SIM 卡克隆（SIM cloning）攻击。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗原话。

#### 阶段 4：系统级多因素重置、Passkeys 抗钓鱼与认证超时收口

* **行为序列与强迫交互**：
  1. 针对上述绕过企图，官方要求高敏应用取消生物认证向 PIN 码的回退路径：当生物认证重试次数耗尽后，仅允许用户等待、使用账户密码重新登录，或进入不单纯依赖设备本机可达信息（如短信 OTP / 本机邮件）的多因素重置流程（叠加人脸识别、安全问题、母亲姓氏/出生地/最爱歌曲等知识因子或身份证件核验）。
  2. 在登录态层面，通过 `Credential Manager` 接入 Passkeys（密钥仅驻留或同步于受保护凭据管理器、仅在已注册的应用与网站上生效，配合 Digital Asset Links 校验），从密码学机制上免疫钓鱼界面与短信拦截；并在失窃场景下支持从另一台设备远程登出 Google Account 使失窃手机上的 Google Password Manager 及通行密钥失效，同时叠加定期超时（如 15 分钟）强制重认证以压缩已解锁设备被盗用窗口。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗原话。

---

### 真实样本静态逆向与代码对抗特征

*注：本篇信源为 Android Developers 官方安全规范，以下保留文档披露的核心防护配置代码与 API 约束。*

* **显式确认 `BiometricPrompt` 交易弹窗与禁止被动跳过确认配置（Kotlin）**：
  ```kotlin
  // 默认需用户在生物特征通过后执行显式确认动作（如点击按钮），用于高风险转账/支付场景
  promptInfo = BiometricPrompt.PromptInfo.Builder()
      .setTitle("Biometric login for my app")
      .setSubtitle("Log in using your biometric credential")
      .setNegativeButtonText("Use account password")
      .build()
  ```
  * 若调用 `.setConfirmationRequired(false)`，仅作为向系统提示“低风险被动模态（如人脸/虹膜）无需二次点按确认”，若用户已在系统设置中更改生物认证确认偏好，系统仍可忽略该提示。
* **禁用 LSKF 回退 vs 允许回退约束**：
  * 使用 `BiometricManager.Authenticators.BIOMETRIC_STRONG` 并配合 `setNegativeButtonText(...)` 时，不可同时传入 `DEVICE_CREDENTIAL`，从而阻断肩窥 PIN 码回退绕过。
  * 在 Android 10（API 29）及更低版本上不支持 `DEVICE_CREDENTIAL` 及 `BIOMETRIC_STRONG | DEVICE_CREDENTIAL` 组合，需改用 `KeyguardManager.isDeviceSecure()` 检测锁屏安全状态；旧接口 `createConfirmDeviceCredentialIntent()`（API 29 废弃）与 `setDeviceCredentialAllowed()`（Biometric 1.1.0 废弃）已被 `setAllowedAuthenticators()` 取代。
* **Class 3 强生物认证绑定 `AndroidKeyStore` 与新生物特征录入作废机制（Kotlin）**：
  ```kotlin
  generateSecretKey(KeyGenParameterSpec.Builder(
          KEY_NAME,
          KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT)
          .setBlockModes(KeyProperties.BLOCK_MODE_CBC)
          .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_PKCS7)
          .setUserAuthenticationRequired(true)
          // 在 Android 7.0 (API 24)+ 上，若用户新录入生物凭据（如新指纹），密钥自动失效（默认为 true）
          .setInvalidatedByBiometricEnrollment(true)
          .build())
  ```
  * 结合 `CryptoObject` 启动认证：
  ```kotlin
  val cipher = getCipher()
  val secretKey = getSecretKey()
  cipher.init(Cipher.ENCRYPT_MODE, secretKey)
  biometricPrompt.authenticate(promptInfo, BiometricPrompt.CryptoObject(cipher))
  ```
* **单次操作强制重新认证密钥（Auth-per-use keys，适用于大额支付等高敏动作，Kotlin）**：
  ```kotlin
  val authPerOpKeyGenParameterSpec =
      KeyGenParameterSpec.Builder("myKeystoreAlias", key-purpose)
          .setUserAuthenticationParameters(0 /* duration */,
              KeyProperties.AUTH_BIOMETRIC_STRONG or
              KeyProperties.AUTH_DEVICE_CREDENTIAL)
          .build()
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Secure user authentication | Fraud prevention - Android Developers](https://developer.android.com/security/fraud-prevention/authentication)
  * [Show a biometric authentication dialog | Identity - Android Developers](https://developer.android.com/identity/sign-in/biometric-auth)
