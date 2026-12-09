# [事件] Android android.hardware.biometrics生物认证API规范（2026-08更新）：系统级弹窗隔离与FallbackOption防降级钓鱼边界

* **攻击类型**：高危权限诱导 · 生物认证界面伪造与凭据降级钓鱼边界（非系统托管生物弹窗仿冒及诱骗明文密码输入）
* **活跃时间与地区**：2026-08（旧档案记录为 2026-08-28 更新；公开 API 规范页面未标注具体发案时间与地区） · 全球（Android 生态） · 原文为官方 API 参考文档，未披露感染量或涉案金额
* **涉事软件与样本**：Android `android.hardware.biometrics` 系统生物认证包接口（含 `BiometricPrompt`、`BiometricPrompt.Builder`、`BiometricPrompt.CryptoObject`、`BiometricPrompt.AuthenticationCallback`、`BiometricPrompt.AuthenticationResult`、`EmbeddedBiometricPrompt`、`EmbeddedBiometricPrompt.Builder`、`BiometricManager`、`BiometricManager.Authenticators`、`FallbackOption`、`PromptContentView`、`PromptContentItemBulletedText`、`PromptContentItemPlainText`、`PromptVerticalListContentView`、`PromptContentViewWithMoreOptionsButton` 等）；无特定恶意样本包名、域名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高敏业务场景触发认证交互

* **行为序列与强迫交互**：
  1. 在金融支付或敏感操作场景中，正规应用通过 `BiometricPrompt` 或 `EmbeddedBiometricPrompt` 向系统请求认证，由系统统一托管绘制生物识别对话框，并可借助 `PromptContentView` 与 `PromptContentItemBulletedText` 等模板向用户展示结构化待确认信息。
  2. 具备界面覆盖或前置劫持能力的恶意应用则会在用户打开敏感页面时同步窥伺交互时机，企图以自绘窗口替代或遮挡正规认证流程（基于 API 系统边界及旧档案攻防场景分析）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统弹窗隔离与硬件密钥绑定对抗

* **行为序列与强迫交互**：
  1. 系统托管的 `BiometricPrompt` 将认证弹窗绘制权严格隔离在系统进程侧，并通过 `BiometricPrompt.CryptoObject` 将生物认证结果与底层密码学操作绑定，仅在认证成功后通过 `AuthenticationCallback` 返回 `AuthenticationResult`。
  2. 恶意应用无法在系统认证弹窗之外伪造通过硬件密钥校验的 `CryptoObject` 签名结果，因此转向在应用层自绘仿冒生物识别界面或干扰正常弹窗展示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用回退机制诱导认证降级钓鱼

* **行为序列与强迫交互**：
  1. 在规范实现中，生物认证失败或不可用时的替代方式通过 `FallbackOption` 在系统托管弹窗内受控呈现。
  2. 攻击者则试图利用伪造的认证失败提示或自定义覆盖窗口制造交互受阻假象，诱导用户跳过生物识别并降级至在仿冒输入框中填写明文 PIN 码或支付密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：明文凭据窃取风险

* **行为序列与强迫交互**：
  1. 若用户未能识别非系统托管的伪造认证窗或异常降级引导，直接在第三方窗口输入静态密码或口令，将导致明文凭据外泄，进而引发账户或资金安全风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [android.hardware.biometrics | API reference - Android Developers](https://developer.android.com/reference/android/hardware/biometrics/package-summary)
