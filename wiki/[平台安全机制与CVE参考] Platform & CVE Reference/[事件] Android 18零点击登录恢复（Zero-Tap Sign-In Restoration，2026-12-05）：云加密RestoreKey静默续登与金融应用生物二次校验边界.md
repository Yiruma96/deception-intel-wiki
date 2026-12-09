# [事件] Android 18零点击登录恢复（Zero-Tap Sign-In Restoration，2026-12-05）：云加密RestoreKey静默续登与金融应用生物二次校验边界

* **攻击类型**：高危权限诱导与认证会话恢复边界（Zero-Tap Sign-In Restoration 换机静默续登机制与高敏应用二次认证边界）
* **活跃时间与地区**：2026-12 披露（Android 18 官方特性与行为变更文档；策略合规节点涵盖 2026-09-30 前 `Block Store` 历史兼容截止线及 2027-04-01 Google Play 策略强制执行日期） · 全球 · 覆盖所有运行于 Android 18 的应用（`Behavior changes for all apps`，不区分 `targetSdkVersion`），并要求在 Android 9（API level 28）及以上且搭载 Google Play services `24220000` 及以上版本的设备上支持恢复凭据机制
* **涉事软件与样本**：涉事平台与框架组件为 Android 18、Jetpack Credential Manager `RestoreCredentials` API（`androidx.credentials` 1.5.0 及以上）、`CreateRestoreCredentialRequest`、`GetRestoreCredentialOption`、`GetCredentialRequest`、`RestoreCredential`、历史兼容方案 `Block Store`、Play Console 测试配置字段 `TestLoginAccount`；无关联恶意样本、包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：登录态凭据备份与云加密恢复密钥生成

* **行为序列与强迫交互**：
  1. 根据 Android Developers 发布的《New features and behavior changes (Android 18)》规范，支持用户登录的标准 Android 应用须接入 Jetpack Credential Manager `RestoreCredentials` API（`androidx.credentials` 1.5.0+）。
  2. 在用户于原设备完成登录时，应用通过 `CredentialManager` 调用 `CreateRestoreCredentialRequest`，在后台生成并备份云端加密的恢复密钥（cloud-encrypted restore key），用于后续换机或设备恢复（Out-Of-Box Experience）阶段免密续登。
  3. 官方文档注明：2026-09-30 之前已集成 `Block Store` 检索登录令牌的现有应用仍视为合规；直接通过设备主 OS 账号认证的应用则须确保恢复后不出现冗余的欢迎或确认界面阻断自动登录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：新机恢复（Device Restore）与后台静默会话续登

* **行为序列与强迫交互**：
  1. 当用户在新设备（Android 9 / API level 28 及以上，搭载 Google Play services `24220000`+）执行初始化设置与数据恢复后首次启动目标应用时，应用通过 `CredentialManager.create(context)` 构造 `GetRestoreCredentialOption(authenticationJson)` 与 `GetCredentialRequest` 并调用 `credentialManager.getCredential(context, getRequest)`。
  2. 系统在后台静默提取 `RestoreCredential` 并恢复用户活跃会话，全程不弹出冗余的引导页（onboarding screens）或手动登录界面，实现零点击登录恢复（Zero-Tap Sign-In Restoration）。
  3. 规范指出该机制旨在减少用户因忘记密码导致的流失，并通过云加密恢复密钥缓解传统密码钓鱼及账号接管（ATO）风险；但对攻击面而言，一旦标准应用仅依赖静默恢复凭据而缺少端侧二次校验，若主云账号恢复流程或设备迁移环境失陷，可能引发换机恢复态下的无感会话继承风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高敏金融与健康应用的轻量级生物认证二次校验边界

* **行为序列与强迫交互**：
  1. 针对高安全敏感场景，Android 18 官方文档在《What to do to adopt》中明确划出安全边界：对于高安全性金融应用（high-security financial apps）与健康应用（health apps），在通过 `GetRestoreCredentialOption` 静默获取恢复凭据后，应弹出轻量级生物识别认证挑战（prompt for a lightweight biometric challenge），而非完全无交互直接放行敏感业务操作。
  2. 若应用需要配合 FIDO2 服务端验证，则需同步部署符合 FIDO2 规范的服务器端校验（官方评估工作量为中等 `M`，已有 Passkeys 或 `CredentialManager` 基础的应用为小工作量 `< 1 day`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Play 策略合规测试声明与强制执行时间线

* **行为序列与强迫交互**：
  1. 开发者须参照《Implement Restore Credentials》与《Test Restore Credentials in Android Studio》指南完成适配，并在 Google Play Console 中通过 `TestLoginAccount` 声明登录测试配置。
  2. 该项策略自 2027-04-01 起在 Google Play 正式强制执行（Play policy enforcement），且作为 Android 18 `Behavior changes for all apps` 之一，适用于所有运行在 Android 18 上的应用，不受 `targetSdkVersion` 限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征
* 本篇来源为 Android 18 官方特性与行为变更技术文档（非恶意软件逆向报告）。原文披露的 Credential Manager 恢复凭据核心调用逻辑如下：

```kotlin
val credentialManager = CredentialManager.create(context)

// Fetch the options required to get the restore key
val authenticationJson = fetchAuthenticationJson()

// Create the GetRestoreCredentialRequest object
val options = GetRestoreCredentialOption(authenticationJson)
val getRequest = GetCredentialRequest(listOf(options))
val response = credentialManager.getCredential(context, getRequest)

// Type-check and extract the restore credential
val credential = response.credential as RestoreCredential
```

* 关键依赖与合规标识：`androidx.credentials`（`1.5.0+`）、Google Play services（`24220000+`）、`CreateRestoreCredentialRequest`、`GetRestoreCredentialOption`、`RestoreCredential`、`Block Store`（2026-09-30 前历史兼容）、`TestLoginAccount`（2027-04-01 Play 策略生效）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New features and behavior changes (Android 18) - Android Developers](https://developer.android.com/about/versions/18/features-and-changes)
