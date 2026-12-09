# [事件] Android Deep Link劫持与App Links域核验规范（2026-10更新）：ACTION_APP_OPEN_BY_DEFAULT_SETTINGS诱导接管支付与OAuth回调链

* **攻击类型**：Deep Link 劫持（Deep Link Hijacking） / 主机域验证绕过（Host Validation Bypass）、跨应用脚本注入（Cross-App Scripting）与参数校验缺失导致的未授权敏感操作（OWASP `MASVS-PLATFORM`）
* **活跃时间与地区**：2026-10（Android Developers《Unsafe use of deep links》与《Verify App Links》安全与架构规范更新；涵盖 Android 6.0 API 23 引入自动域核验、Android 12 收紧 Web Intent 解析策略以及 Android 15 API 35 引入后台定期重验机制） · 全球（Android 生态全量应用与系统设置界面） · 定量指标：Android 15（API 35）及以上版本后台定期重验 Digital Asset Links 的变更传播周期最长可达 `7` 天；Android 6.0+ 自动核验安装后异步等待窗口至少 `20` 秒；域核验失败自定义错误码为 `1024` 及以上（如示例输出中的 `1026`）；每台设备同一域名同一时间仅允许关联 `1` 个应用。
* **涉事软件与样本**：涉事系统机制与组件包括 `AndroidManifest.xml` 中的 `<intent-filter>` 与 `android:autoVerify="true"` 属性、服务端数字资产链接文件 `https://<hostname>/.well-known/assetlinks.json`、`DomainVerificationManager` API（`DomainVerificationUserState`）、`Settings.ACTION_APP_OPEN_BY_DEFAULT_SETTINGS` 系统设置跳转意图，以及用于测试与核验的 `adb shell pm verify-app-links` / `get-app-links` 工具链；官方安全参考提及相关真实攻击案例文章《Account takeover intercepting magic link for Arrive app》；原文未披露具体恶意样本包名或 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多应用抢注同源 Deep Link URI 与清单配置缺陷

* **行为序列与强迫交互**：
  1. 按照 Android 平台设计机制，系统允许多个应用在各自的 `AndroidManifest.xml` 中为同一个 Deep Link URI（包括自定义 Scheme 或未校验的 `http`/`https` 网址）注册 `<intent-filter>`。
  2. 如果正版应用未在 `<intent-filter>` 中显式配置 `android:autoVerify="true"`，或未在对应的 Web 服务器根目录部署有效的 `https://<hostname>/.well-known/assetlinks.json` 文件进行双向绑定校验，恶意应用即可注册相同 URI 模式以参与拦截发往目标应用的 Deep Link 流量（例如文档参考中提及的拦截 Magic Link 导致账号接管等场景）。
  3. 此外，在 Android 11（API 30）及更低版本中，只要应用清单内声明的任意一个域名未能匹配到有效的 `assetlinks.json`，系统就会拒绝将该应用确立为全部声明 URL 模式的默认处理程序，从而进一步扩大被劫持窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用 `ACTION_APP_OPEN_BY_DEFAULT_SETTINGS` 引导用户在系统设置手动关联域名

* **行为序列与强迫交互**：
  1. 从 Android 12 开始，系统显著收紧了对 Web Intent 的默认解析策略：应用必须通过 **Android App Links 自动核验**，或者**由用户在系统设置中手动选择关联**，才能直接打开特定域名的链接，从而防止未验证应用自动劫持其无权处理的域名流量。
  2. 然而，系统仍向应用开放了 `Settings.ACTION_APP_OPEN_BY_DEFAULT_SETTINGS`（配合 `Uri.parse("package:" + context.packageName)`）接口，允许应用在运行期向用户弹窗说明上下文后，直接将其跳转至系统设置中的 **`Open by default`**（默认打开）页面。
  3. 在该系统页面中，用户若开启 **`Open supported links`**（打开受支持的链接）单选开关，即可在 **`Links to open in this app`**（在此应用中打开的链接）复选框列表中勾选特定域名，或点击 **`Add link`**（添加链接）对话框手动将外部域名关联至当前应用。
  4. 官方文档特别提示：同一设备同一时间仅允许**一个**应用与特定域名绑定关联（若已有其他应用通过该域名核验，用户必须先解除原应用的关联）；对于无法通过服务端 `assetlinks.json` 验证域名的第三方应用（例如代理/多链接打开类应用），仍可借助前置引导页或弹窗请求用户通过上述设置手动授权关联。一旦恶意或非官方应用诱导用户完成手动勾选，其域状态即变为 `DOMAIN_STATE_SELECTED`（即便 `assetlinks.json` 校验失败返回如 `1026` 错误码，仍处于 `Enabled` 生效状态）。
* **真实诱骗原话 / 界面文案**：原文未披露具体涉诈诱骗话术（权威信源为 Android 官方安全与 App Links 技术规范文档，其中涉及的系统设置引导界面文案为 `Open by default`、`Open supported links`、`Links to open in this app`、`Add link`）。

