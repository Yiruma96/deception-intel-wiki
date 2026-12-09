# [事件] Android官方WebViews不安全URI加载规范（Unsafe URI Loading）剖析Scheme与Host校验疏漏致钓鱼接管与JS代码执行

* **攻击类型**：Android `WebView` 不安全 URI 加载（Scheme 校验缺失、原始字符串解析错误及 Host 白名单部分匹配绕过，OWASP `MASVS-CODE: Code Quality`）
* **活跃时间与地区**：Android Developers 官方安全风险规范（由 Microsoft Threat Intelligence 研究人员 Dimitrios Valsamaras 与 Michael Peck 协助贡献，追踪记录时间：`2024-09`） · 全球范围（影响加载外部传入 URI 的各类 Android 内置 `WebView` 应用）
* **涉事软件与样本**：涉事系统组件与 API：`android.webkit.WebView`、`android.net.Uri`（`Uri.parse()`、`getScheme()`、`getHost()`）、`java.lang.String`（`startsWith`、`endsWith`、`contains`）；常见绕过利用协议头：`http://`、`content://`、`javascript://`。本案无关联具体恶意软件家族或本地样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：向目标应用投递恶意构造的外部 URI 字符串

* **行为序列与强迫交互**：
  1. 攻击者通过外部链接、超链接或字符串传参等方式，向集成内置 `WebView` 的目标 Android 应用投递特制的恶意 URI（例如携带 `http://`、`content://`、`javascript://` 协议头，或包含仿冒主域名片段的恶意主机地址）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：URI 校验逻辑因 Scheme 漏检、解析缺陷或子域匹配疏漏被绕过

* **行为序列与强迫交互**：
  1. **检查 Host 但遗漏 Scheme**：部分应用仅校验授权方（authority）中的主机名是否在许可名单内，而未验证协议方案（scheme），使攻击者能够结合经身份验证的合法主机名使用 `http://`、`content://` 或 `javascript://` 等危险 scheme 穿透检查。
  2. **未能将字符串正确解析为 URI**：尤其当 URI 以原始字符串（string）形式传入时，应用未调用 `Uri.parse()` 结构化分离 scheme 与 host，直接对字符串做判断导致解析逻辑失效。
  3. **验证 Scheme 但主机验证不充分**：当应用需要允许主域名的任意子域名时，即使已正确提取主机名，仍直接调用 `java.lang.String` 的 `startsWith`、`endsWith` 或 `contains` 方法判断主机名中是否包含主域名；若使用不当（例如使用 `endsWith` 时忽略了主域名前必须存在的 `.` 点字符），将产生错误匹配结果，迫使应用错误信任存在恶意的主机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：恶意 URI 穿透许可名单并在应用内 `WebView` 中加载

* **行为序列与强迫交互**：
  1. 绕过过滤与许可名单的恶意 URI 被直接送入目标应用的 `WebView` 组件中加载渲染，或由应用在内部敏感上下文中使用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：实施界面钓鱼账号接管、恶意 JS 代码执行与设备攻破

* **行为序列与强迫交互**：
  1. 根据所涉主机在应用中的具体用途与上下文权限，在 `WebView` 中加载恶意 URI 可直接导致以下后果：利用可信应用容器内加载的恶意页面实施钓鱼攻击并造成账号被盗用（account takeover）；通过加载恶意 JavaScript 触发代码执行（code execution）；以及利用超链接投递的漏洞利用代码导致设备被破解（device compromise）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers 官方规范指出，URI 由多个部分组成，在加载进 `WebView` 或供应用内部使用前，至少必须解析并验证其 `scheme` 和授权方中的 `host`；针对主机验证，提取对应 URI 部分后应执行完整验证而非部分验证——若无法避免使用 `startsWith` 或 `endsWith`，必须在域名前保留 `"."` 点字符以避免匹配绕过，且由于子域名可无限嵌套，官方不建议使用正则表达式验证主机名。以下为官方标准的 URI 校验参考实现（Kotlin 与 Java）：

* **Kotlin 安全校验实现（`Uri.parse` 严格比对 `scheme` 与 `host`）**：
```kotlin
fun isUriTrusted(incomingUri: String, trustedHostName: String): Boolean {
    try {
        val uri = Uri.parse(incomingUri)
        return uri.scheme == "https" && uri.host == trustedHostName
    } catch (e: NullPointerException) {
        throw NullPointerException("incomingUri is null or not well-formed")
    }
}
```

* **Java 安全校验实现（`Uri.parse` 严格比对 `getScheme()` 与 `getHost()`）**：
```java
public static boolean isUriTrusted(String incomingUri, String trustedHostName) throws NullPointerException {
    try {
        Uri uri = Uri.parse(incomingUri);
        return uri.getScheme().equals("https") && uri.getHost().equals(trustedHostName);
    } catch (NullPointerException e) {
        throw new NullPointerException("incomingUri is null or not well-formed");
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Webviews – Unsafe URI Loading | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-uri-loading)
  * [WebView：不安全的 URI 加载 | App quality | Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-uri-loading?hl=zh-cn)
