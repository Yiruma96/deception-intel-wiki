# [事件] AndroidX Security State与Play Integrity API联合架构（2026-10更新）统一端侧安全补丁水位与硬件完整性核验

* **攻击类型**：端侧防御架构与安全核验规范（针对未修补系统漏洞提权、篡改环境及假冒系统更新诱骗的底层安全水位校验）
* **活跃时间与地区**：2026 年 10 月官方更新（`androidx.security:security-state:1.1.0`） · 全球 Android 生态（完整跨组件及内核 LTS 支持覆盖 Android 11 / API 30 及以上版本，Android 10 仅支持系统与 Mainline 模块补丁水位，Android 9 及以下无系统模块水位）
* **涉事软件与样本**：
  * **核心依赖库**：`androidx.security:security-state:1.1.0` 及其配套提供方库 `AndroidX Security State Provider`，协同 **Google Play Integrity API**。
  * **核心平台组件与数据源**：系统（`COMPONENT_SYSTEM`）、Project Mainline 系统模块化组件（`COMPONENT_SYSTEM_MODULES`）、设备内核（`COMPONENT_KERNEL`）、Google OTA 客户端（GOTA）、OEM OTA 更新提供方及公开 OSV（Open Source Vulnerabilities）漏洞数据库。
  * **权限与安全边界**：读取本地安全补丁水位（DSPL）及通过 IPC 查询可用更新（ASPL）无需敏感权限，仅要求提供方持有特权权限 `READ_PRIVILEGED_PHONE_STATE` 并自动合并 `<queries>`（`androidx.security.state.provider.UPDATE_INFO_SERVICE`）；拉取在线 OSV 报告需 `android.permission.INTERNET`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低补丁水位或遭篡改终端的风险暴露面

* **行为序列与强迫交互**：
  1. 攻击者诱导用户在长期未安装系统安全更新（OTA）、Google Play 系统更新（Project Mainline）或内核修复补丁的 Android 设备，以及已 Root 或被篡改的终端上侧载恶意应用。
  2. 攻击者试图利用目标设备上尚未修补的已知系统框架、近场通信（NFC/蓝牙）或内核漏洞绕过端侧安全边界，或结合伪造“系统/核心组件更新”弹窗欺骗用户放行高危权限。
* **真实诱骗原话 / 界面文案**：原文未披露具体诱骗话术（本篇为 Google 官方端侧安全状态核验架构规范）。

#### 阶段 2：端侧安全补丁水位与更新源异步 IPC 采集

* **行为序列与强迫交互**：
  1. 金融或高敏应用初始化 `SecurityPatchState(context)`，在无网络依赖下同步读取三个维度的本地设备安全补丁水位（Device SPL，DSPL）：系统日期型水位、Mainline 模块发布日期及内核版本号（如 `5.15.148`）。
  2. 应用通过跨进程通信（IPC）异步调用 `fetchAvailableSecurityPatchLevel()` 或 `queryAllAvailableUpdates()`，向持有 `READ_PRIVILEGED_PHONE_STATE` 特权的可信更新提供方（Google Play 系统更新与 OEM OTA 客户端）查询是否存在待安装的可用安全补丁（Available SPL，ASPL）及上次检查时间戳 `lastCheckTimeMillis`，防止因提供方超时导致回退结果掩盖过期风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：OSV 漏洞情报比对与 Play Integrity 联合硬件核验

* **行为序列与强迫交互**：
  1. 应用通过后台线程（`WorkManager` 每 24–48 小时刷新并缓存至 `context.filesDir`）下载并调用 `loadVulnerabilityReport(jsonString)` 加载月度 Android 安全公告对应的 OSV JSON 报告。
  2. 调用 `isDeviceFullyUpdated()`、`areCvesPatched(cves)` 及 `getPublishedSecurityPatchLevel()` 校验特定高危 CVE 是否已修补，并将设备内核版本与同主次分支的 Android 通用内核（ACK）LTS 目标版本（如对比 `5.15.140` 与目标 `5.15.159`）进行核验；同时联合 **Play Integrity API** 评估硬件级设备真实性、防篡改状态与应用许可合法性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：高危业务门控与系统级安全更新引导

* **行为序列与强迫交互**：
  1. 若检测到终端补丁水位低于基线（`deviceSpl < requiredSpl`）、存在未修补的高危子系统漏洞（如启动近距离支付或数据共享前的 NFC/蓝牙高危 CVE）或硬件完整性异常，应用立即限制或降级支付、凭据注册等高敏操作。
  2. 当 `availableSpl > currentSpl` 确认存在未安装的系统更新时，引导用户跳转至系统原生安全更新页面（`Settings.ACTION_SYSTEM_UPDATE_SETTINGS`）完成真实补丁安装，从根本上阻断未修补漏洞利用与假冒更新包诱骗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键接口接入与门控实现（Kotlin 示例）**：

```kotlin
// 1. 同步校验本地设备安全补丁水位并执行基线门控
val securityPatchState = SecurityPatchState(context)
val deviceSpl = securityPatchState.getDeviceSecurityPatchLevel(SecurityPatchState.COMPONENT_SYSTEM)
val mainlineSpl = securityPatchState.getDeviceSecurityPatchLevel(SecurityPatchState.COMPONENT_SYSTEM_MODULES)
val kernelVersion = securityPatchState.getDeviceSecurityPatchLevel(SecurityPatchState.COMPONENT_KERNEL)

val requiredSpl = SecurityPatchState.DateBasedSecurityPatchLevel.fromString("2026-01-01")
if (deviceSpl < requiredSpl) {
    // 限制访问高敏功能或引导用户升级系统补丁
}

// 2. 异步核验可信更新提供方的更新状态与新鲜度
val updateResults = securityPatchState.queryAllAvailableUpdates()
for (result in updateResults) {
    val provider = result.providerPackageName
    val lastCheck = result.lastCheckTimeMillis
    val updates = result.updates
}

// 3. 加载 OSV 报告并校验高危 CVE 修复状态
securityPatchState.loadVulnerabilityReport(jsonString)
val isFullyUpdated = securityPatchState.isDeviceFullyUpdated()
val isPatched = securityPatchState.areCvesPatched(listOf("CVE-2019-9501", "CVE-2020-3699", "CVE-2024-0016"))
```

* **架构边界与兼容性特征**：`isDeviceFullyUpdated()`、`areCvesPatched()` 等方法依赖预先调用 `loadVulnerabilityReport()`，否则抛出 `IllegalStateException`；内核 LTS 漏洞评估不能调用 `getPatchedCves(COMPONENT_KERNEL, ...)`（会抛出 `IllegalArgumentException`），须通过比对内核版本与 `getPublishedSecurityPatchLevel(COMPONENT_KERNEL)` 返回的目标版本完成。此外，软件补丁状态核验必须与 Play Integrity API 硬件证明协同，单一库无法独立防范 Root 篡改。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Understand device security state | Security - Android Developers](https://developer.android.com/privacy-and-security/understand-device-security-state)
