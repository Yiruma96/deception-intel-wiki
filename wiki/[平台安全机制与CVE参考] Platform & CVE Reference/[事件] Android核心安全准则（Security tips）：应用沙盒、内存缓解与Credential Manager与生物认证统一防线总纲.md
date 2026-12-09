# [事件] Android核心安全准则（Security tips）：应用沙盒、内存缓解与Credential Manager与生物认证统一防线总纲

* **攻击类型**：高危权限诱导与跨应用边界突破 · 应用沙盒隔离、内存缓解对抗与跨应用特权/IPC/WebView/凭据滥用攻击面分析
* **活跃时间与地区**：2024-01（Android Developers 官方安全准则架构综述，覆盖 Android 4.4 / API 19 至 Android 5.0 / API 21 及现代 Jetpack Credential Manager 体系） · 全球
* **涉事软件与样本**：Android Developers 官方《安全准则（Security tips）》权威规范文档，未关联特定单一恶意样本或哈希；涉及核心系统机制与高风险 API：`Android 应用沙盒（UID 隔离）`、`ASLR`、`NX / DEP`、`ProPolice`、`safe_iop`、`OpenBSD dlmalloc/calloc`、`Linux mmap_min_addr`、`Credential Manager`（通行密钥 / 密码 / 联合登录）、`生物识别验证`、`自动填充框架`、`AccountManager`、`KeyStore`、`ContentProvider`（`MODE_WORLD_WRITEABLE`、`MODE_WORLD_READABLE`、`android:exported`、`android:protectionLevel="signature"`、`FLAG_GRANT_READ_URI_PERMISSION`、`FLAG_GRANT_WRITE_URI_PERMISSION`）、`Binder` / `Messenger` / `Intent` / `Service` / `BroadcastReceiver`（`checkCallingPermission()`、`clearCallingIdentity()`、`restoreCallingIdentity()`）、`WebView`（`setJavaScriptEnabled()`、`addJavaScriptInterface()`）、`DexClassLoader`、`READ_SMS`、`READ_LOGS`、`Firebase Cloud Messaging (FCM)`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：底层沙盒与内存缓解封堵传统漏洞利用路径

* **行为序列与强迫交互**：
  1. Android 在操作系统层通过 Linux 用户标识符（UID）实施应用沙盒隔离：所有应用（包括采用 Android NDK 原生代码编写的应用，以及运行在 Dalvik/JVM 中的 Java 代码）均在独立 UID 沙盒中运行，默认情况下内部存储空间文件仅供本应用访问，阻断了其他应用直接越界读取金融、医疗或身份类 App 私有数据的路径。
  2. 系统同时集成 `ASLR`（地址空间布局随机化）、`NX / DEP`（不执行）、`ProPolice`、`safe_iop`、`OpenBSD dlmalloc/calloc` 以及 Linux `mmap_min_addr` 等底层缓解措施，大幅抬高了原生代码中缓冲区溢出、释放后重用（UAF）与差一错误等内存损坏漏洞的稳定利用成本。
  3. 由于直接攻破系统沙盒与内存防线代价高昂，恶意软件转而寻找“合规交互缝隙”或诱导用户主动授权的方式突破隔离：一方面利用社会工程学引导用户手动授予跨应用系统特权或输入凭据，另一方面针对开发者疏忽留下的 IPC、WebView、外部存储与凭据调用缺陷实施“合法绕过”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：外部存储投毒、未加密通道注入与 WebView 原生桥接接触

* **行为序列与强迫交互**：
  1. **外部存储与动态代码加载污染**：外部存储空间（如 SD 卡）上的文件不受读写权限限制，设备上任何应用均可修改其中内容。若宿主应用将可执行文件、原生库或经 `DexClassLoader` 动态加载的类文件存放在外部存储，或通过未加密 HTTP 协议从网络下载代码与输入数据，同机恶意应用或网络中间人即可篡改传输或存储中的代码逻辑；由于动态加载的代码继承宿主 APK 的完整安全权限，攻击者无需额外权限弹窗即可在宿主上下文中执行恶意代码。
  2. **WebView 脚本注入越权**：若宿主应用在 `WebView` 中调用 `setJavaScriptEnabled()` 加载不受信任的网页内容，并通过 `addJavaScriptInterface()` 向网页暴露 Java 方法，页面内的恶意 JavaScript 即可利用跨站脚本注入（XSS）直接调用原本仅限 Android 原生应用执行的高权限接口。
  3. **短信与开放本地端口截获**：由于 SMS 在网络与设备上均未加密且缺乏严格身份验证，在 Android 上以广播 Intent 形式分发，设备上的其他恶意应用只需持有 `READ_SMS` 权限即可读取或仿冒短信指令；此外，若应用使用 `localhost` 网络端口甚至绑定 `INADDR_ANY` 处理敏感 IPC，设备上任意其他应用或网络来源均可直接连接并交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：IPC 组件暴露与权限重委托（Permission Re-Delegation）越权

