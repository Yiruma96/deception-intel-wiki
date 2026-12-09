# [事件] Android官方Path Traversal与Insecure API Usage（OAuth鉴权）规范（2026-10更新）封堵..与目录穿越改权与OAuth回调劫持

* **攻击类型**：路径穿越文件/权限越权（`MASVS-STORAGE`）与静态 API 密钥重放 / OAuth 配置缺陷劫持（`MASVS-PLATFORM`）
* **活跃时间与地区**：2026-10（原档案追踪更新于 2026-10-23） · 全球 · 官方安全风险规范，未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉事系统与鉴权组件包括 `java.io.File`、`File.getCanonicalPath()`、OAuth 2.0 授权与令牌端点参数（`redirect_uri`、`state`）、`CORS` 策略、`AppAuth` 安全库、JSON Web Tokens（`JWT`）、JSON Web Signature（`JWS`）、Android `Keystore` 与 Google `Play Integrity API`；未披露具体恶意样本包名、钓鱼域名、C2 或 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部输入投递或静态密钥提取

* **行为序列与强迫交互**：
  1. 在路径穿越攻击场景中，攻击者向目标应用输入包含特殊字符序列（如 `../`）的外部可控路径参数，试图使后续文件系统 API 跳出预期目录范围。
  2. 在不安全 API 使用场景中，攻击者对客户端应用进行逆向工程以提取硬编码在应用内的静态 API Token 或密钥，或在客户端与外部 API 通信过程中拦截该静态密钥。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：路径规范化缺失或 OAuth 回调未校验触发

* **行为序列与强迫交互**：
  1. 若宿主应用未先通过 `File.getCanonicalPath()` 对路径进行规范化并校验其前缀是否属于预期目录（`expectedDir`），直接将外部可控路径传入文件读写或权限变更 API，目标资源将被非预期重定向至受限目录之外。
  2. 若应用采用第三方 OAuth 2.0 登录或鉴权但配置不当——包括未同时向授权端点与令牌端点发送 `redirect_uri` 参数、未配置 `CORS` 限制资源访问、或未使用 `state` 参数防范跨站请求伪造（CSRF）——攻击者便可借由恶意回调或跨站脚本（XSS）条件介入鉴权流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：文件权限篡改与无时限请求重放

* **行为序列与强迫交互**：
  1. 路径穿越根据具体文件操作类型直接导致三种后果：写入操作引发任意文件覆写（file overwrite）、读取操作引发敏感数据泄露（data leak）、权限修改操作引发非预期的文件或目录访问权限变更（permission changes），甚至在服务以高权限（如 root）运行时放大破坏面。
  2. 在静态密钥场景中，由于静态密钥缺乏动态过期时间约束（官方文档建议动态令牌通常设 1 小时等较短有效期），攻击者可无时间限制地直接重放截获请求或构造新请求调用外部 API。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：数据泄露、账单盗刷与账号/服务端接管

* **行为序列与强迫交互**：
  1. 攻击者利用盗取的静态 API 密钥滥用付费 AI 或 ML API 服务造成开发者高额欠费、生成虚假内容，并自由读取后端存储的用户数据、文件或个人身份信息（PII）。
  2. 官方文档进一步指出，攻击者还可利用上述访问权限实施欺诈、重定向服务，并在罕见情况下获取服务器完全控制权；相应缓解措施包括使用 `File.getCanonicalPath()` 前缀与目标存在性校验、在有状态场景采用 `AppAuth` 规范化配置 OAuth 2.0（强制 `redirect_uri`、`CORS` 与 `state`），或在无状态场景通过服务端代理、JWT/JWS、`Keystore`、云密钥管理服务与 `Play Integrity API` 消除客户端静态密钥暴露。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **路径穿越官方安全校验代码模式（摘自 Android 官方《Path traversal》规范）**：
  * Kotlin 实现：使用 `File(path).canonicalPath` 规范化路径并通过 `require(canonicalPath.startsWith(expectedDir!!))` 校验目录前缀。

```kotlin
@Throws(IllegalArgumentException::class)
fun saferOpenFile(path: String, expectedDir: String?): File {
    val f = File(path)
    val canonicalPath = f.canonicalPath
    require(canonicalPath.startsWith(expectedDir!!))
    return f
}
```

  * Java 实现：调用 `f.getCanonicalPath()` 并校验 `!canonicalPath.startsWith(expectedDir)` 后抛出 `IllegalArgumentException`。

```java
public File saferOpenFile(String path, String expectedDir) throws IllegalArgumentException {
    File f = new File(path);
    String canonicalPath = f.getCanonicalPath();
    if (!canonicalPath.startsWith(expectedDir)) {
        throw new IllegalArgumentException();
    }
    return f;
}
```

* **额外校验要点与 API 安全加固特征**：
  * 文件操作前需额外核验目标文件是否已存在（防误覆写）、确认目标文件确为预期对象（防数据泄露或错误改权）、核对规范化路径中的当前操作目录、并确保服务未以 `root` 运行且目录权限严格限定在指定服务或命令范围内。
  * OAuth 2.0 加固要求：向 authorization 与 token 两个端点均传递 `redirect_uri`、配置 `CORS` 防 XSS、启用 `state` 参数防 CSRF、使用 `AppAuth` 库，以及在错误日志与用户提示中避免泄露可供攻击者利用的敏感信息。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Path traversal | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/path-traversal)
  * [Insecure API usage (OAuth & Static Key Risks) | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/insecure-api-usage)
