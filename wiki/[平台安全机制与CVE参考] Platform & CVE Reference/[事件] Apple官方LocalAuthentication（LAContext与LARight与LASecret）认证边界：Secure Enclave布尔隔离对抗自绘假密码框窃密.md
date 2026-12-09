# [事件] Apple官方LocalAuthentication（LAContext与LARight与LASecret）认证边界：Secure Enclave布尔隔离对抗自绘假密码框窃密

* **攻击类型**：高危权限诱导 / 假冒系统本地认证界面窃取明文登录密码（绕过 `LocalAuthentication` 框架，利用 `osascript` 对话框或 AppKit 自绘模态窗实施凭据钓鱼）
* **活跃时间与地区**：2026-12（档案更新）· 全球 · `LocalAuthentication` 框架覆盖 iOS 8.0+、iPadOS 8.0+、Mac Catalyst 13.0+、macOS 10.10+、visionOS 1.0+ 与 watchOS 9.0+（原文未披露具体在野感染量或涉案金额）
* **涉事软件与样本**：
  * 官方认证规范框架：`LocalAuthentication`（核心接口类：`LAContext`、`LARight`、`LARightStore`、`LAPersistedRight`、`LASecret`、`LAAuthenticationRequirement`、`LABiometryFallbackRequirement`、`LocalAuthenticationView`、`LAPublicKey`、`LAPrivateKey`、`LAEnvironment`、`LADomainState`、`LAError`）
  * 关联在野恶意家族：Atomic Stealer（AMOS）、Banshee、Poseidon 等 macOS 信息窃密木马
  * 恶意伪装载体与系统工具滥用：假 DMG 安装器、伪装为系统更新或办公软件的 macOS 恶意二进制、`osascript`（`display dialog ... with hidden answer`）、AppKit 自绘仿系统模态密码框、`dscl /Local/Default -authonly`
  * 样本哈希与域名：原文未披露具体涉案样本 SHA-256 哈希、签名 TeamID 或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装软件投递与运行初始化

* **行为序列与强迫交互**：
  1. 攻击者将 Atomic Stealer（AMOS）、Banshee、Poseidon 等 macOS 信息窃密木马封装为假 DMG 安装器，或伪装为系统更新、办公软件的可执行程序投递给受害者。
  2. 受害者运行该恶意程序后，木马需要获取用户的 macOS 明文登录密码，以便后续执行系统校验并离线解密浏览器凭证与系统钥匙串数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：绕过安全隔区认证边界与弹出仿系统假密码框

* **行为序列与强迫交互**：
  1. 依据 Apple Developer 官方《LocalAuthentication》规范，macOS 上正规的本地身份认证由 `LAContext`、`LARight` 与 `LASecret` 等接口交由操作系统与硬件级安全处理器 Secure Enclave 共同完成：调用方应用仅能声明认证策略（Policy）与向用户解释认证目的的提示文案（`localizedReason`），不能接触任何指纹图像等底层生物特征数据或用户输入的明文系统密码，最终仅收到表示验证成功与否的布尔结果或解锁受保护的 `LASecret`。
  2. 由于通过 `LocalAuthentication` 框架无法获取明文口令，在野窃密木马必然绕开该官方认证接口，转而调用 `osascript display dialog ... with hidden answer` 搭配系统图标，或利用 AppKit 自绘仿系统样式的模态对话框，强行向用户索取明文登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿系统鉴权弹窗提示文案：「系统偏好设置/辅助工具需要您的密码以继续」

#### 阶段 3：诱导输入明文口令与本地循环校验真伪

* **行为序列与强迫交互**：
  1. 受害者误以为弹出的密码框属于 macOS 正规 Touch ID / 系统密码校验流程，在虚假输入框中键入个人明文登录密码。
  2. 恶意程序捕获输入内容后，立即调用 `dscl /Local/Default -authonly` 对所获密码进行本地身份校验；若校验未通过，则继续循环弹窗诱骗用户重新输入，直至成功拿获正确的系统明文登录密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：钥匙串、浏览器凭证与加密钱包数据窃取回传

* **行为序列与强迫交互**：
  1. 确认获取到真实明文系统登录密码后，窃密木马利用该密码导出并解密 macOS 登录钥匙串（Keychain）、Chrome 等浏览器保存的 Cookie 与凭证，以及桌面加密货币钱包文件。
  2. 木马将上述敏感凭证与资产文件打包并回传至攻击者控制的 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **官方 `LocalAuthentication` 硬件隔离接口与数据边界**：
  * 核心访问控制与策略评估类：`LAContext`（评估认证策略与访问控制）、`LARight`（门控资源或操作的分组认证需求集，配合状态枚举 `LARight.State`）、`LAAuthenticationRequirement` 与 `LABiometryFallbackRequirement`（主认证与生物识别不可用时的回退条件）、`LocalAuthenticationView`（SwiftUI 标准认证视图）。
  * 密钥与受保护数据持久层：`LARightStore`、`LAPersistedRight`、`LASecret`（受持久化权限保护的数据容器）、`LAPublicKey` / `LAPrivateKey`（非对称密钥对）以及操作常量（`kLAAccessControlOperationCreateItem`、`kLAAccessControlOperationCreateKey`、`kLAAccessControlOperationUseItem`、`kLAAccessControlOperationUseKeyDecrypt`、`kLAAccessControlOperationUseKeyKeyExchange`、`kLAAccessControlOperationUseKeySign`）与伴随设备策略常量（`kLAPolicyDeviceOwnerAuthenticationWithBiometricsOrCompanion`、`kLAPolicyDeviceOwnerAuthenticationWithCompanion`）。
  * 架构边界：Secure Enclave 独立于操作系统运行并保管底层生物特征与凭据数据，用户空间应用仅可向系统传入策略和提示理由，最终只获得布尔认证结果，完全隔离明文口令。
* **窃密木马绕过与口令验证特征**：
  * 提示弹窗原语：`osascript` 执行 `display dialog ... with hidden answer` 或自绘 AppKit 模态窗口仿冒系统鉴权图标与提示框。
  * 口令试探原语：调用系统目录服务命令行工具 `dscl /Local/Default -authonly` 对捕获的明文密码实施离线/本地真伪循环验证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [LocalAuthentication | Apple Developer Documentation](https://developer.apple.com/documentation/localauthentication)
