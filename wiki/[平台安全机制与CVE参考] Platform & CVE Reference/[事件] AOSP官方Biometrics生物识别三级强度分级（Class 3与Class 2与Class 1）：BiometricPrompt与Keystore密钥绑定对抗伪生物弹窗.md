# [事件] AOSP官方Biometrics生物识别三级强度分级（Class 3与Class 2与Class 1）：BiometricPrompt与Keystore密钥绑定对抗伪生物弹窗

* **攻击类型**：生物识别降级诱骗与仿冒系统 `BiometricPrompt` 弹窗钓鱼（在支付/钱包/企业应用验证瞬间抢先绘制伪造指纹/人脸识别卡片，制造“生物校验失败/策略更新”假象诱导输入明文 PIN/主密码或授予无障碍/设备管理器权限）
* **活跃时间与地区**：2018 年（Android 9 引入 `BiometricPrompt` 并弃用 `FingerprintManager`）至 2026 年 12 月持续更新（AOSP 2026 年 12 月 1 日文档更新） · 全球 Android 生态 · 涵盖 Android 9–12+ 生物识别三级强度分级（`BIOMETRIC_STRONG` Class 3、`BIOMETRIC_WEAK` Class 2、`BIOMETRIC_CONVENIENCE` Class 1）、`DEVICE_CREDENTIAL` 及 `BiometricManager.Strings` 规范体系
* **涉事软件与样本**：Android 生物识别框架与硬件抽象层（`BiometricPrompt`、`BiometricManager`、`BiometricManager.Authenticators`、`BiometricManager.Strings`、`ACTION_BIOMETRIC_ENROLL`、`AuthenticationResult#getAuthenticationType()`、`AuthService`、`BiometricService`、`FingerprintService`、`KeyStore`/`KeyMaster`、`hw_auth_token`、UDFPS 屏下指纹、CTS 测试 `BiometricPromptBoundKeysTest` / `CtsBiometricsTestCases` 及 VTS `fingerprint@2.1`/`2.2`、`face1.0`）；本文档为 AOSP 官方生物识别安全规范基线，未挂载单一在野恶意样本或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：抢占高敏认证场景入口并自绘仿冒 `BiometricPrompt` 弹窗

* **行为序列与强迫交互**：
  1. 在 Android 分级认证模型中，知识因子（PIN、图案、密码）属于主认证（Primary Authentication），生物识别属于兼顾便利与安全的次级认证（Secondary Tier）。
  2. 恶意应用利用用户日常依赖“刷指纹/刷脸”快捷登录或确认支付的操作惯性，监听受害者启动高频支付、数字钱包或企业办公应用的瞬间。
  3. 恶意应用通过普通应用层弹窗或覆盖视图抢先绘制外观高度逼近系统原生 `BiometricPrompt` 底部卡片的假指纹/人脸识别弹窗，掩盖其并非系统受托界面（System UI）的事实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪造生物校验失败与“策略更新/安全修复”降级借口

* **行为序列与强迫交互**：
  1. 当受害者按习惯将手指贴近指纹区或注视屏幕尝试验证时，伪造弹窗忽略或阻断真实生物采集，故意立刻向界面返回“生物识别验证失败”或“设备安全策略已更新，生物特征需重新校验”的错误提示。
  2. 假弹窗随即将界面主操作按钮引导至两条高危路径之一：一是直接切换为明文密码/锁屏 PIN 框（利用“改用密码验证”骗取高安全等级的主认证凭据）；二是诱导受害者点击“生物识别安全修复”，跳转系统设置激活无障碍服务或设备管理器权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * （结合既有档案所述生物降级诱骗模式）伪造底部弹窗向用户展示“生物识别传感器校验失败（错误码：设备安全策略已更新）”提示，随即呈现高对比度引导按钮，诱使其“改用主密码/锁屏 PIN 验证”或“前往设置开启安全辅助服务以重新绑定生物特征”。

#### 阶段 3：AOSP 三级强度分级、系统原生 `BiometricPrompt` 与 TEE 硬件路径边界

* **行为序列与强迫交互**：
  1. 依据 AOSP 官方《Biometrics》规范及 Android CDD，系统严格按伪造接受率（SAR/IAR）与误识率将生物识别传感器划分为三级，并强制限定各自可集成的系统边界（见下表）：

