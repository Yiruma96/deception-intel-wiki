# [事件] Android官方Unsafe X509TrustManager与Log Info Disclosure规范封堵空证书链校验中间人窃密及系统日志凭据泄露面

* **攻击类型**：TLS/SSL 服务器证书信任校验绕过（空实现/弱实现 `X509TrustManager` 致中间人窃密，OWASP `MASVS-CODE: Code Quality`）与 Android 系统日志敏感信息泄露（`Log Info Disclosure`，OWASP `MASVS-STORAGE: Storage`）
* **活跃时间与地区**：Android Developers 官方安全风险规范（追踪记录时间：`2024-09`；自 Android 4.1 / API Level 16 起限制非特权应用读取 `logcat`，自 Android Studio 3.4 / Android Gradle Plugin 3.4.0 起默认内置 `R8` 日志剥离能力） · 全球范围（涉及自定义 TLS 证书信任逻辑的 Android 应用及包含预装 `READ_LOGS` 权限应用的碎片化设备生态）
* **涉事软件与样本**：涉事系统类、权限与构建工具：`X509TrustManager`（`checkServerTrusted()`、`checkClientTrusted()`、`getAcceptedIssuers()`）、Lint 检测规则 `X509TrustManagerDetector.java`、官方替代配置 `NetworkSecurityConfig.xml`；系统日志接口 `android.util.Log.*`、共享内存日志缓冲区 `logcat`、特权权限 `READ_LOGS`、编译器代码收缩与日志移除工具 `R8`（配置位于 `proguard-rules.pro`）以及静态常量注解工具 `ErrorProne`。本案无关联本地恶意样本与哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标应用引入空证书链校验或系统日志明文打点缺陷

* **行为序列与强迫交互**：
  1. **不安全证书校验覆盖（`Unsafe X509TrustManager`）**：`X509TrustManager` 类负责验证远端服务器证书的真实性，但 Java/Android 允许应用通过自定义实现完全覆盖服务端校验逻辑——包括将 `checkServerTrusted()` 或 `checkClientTrusted()` 方法留空（不做任何操作，从而信任任意证书链）、配置 `getAcceptedIssuers()` 信任所有 X.509 证书，或编写存在漏洞与逻辑疏漏的自定义校验代码（例如将测试/调试环境接受自签证书的写法带入正式包），导致该类的安全防护目的被完全架空。
  2. **系统日志敏感信息写入（`Log Info Disclosure`）**：应用或外部组件通过 `android.util.Log.*` 将敏感数据打印至设备公共内存缓冲区 `logcat`，常见触发情形包括：日志本身允许未授权方访问却意外混入敏感信息；日志故意包含敏感数据但因权限疏漏意外暴露给未授权方；通用错误日志在特定异常路径下随错误消息动态输出敏感数据；以及由外部引入组件直接输出含敏感数据的日志。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：本地/网络中间人位置切入或特权日志读取通道形成

* **行为序列与强迫交互**：
  1. **中间人网络拦截就绪**：本地或远端网络攻击者进入受害应用与远端服务端之间的通信路径，准备使用自签或伪造的 X.509 证书冒充目标合法服务器。
  2. **`logcat` 跨应用读取面暴露**：尽管自 Android 4.1（API Level 16）起系统仅允许声明 `READ_LOGS` 权限的特权系统应用读取 `logcat`，但 Android 支持极其多样化的终端设备，部分设备预装应用（pre-loaded applications）仍声明了 `READ_LOGS` 特权（或具备调试读取上下文），使得写入公共 `logcat` 缓冲区的数据极易面临跨进程泄漏风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：任意证书链无条件放行与 `logcat` 敏感日志提取

* **行为序列与强迫交互**：
  1. **TLS 信任校验彻底失效**：存在空实现 `checkServerTrusted` 的 `X509TrustManager` 在握手期间无条件放行攻击者提供的任意证书链，使客户端直接认定不可信连接为安全会话。
  2. **`logcat` 缓冲区敏感变量外泄**：具备读取 `logcat` 能力的组件或攻击者从系统公共内存缓冲区检索生产版本应用未清理的 `Log.v` / `Log.d` / `Log.i` / `Log.w` / `Log.e` 日志输出及异常错误打印中的非常量变量值。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：HTTPS 流量窃密、凭据与 PII 机密性丧失