#### 阶段 3：截获 Deep Link 回调流量与参数注入攻击

* **行为序列与强迫交互**：
  1. 当用户点击携带登录 Magic Link、OAuth 授权回调或支付确认参数的目标链接时，系统依据已核验或用户手动选定的默认打开策略拉起对应应用。
  2. 根据《Unsafe use of deep links》分析，除了直接通过 Deep Link 劫持拦截敏感链接之外，若目标应用处理传入的 Deep Link 参数时未严格依据预定义白名单（Allowlist）校验数据合法性，或未在暴露敏感功能前核验内部认证/授权状态，攻击者可进一步实施主机域验证绕过（Host validation bypass）、跨应用脚本注入（Cross-app scripting），乃至在脆弱应用权限上下文内触发远程代码执行（RCE），造成数据泄露、隐私侵犯与未授权操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧域核验状态审计与重验延迟边界

* **行为序列与强迫交互**：
  1. 开发者与安全分析人员可在运行期通过 `DomainVerificationManager.getDomainVerificationUserState(packageName)` 或在测试阶段通过 `adb shell pm get-app-links --user cur PACKAGE_NAME` 审查每个域名归属状态：
     * `verified`（`DOMAIN_STATE_VERIFIED`）：通过 App Links 服务端双向校验；
     * `selected`（`DOMAIN_STATE_SELECTED`）：未通过服务端校验，但由用户在系统设置中手动关联生效；
     * 其他状态包括 `none`、`approved`、`denied`、`migrated`、`restored`、`legacy_failure`、`system_configured` 及 `>= 1024` 的自定义校验失败错误码。
  2. 此外，由于缓存与定期重验策略差异，即使服务端修正或撤回 `assetlinks.json`，在 Android 15（API 35）及以上设备上后台重验变更最长需要 `7` 天才能传播到所有终端；在 Android 14（API 34）及以下设备上则不会执行后台定期重验，仅在应用安装或更新时重新获取校验文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. `AndroidManifest.xml` 中触发 App Links 域自动核验的标准清单配置**（需显式声明 `android:autoVerify="true"` 与完整 `VIEW`/`DEFAULT`/`BROWSABLE` 及 `http`/`https` 声明）：
```xml
<intent-filter android:autoVerify="true">
    <action android:name="android.intent.action.VIEW" />
    <category android:name="android.intent.category.DEFAULT" />
    <category android:name="android.intent.category.BROWSABLE" />
    <data android:scheme="http" />
    <data android:scheme="https" />
    <data android:host="..." />
</intent-filter>
```

* **2. 引导用户跳转系统「默认打开」设置页手动绑定域名的调用代码（`ACTION_APP_OPEN_BY_DEFAULT_SETTINGS`）**：
  * Kotlin 实现：
```kotlin
val intent = Intent(
    Settings.ACTION_APP_OPEN_BY_DEFAULT_SETTINGS,
    Uri.parse("package:${context.packageName}")
)
context.startActivity(intent)
```
  * Java 实现：
```java
Intent intent = new Intent(
    Settings.ACTION_APP_OPEN_BY_DEFAULT_SETTINGS,
    Uri.parse("package:" + context.getPackageName())
);
context.startActivity(intent);
```

* **3. 运行期核查域名验证状态与用户手动选择状态（`DomainVerificationManager`）**：
```kotlin
val manager = context.getSystemService(DomainVerificationManager::class.java)
val userState = manager.getDomainVerificationUserState(context.packageName)

// Domains that have passed Android App Links verification.
val verifiedDomains = userState?.hostToStateMap?.filterValues {
    it == DomainVerificationUserState.DOMAIN_STATE_VERIFIED
}

// Domains that haven't passed Android App Links verification but that the
// user has associated with an app.
val selectedDomains = userState?.hostToStateMap?.filterValues {
    it == DomainVerificationUserState.DOMAIN_STATE_SELECTED
}

// All other domains.
val unapprovedDomains = userState?.hostToStateMap?.filterValues {
    it == DomainVerificationUserState.DOMAIN_STATE_NONE
}
```

* **4. 端侧域核验状态测试与诊断 `adb` 命令序列（Android 12+）**：
```bash
# 启用新版域核验兼容行为并重置包关联状态
adb shell am compat enable 175408749 PACKAGE_NAME
adb shell pm set-app-links --package PACKAGE_NAME 0 all

# 触发重新校验并查询各域名状态及用户手动选择结果
adb shell pm verify-app-links --re-verify PACKAGE_NAME
adb shell pm get-app-links --user cur PACKAGE_NAME
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unsafe use of deep links | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-use-of-deeplinks)
  * [Verify App Links | App architecture - Android Developers](https://developer.android.com/training/app-links/verify-applinks)