* **行为序列与强迫交互**：
  1. **导出的组件与隐式 Intent 劫持**：若开发者在 `<service>` 中添加 intent 过滤器而未显式设置 `android:exported="false"`，或使用默认导出的 `BroadcastReceiver` 而未附加权限限制，其他应用即可发起跨组件调用；若使用隐式 intent 启动或绑定 `Service`（Android 5.0 / API 21 起 `bindService()` 使用隐式 intent 会抛出异常），恶意应用无法预知哪一方响应，从而制造响应劫持或有序广播（`sendOrderedBroadcast()`）被恶意接收器“占用”拦截的风险。
  2. **权限重委托泄露（参考 USENIX 论文 *Permission Re-Delegation: Attacks and Defenses*）**：当具备高敏感数据访问权限的应用通过 `ContentProvider`、`Service`、`Binder` 或 `Messenger` 对外提供 IPC 接口时，若未在代码中调用 `checkCallingPermission()` 验证调用方权限（或错误混用 `clearCallingIdentity()` 与 `restoreCallingIdentity()`，导致以高权限应用自身身份代为执行外部请求），不具备相应权限的恶意客户端即可借由宿主接口完成权限代理重委托，绕过用户授权弹窗直接获取受保护数据。
  3. **错误使用共享模式与意图过滤器误判**：使用已废弃的 `MODE_WORLD_WRITEABLE` / `MODE_WORLD_READABLE` 创建 IPC 文件，或误以为 `<intent-filter>` 本身具备安全拦截作用（实际显式 intent 可直接绕过过滤规则调用组件且不校验数据格式），均会导致未授权调用方直达敏感组件逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：凭据钓鱼诱导、SQL 写入侧信道探测与日志窃密

* **行为序列与强迫交互**：
  1. **高频索要凭据放大钓鱼成功率**：文档指出“凭据请求是一种攻击途径”，若应用未采用 `Credential Manager`（通行密钥、联合登录）与生物识别验证而频繁要求用户输入原始用户名与密码，不仅会降低用户对异常登录框的警觉，还会让钓鱼式攻击更难被辨别、显著提高凭据被窃成功率；若结合 `AccountManager` 检索 `Account` 时未核验 `CREATOR` 或未使用 `checkSignatures()` 校验访问方，凭据还可能被直接传递给设备上的恶意应用。
  2. **ContentProvider 写入权限侧信道与 SQL 注入**：即便仅授予 `ContentProvider` 写入权限，若底层数据采用可预测结构，攻击者仍可通过构造 SQL `WHERE` 子句并解析返回结果（如修改通话记录特定行来探测某电话号码是否存在），实现“以写代读”的隐私探测；若直接拼接用户输入构造 `selection` 参数，则会引发 SQL 注入。
  3. **共享系统日志与本地标识符泄露**：在 Android 中系统日志属于共享资源，任何拥有 `READ_LOGS` 权限的应用均可访问；若应用在正式版日志中写入个人身份信息（PII）、或收集电话号码/IMEI 等可关联个人身份的硬件标识符及未哈希邮件地址、并将敏感数据暴露给第三方广告 SDK，将导致跨应用静默窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 核心攻击面与对应的系统 API / 清单防御边界对照（依据官方准则原文提取）**：
  * **动态代码与 WebView 桥接面**：`DexClassLoader`（严禁从外部存储或 HTTP 明文加载代码）、`WebView.setJavaScriptEnabled()`、`WebView.addJavaScriptInterface()`（仅限 APK 内置或完全可信输入源）、`WebView.clearCache()` 与服务端 `no-store` 标头（Android 4.4 / API 19 以下 `webkit` 存在已知漏洞需独立更新安全 `Provider`）。
  * **IPC 身份与权限重委托校验**：`<service android:exported="false">`、`<permission android:protectionLevel="signature">`、`checkCallingPermission()`、`clearCallingIdentity()` / `restoreCallingIdentity()`（严禁混淆服务端权限与客户端权限）、显式 `Intent` 替代隐式 `bindService()`（API 21+ 强制拦截隐式绑定）。
  * **ContentProvider 精细化访问控制**：禁用 `MODE_WORLD_WRITEABLE` 与 `MODE_WORLD_READABLE`，使用参数化 `query()` / `update()` / `delete()` 防范 SQL 注入，通过 `FLAG_GRANT_READ_URI_PERMISSION`、`FLAG_GRANT_WRITE_URI_PERMISSION` 与 `<grant-uri-permission>` 收窄临时 URI 授权范围。
  * **凭据与身份防线体系**：Jetpack `Credential Manager`（统一通行密钥、密码与联合登录）叠加 `生物识别验证`（指纹/人脸）、`AccountManager` 校验 `CREATOR` 与 `checkSignatures()`、`KeyStore` 密钥存储、`SecureRandom` 初始化 `KeyGenerator`（256/128 位 AES、224/256 位 EC、GCM 或 CBC/CTR + HMAC-SHA-256/512）。
  * **通信与日志最小化**：用 `HttpsURLConnection` 或配置主机名校验的 `SSLSocket` 替代明文 HTTP，用 `Firebase Cloud Messaging (FCM)` 替代未加密且可被 `READ_SMS` 截获的短信指令通道，禁用 `localhost` / `INADDR_ANY` 套接字充当 IPC，禁止向共享系统日志（`READ_LOGS` 可读）写入个人敏感信息。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [安全准则 | Security - Android Developers](https://developer.android.com/privacy-and-security/security-tips?hl=zh-cn)
