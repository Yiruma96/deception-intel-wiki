# [事件] Android Credential Manager统一凭据管理与数字身份安全架构（2026-10更新）：跨形态抗钓鱼统一入口与假凭据弹窗识别

* **攻击类型**：认证入口与系统凭据选择器视觉边界规范 / 防范第三方应用仿绘底部凭据选择弹窗实施凭据与数字证件钓鱼
* **活跃时间与地区**：2026-10（官方规范体系持续演进期，替代 Legacy Google Sign-In、One Tap、Smart Lock for Passwords 与 FIDO2 本地接口） · 全球（覆盖手机、Android XR 与 Wear OS 多形态 Android 终端） · 定量指标：官方文档未披露具体发案或感染统计数字。
* **涉事软件与样本**：核心系统与 Jetpack 组件为 `Credential Manager` API、依赖方客户端应用（Relying Party Client App）、依赖方服务端（Relying Party Server）、凭据提供方（Credential Provider，如 `Google Password Manager` / `Android Vault`）、跨设备恢复组件（`Restore Credentials`）以及 `WebView` 与系统 `Autofill` 集成接口；涵盖的凭据与身份载体包括通行密钥（Passkeys）、联合登录（如 `Sign-in with Google`）、传统密码（Passwords）与数字身份凭证（Digital Credentials，含数字驾照、企业 ID 与国民身份证）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：统一认证入口建立与用户交互心智基线

* **行为序列与强迫交互**：
  1. 根据 Android Developers 官方《About Credential Manager》规范，Jetpack `Credential Manager` API 是 Android 应用进行凭据交换的推荐统一入口，用于在单一连续流程中整合通行密钥（Passkeys）、`Sign-in with Google` 等联合登录、传统密码、跨设备凭据恢复（`Restore Credentials`）以及数字身份凭证（数字驾照、企业 ID、国民身份证及手机号核验场景）。
  2. 该接口全面兼容 `WebView`、系统自动填充（`Autofill`）以及 `Google Password Manager` 等凭据提供方，并横跨移动端、Android XR 与 Wear OS 等多类设备形态运行，同时取代旧版 `Google Sign-In`、`One Tap`、`Smart Lock for Passwords` 与本地 `FIDO2` API。
  3. 在正常登录流程中，系统会直接在宿主应用上下文内联弹出标准化底部卡片（Bottom Sheet UI），让用户在熟悉、一致的界面中完成注册或登录，从而降低对钓鱼攻击（如明文密码输入与域名混淆）的暴露面。
* **真实诱骗原话 / 界面文案**：原文未披露具体涉诈诱骗话术（权威信源为 Android 官方认证与身份架构规范文档；图 1 展示的合法系统内置底部卡片标题为 `Choose an account for Shrine`，条目包含 `Passkey • Google Password Manager`、`Sign in with Google`、`Password • Android Vault` 及底部 `Sign-in options`）。

![阶段 1 实景（报告原图）：Android Credential Manager 官方内置统一底部凭据选择界面（Figure 1），整合 Passkey、Sign in with Google 与传统密码条目](../assets/report_screenshots/p1_perm/developer-android-com-60b6b202f7_cf7613f5.png)

#### 阶段 2：第三方仿绘与覆盖层钓鱼诱导风险面分析

* **行为序列与强迫交互**：
  1. 由于 Credential Manager 提供的底部选择卡片是内联（Inline）呈现在宿主应用内容之上的，且已成为用户高度信任的统一认证与数字证件交换入口，攻击面随之转向“视觉仿冒”：恶意应用或内嵌恶意 Web 内容若脱离系统托管流程，通过自绘同款底部卡片样式诱使用户误以为处于系统认证弹窗中。
  2. 相比通行密钥（Passkeys）天然具备的抗钓鱼能力，传统密码及数字身份字段一旦被诱导在非 Credential Manager 托管的伪造界面中输入或提交，依赖方（Relying Party）客户端与服务端之间的密码学校验保护即被绕过。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端侧认证组件与合法边界核验基线

* **行为序列与强迫交互**：
  1. 官方规范明确界定了完整认证链路的三大核心角色：依赖方客户端应用（Relying party client app）、依赖方服务端（Relying party server）以及集中管理并安全存储凭据的凭据提供方（Credential provider，在 FIDO 文档中称为 credential managers，如 `Google Password Manager`）。
  2. 在数字证件（Digital driver's licenses、Corporate IDs、National ID cards）与跨设备恢复等高敏场景下，端侧安全检测应将“是否由系统 Credential Manager 及合法注册的凭据提供方承载底部选择交互”作为区分正规认证入口与第三方自绘假凭据弹窗的核心判据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [About Credential Manager | Identity - Android Developers](https://developer.android.com/identity/credential-manager)