* **行为序列与强迫交互**：
  1. **网络流量敏感载荷失窃**：在 `Unsafe X509TrustManager` 被触发后，受害应用将个人身份信息（PII）、隐私数据、敏感会话值（sensitive session values）及业务服务凭据（service credentials）直接发送给实施中间人（MitM）攻击的攻击者。
  2. **系统日志凭据暴露与纵深利用**：通过 `Log Info Disclosure` 暴露的用户凭据或 PII 造成关键数据机密性丧失，既可被攻击者直接利用，也可能成为发起进一步攻击的跳板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers 官方安全规范针对上述两类缺陷提供了明确的工程加固与代码脱敏/剥离方案：

1. **证书校验防线**：全面使用 `NetworkSecurityConfig.xml` 统一管理生产、测试、调试与开发阶段的 TLS/SSL 连接配置（即使测试或调试构建需要使用自签证书，也应通过 `NetworkSecurityConfig` 配置而非手写自定义 `X509TrustManager`），并借助 Android Lint `X509TrustManagerDetector.java` 静态检出空实现 `checkServerTrusted` / `checkClientTrusted` 或自定义 `X509TrustManager` 代码。
2. **使用 `R8` 在生产包中自动剥离 `logcat` 日志（`proguard-rules.pro`）**：
   * 移除除警告（`w`）和错误（`e`）之外的所有日志级别：
```proguard
-assumenosideeffects class android.util.Log {
    private static final String TAG = "MyTAG";
    public static boolean isLoggable(java.lang.String, int);
    public static int v(TAG, "My log as verbose");
    public static int d(TAG, "My log as debug");
    public static int i(TAG, "My log as information");
}
```
   * 移除生产构建中的全部 `Log` 调用：
```proguard
-assumenosideeffects class android.util.Log {
    private static final String TAG = "MyTAG";
    public static boolean isLoggable(java.lang.String, int);
    public static int v(TAG, "My log as verbose");
    public static int d(TAG, "My log as debug");
    public static int i(TAG, "My log as information");
    public static int w(TAG, "My log as warning");
    public static int e(TAG, "My log as error");
}
```
   * 仅启用 `R8` 日志剥离功能（不缩减代码）的配套规则：
```proguard
-dontwarn **
-dontusemixedcaseclassnames
-dontskipnonpubliclibraryclasses
-dontpreverify
-verbose
-optimizations !code/simplification/arithmetic,!code/allocation/variable
-keep class **
-keepclassmembers class *{*;}
-keepattributes *
```
3. **生产环境日志脱敏与封装器拦截（Kotlin / Java 示例）**：
   * 重写敏感对象 `toString()` 防止错误日志直接打印明文：
```kotlin
data class Credential<T>(val data: String) {
    /** Returns a redacted value to avoid accidental inclusion in logs. */
    override fun toString() = "Credential XX"
}

fun checkNoMatches(list: List<Any>) {
    if (!list.isEmpty()) {
        Log.e(TAG, "Expected empty list, but was %s", list)
    }
}
```
```java
public class Credential<T> {
    private T t;
    /** Returns a redacted value to avoid accidental inclusion in logs. */
    public String toString() {
        return "Credential XX";
    }
}

private void checkNoMatches(List<E> list) {
    if (!list.isEmpty()) {
        Log.e(TAG, "Expected empty list, but was %s", list);
    }
}
```
   * 使用 `ToMask<T>` 封装器配合日志清理组件（logs sanitizer）强制脱敏/掩码（注意：对于密码等部分泄露即造成重大风险的字段，严禁仅做部分掩码，须完全屏蔽或令牌化）：
```kotlin
data class ToMask<T>(private val data: T) {
    // Prevents accidental logging when an error is encountered.
    override fun toString() = "XX"

    // Makes it more difficult for developers to invoke sensitive data
    // and facilitates sensitive data usage tracking.
    fun getDataToMask(): T = data
}

data class Person(
    val email: ToMask<String>,
    val username: String
)

fun main() {
    val person = Person(ToMask("name@gmail.com"), "myname")
    println(person)
    println(person.email.getDataToMask())
}
```
```java
public class ToMask<T> {
    // Prevents accidental logging when an error is encountered.
    public String toString() {
        return "XX";
    }

    // Makes it more difficult for developers to invoke sensitive data
    // and facilitates sensitive data usage tracking.
    public T getDataToMask() {
        return this;
    }
}

public class Person {
    private ToMask<String> email;
    private String username;

    public Person(ToMask<String> email, String username) {
        this.email = email;
        this.username = username;
    }
}

public static void main(String[] args) {
    Person person = new Person(ToMask("name@gmail.com"), "myname");
    System.out.println(person);
    System.out.println(person.email.getDataToMask());
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unsafe X509TrustManager | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-trustmanager)
  * [Log Info Disclosure | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/log-info-disclosure)