| 认证器等级 | 锁屏解锁 | `BiometricPrompt` 集成 | Keystore（基于时间的密钥） | Keystore（基于单次操作的密钥） |
| :--- | :---: | :---: | :---: | :---: |
| **`BIOMETRIC_STRONG`（Class 3，原 Strong）** | 支持（Yes） | 支持（Yes） | 支持（Yes） | 支持（Yes） |
| **`BIOMETRIC_WEAK`（Class 2，原 Weak）** | 支持（Yes） | 支持（Yes） | 禁止（No） | 禁止（No） |
| **`BIOMETRIC_CONVENIENCE`（Class 1，原 Convenience）** | 支持（Yes） | 禁止（No） | 禁止（No） | 禁止（No） |
| **`DEVICE_CREDENTIAL`（锁屏凭据）** | 支持（Yes） | 支持（Yes） | 支持（Yes） | 支持（Yes） |

  2. **系统级架构与硬件隔离（见下方官方架构图）**：
     * 自 Android 9 起，应用必须通过 `androidx.biometric.BiometricPrompt` 调用由 System UI 托管的原生 `BiometricPrompt UI`（`FingerprintManager` 已弃用），经 `Binder` 通信至 System Server 层的 `AuthService`、`BiometricService` 与 `FingerprintService`，再经 `HWBinder` 调用厂商 HAL 及 TEE/SE 隔离环境内的 `<Biometric> vendor TEE/SE library`。
     * **HAL 与防重放要求**：针对 Class 3 与 Class 2 生物识别，采集、注册与比对必须完全发生在 TEE 或 Secure Element（SE）安全隔离环境中，SPI/I2C 等硬件通信通道须配置显式 SELinux 策略限制仅安全环境可访问；生物模板必须使用仅 TEE 可知的设备专属密钥加密存储，并以私钥结合绝对文件系统路径、组及生物 ID 进行 AES 签名以防止跨设备或跨用户重放攻击；若因空间限制存储于 TEE 外部，须通过 HIDL 方法 `setActiveUser()` 管理路径并由 `LockSettingsService.removeBiometricsForUser()` 在删号或擦除时彻底清理。
     * **硬件密钥授权绑定**：仅 Class 3（`BIOMETRIC_STRONG`）可与 `KeyStore`/`KeyMaster` 联动，通过 TEE/SE 共享私钥签发 `hw_auth_token`，授权时间窗口密钥或单次操作密钥（Android 11 新增 `auth-per-use` 支持）；若厂商定制允许用户覆盖默认的 Class 3 选择低等级生物识别，系统必须明确警示风险（官方示例提示：`"A photo of you may unlock your device"`）。
  3. **版本演进与上下文标准化提示（Android 10–12）**：
     * Android 10 引入 `BiometricManager` 查询可用性并支持人脸+指纹；Android 11 引入 `BiometricManager.Authenticators` 常量、`ACTION_BIOMETRIC_ENROLL` 注册引导及 `AuthenticationResult#getAuthenticationType()`（可区分本次认证究竟来自生物特征还是设备凭据）。
     * Android 12 支持屏下指纹（UDFPS）并新增 `BiometricManager.Strings` API（包含 `getButtonLabel()`、`getPromptMessage()`、`getSettingName()`），依据当前设备已注册与策略允许的认证器生成本地化规范文案（例如仅 Class 3 指纹时分别返回 `"Use fingerprint"` / `"Use your fingerprint to continue"` / `"Use fingerprint"`；Class 2 人脸已注册时返回 `"Use face"` / `"Use your face to continue"` / `"Use face or fingerprint"`；支持 `DEVICE_CREDENTIAL` PIN 时返回 `"Use PIN"` / `"Enter your PIN to continue"` / `"Use screen lock"` 等），确保真实系统弹窗具备一致且可验证的语义边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体话术（注：上述 `"Use fingerprint"`、`"A photo of you may unlock your device"` 等均为 AOSP 官方系统接口示例文案，非施害方话术）。

![阶段 3 实景（报告原图）：AOSP 官方 BiometricPrompt 系统级生物识别架构图（应用层 API、System UI、System Server 与 TEE/SE 硬件安全路径隔离）](../assets/report_screenshots/p1_perm/source-android-com-a6e760a648_3c161c06.png)

#### 阶段 4：明文凭据窃取或权限提权后的设备控制权失守

* **行为序列与强迫交互**：
  1. 若受害者在假弹窗误导下将原本仅需本地生物校验的操作“降级”并输入了主密码或锁屏 PIN，攻击者即可直接获取最高安全等级的 Knowledge-factor 主认证凭据。
  2. 若受害者顺着假弹窗“修复生物特征”的引导跳转至系统设置并开启了无障碍服务或激活了设备管理器，恶意软件随之获得后台静默操作与防卸载能力，导致密钥授权体系与终端控制权双双失守。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Biometrics | Android Open Source Project](https://source.android.com/docs/security/features/biometric)
