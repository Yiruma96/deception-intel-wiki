# [事件] Android官方OWASP MASVS应用安全风险全景目录（2026-11更新）系统映射StrandHogg、Tapjacking、动态加载与跨包权限交互基线

* **攻击类型**：Android 多维交互与权限安全风险目录（涵盖平台组件交互劫持、界面覆盖点按劫持、动态代码加载、存储越权与敏感数据暴露）
* **活跃时间与地区**：2026-11（原档案追踪更新于 2026-11-16） · 全球 · 官方指南共按 OWASP MASVS 五大控制域系统归类 44 项应用安全风险条目（`MASVS-STORAGE` 6 项、`MASVS-CRYPTO` 3 项、`MASVS-NETWORK` 3 项、`MASVS-PLATFORM` 15 项、`MASVS-CODE` 17 项），未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：官方指南涉及的 Android 平台与安全控制机制包括：`MASVS-PLATFORM` 域（`StrandHogg Attack / Task Affinity Vulnerability`、`Tapjacking`、`Implicit Intent hijacking`、`Pending Intents`、`Sender of Pending Intents`、`Intent redirection`、`Sticky Broadcasts`、`Content resolvers`、`Insecure API usage`、`Insecure broadcast receivers`、`Permission-based access control to exported components`、`Unsafe use of deep links`、`WebView – Native bridges`、`android:debuggable`、`android:exported`）、`MASVS-STORAGE` 域（`Improperly Exposed Directories to FileProvider`、`Log Info Disclosure`、`Path traversal`、`Sensitive Data Stored in External Storage`、`WebViews – Unsafe File Inclusion`、`Zip Path Traversal`）、`MASVS-CODE` 域（`Cross-App Scripting`、`Custom Permissions`、`createPackageContext`、`Dynamic code loading`、`Improperly trusting ContentProvider-provided filename`、`Insecure API or Library`、`Insecure Machine-to-Machine communication setup`、`Security best practices for backups`、`Secure Clipboard Handling`、`SQL injection`、`Test/Debug Features`、`Unsafe Deserialization`、`Unsafe HostnameVerifier`、`Unsafe X509TrustManager`、`Use of native code`、`XML External Entities Injection`、`Webviews - Unsafe URI Loading`）、`MASVS-CRYPTO` 域（`Broken or risky cryptographic algorithm`、`Hardcoded Cryptographic Secrets`、`Weak PRNG`）及 `MASVS-NETWORK` 域（`Cleartext communications`、`Insecure DNS Setup`、`Unsafe Download Manager`）；未披露具体恶意样本包名、钓鱼域名、C2 或 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：组件暴露与交互攻击面构造

* **行为序列与强迫交互**：
  1. 恶意应用或存在安全缺陷的宿主应用在开发与打包阶段暴露跨应用交互入口，典型风险包括在 `MASVS-PLATFORM` 下错误配置 `android:exported`、`android:debuggable`、缺少基于权限的导出组件访问控制、不安全的广播接收器与深层链接（Deep Links），以及 `WebView` 原生桥接接口暴露。
  2. 在 `MASVS-CODE` 与 `MASVS-STORAGE` 层面，应用可能引入弱自定义权限（Custom Permissions）、危险的 `createPackageContext` 调用、动态代码加载（Dynamic Code Loading）、未隔离的剪贴板处理（Clipboard Handling）或 `FileProvider` 目录过度暴露，为无常规弹窗或低阻力越权创造前置条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：界面劫持与跨组件意图诱导

* **行为序列与强迫交互**：
  1. 在图形界面与任务栈交互层面，攻击者利用 `Tapjacking`（点按劫持）通过悬浮层或界面遮挡诱骗用户在不知情状态下点击敏感按钮或授权操作，或利用 `StrandHogg Attack / Task Affinity Vulnerability`（任务亲和性劫持）冒充目标应用界面截获用户交互。
  2. 在跨应用通信层面，攻击者借助 `Implicit Intent hijacking`（隐式意图劫持）、`Intent redirection`（意图重定向）、`Pending Intents` 缺陷及 `Sticky Broadcasts`（粘性广播）诱导宿主应用或系统组件执行非预期动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：动态载荷加载与外部通信绕过

* **行为序列与强迫交互**：
  1. 为规避静态检测或扩展后续恶意能力，攻击链常结合 `Dynamic code loading`（动态代码加载）与 `Use of native code` 在运行时引入外部代码，或利用 `Unsafe Download Manager`、`Cleartext communications`、`Insecure DNS Setup`、`Unsafe HostnameVerifier` 及 `Unsafe X509TrustManager` 实施中间人劫持与远程载荷投递。
  2. 同时利用 `Webviews - Unsafe URI Loading`、`WebViews – Unsafe File Inclusion` 与 `Cross-App Scripting` 突破沙箱边界，将网页侧脚本或恶意 URI 映射至本地组件执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨边界数据窃取与权限滥用收割

* **行为序列与强迫交互**：
  1. 攻击者利用 `Path traversal`、`Zip Path Traversal`、`Sensitive Data Stored in External Storage`、`Log Info Disclosure`、`SQL injection` 及不安全备份配置读取或篡改本地敏感文件与凭据。
  2. 结合 `Hardcoded Cryptographic Secrets`、`Broken or risky cryptographic algorithm`、`Weak PRNG` 与 `Insecure API usage` 缺陷，攻击者可进一步提取硬编码密钥、接管会话或利用跨包权限交互完成端侧敏感资产收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mitigate security risks in your app (OWASP MASVS Index) - Android Developers](https://developer.android.com/privacy-and-security/risks)
