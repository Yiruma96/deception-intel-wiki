# [事件] Android官方FileIntegrityManager与fs-verity文件完整性接口（2026-08更新）：内核级只读校验与isAppSourceCertificateTrusted废弃边界

* **攻击类型**：文件完整性保护边界与载荷篡改审计基线 · `fs-verity` 内核级只读验证能力、`SDK Runtime` 调用限制及 `isAppSourceCertificateTrusted` 废弃边界
* **活跃时间与地区**：API 30（引入 `isApkVeritySupported`）、API 34（SDK Runtime 限制）、API 35（废弃 `isAppSourceCertificateTrusted`），文档追踪至 2026-08 · 全球 · 适用于 Android 平台应用安装溯源及大型下载文件完整性校验场景（官方 API 参考未披露具体发案数或涉案金额）
* **涉事软件与样本**：涉事系统类为 `android.security.FileIntegrityManager`（继承自 `java.lang.Object`）；涉及公开方法 `isApkVeritySupported()` 与已废弃方法 `isAppSourceCertificateTrusted(X509Certificate certificate)`；涉及安装相关权限 `Manifest.permission.INSTALL_PACKAGES` 与 `Manifest.permission.REQUEST_INSTALL_PACKAGES`；涉及异常类型 `CertificateEncodingException`；无具体恶意样本包名、C2 或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备支持检测与保护前提确立（API 30+）

* **行为序列与强迫交互**：
  1. Android 自 API 30 起通过 `FileIntegrityManager.isApkVeritySupported()` 向应用暴露设备对内核级 `fs-verity` 的支持状态查询（该方法因历史原因命名为 `isApkVeritySupported()` 而非 `isFsVeritySupported()`，其引入早于同类其余 `fs-verity` API）。
  2. `fs-verity` 提供文件访问时校验（on-access verification），可用于保护大型下载文件或 APK 文件的只读完整性；同一类中其余依赖 `fs-verity` 的接口仅在 `isApkVeritySupported()` 返回 `true` 时方可成功执行，应用若在缺乏 `fs-verity` 保护的路径上存放或加载外部下载载荷，则失去内核态防篡改保障。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：安装来源证书校验接口废弃与能力收窄（API 34 / API 35）

* **行为序列与强迫交互**：
  1. 自 API 34 起，`FileIntegrityManager` 在 SDK Runtime 环境中受到访问限制。
  2. 在 API 35 及更高版本中，`isAppSourceCertificateTrusted(X509Certificate certificate)` 被正式废弃。此前持有 `Manifest.permission.INSTALL_PACKAGES` 或 `Manifest.permission.REQUEST_INSTALL_PACKAGES` 权限的应用商店可借助该接口验证特定 `X509Certificate` 证书是否受系统信任以证明安装来源并按需拉取签名文件；现该特性已不再受支持，调用该方法将恒定返回 `false`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：未受内核只读保护的外部下载或二次安装风险

* **行为序列与强迫交互**：
  1. 对于未启用 `fs-verity` 校验的普通下载文件，或绕开受保护只读区而在可写目录读取外部下载文件并触发二次安装流程（涉及 `REQUEST_INSTALL_PACKAGES` 等安装权限边界）的应用，端侧需注意无法依赖已废弃的 `isAppSourceCertificateTrusted()` 返回值作为系统信任背书（恒返 `false`），而应基于设备实际 `fs-verity` 支持情况及受控存储机制验证大文件与载荷完整性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`android.security.FileIntegrityManager` 类与方法签名规范**：
  * 类限制：`Restricted for SDK Runtime environment in API level 34.`
  * 公开方法签名与行为契约：

```java
public final class FileIntegrityManager extends Object {

    // Available since API level 30; returns whether fs-verity is supported on the device.
    // Only when this method returns true can other fs-verity APIs in the same class succeed.
    public boolean isApkVeritySupported()

    // Deprecated in API level 35.
    // The feature is no longer supported, and this API now always returns false.
    // Requires Manifest.permission.INSTALL_PACKAGES or Manifest.permission.REQUEST_INSTALL_PACKAGES.
    // Throws CertificateEncodingException.
    @Deprecated
    public boolean isAppSourceCertificateTrusted(X509Certificate certificate)
}
```

* **端侧审计判别边界**：
  * **核验前置条件**：仅当 `isApkVeritySupported()` 返回 `true` 时，设备内核方支持 `fs-verity` 访问时完整性校验，其余 `FileIntegrityManager` 中的 `fs-verity` API 才可正常工作。
  * **废弃接口误用识别**：在 API 35+ 环境中继续调用 `isAppSourceCertificateTrusted(X509Certificate)` 判断应用安装源或签名证书可信度将始终得到 `false`，不可作为有效的安装来源安全门禁。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FileIntegrityManager | API reference - Android Developers](https://developer.android.com/reference/android/security/FileIntegrityManager)
