# [事件] Android官方Unsafe HostnameVerifier规范（2026-10更新）披露跳过X.509主机名校验致本地VPN与代理无感中间人窃密

* **攻击类型**：TLS/SSL X.509 证书主机名校验绕过（`HostnameVerifier` 弱实现与 `SSLSession#isValid` 误用）导致的本地或远端网络中间人（MitM）流量窃密（OWASP `MASVS-CODE: Code Quality`）
* **活跃时间与地区**：Android Developers 官方安全风险规范于 2026 年 10 月更新（追踪记录时间：`2026-10`） · 全球范围（影响自定义不安全 `HostnameVerifier` 或手写 TLS/SSL 证书校验逻辑的 Android 应用）
* **涉事软件与样本**：涉事系统接口与检测组件：`javax.net.ssl.HostnameVerifier`（`verify` 方法恒返回 `true` 或仅比对证书哈希而跳过 X.509 主机名校验的实现）、`SSLSession#isValid`；Android Lint 静态检查规则：`AllowAllHostnameVerifierDetector`；官方推荐替代配置：`NetworkSecurityConfig.xml`。本案无关联具体恶意软件家族或本地样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标应用引入弱 `HostnameVerifier` 或误用 `SSLSession#isValid`

* **行为序列与强迫交互**：
  1. 正常情况下，`HostnameVerifier` 负责核验服务器证书中的主机名（hostname）是否与客户端试图连接的服务器主机名一致。
  2. 部分 Android 应用在代码中自定义了不安全的 `HostnameVerifier` 实现：例如使 `verify` 方法始终返回 `true`（从而无条件信任任意主机名），或调用了跳过 X.509 证书主机名校验而仅校验了证书哈希的函数。
  3. 另一常见开发误区是误以为 `SSLSession#isValid` 执行了与安全性相关的验证；事实上该方法仅用于检查会话是否有效以及是否可用于恢复或加入（resuming or joining），完全不验证会话的安全性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：本地或远端中间人网络位置就绪

* **行为序列与强迫交互**：
  1. 处于本地网络路径（如通过本地代理、VPN 服务或同网段中间节点）或远端网络链路中的攻击者，切入受害应用与目标服务端之间的通信路径，具备拦截并代答 TLS 握手请求的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：呈递非目标主机证书并无告警穿透校验

* **行为序列与强迫交互**：
  1. 当存在缺陷的 Android 应用发起 HTTPS/TLS 连接时，网络攻击者向客户端响应伪造服务端身份的 TLS 握手与证书。
  2. 由于目标应用的 `HostnameVerifier` 未正确比对证书主机名与请求主机名，客户端直接跳过或错误通过主机名校验，在无安全阻断或告警的情况下建立连接并信任该恶意节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：中间人（MitM）解密截获敏感网络数据与服务凭据

* **行为序列与强迫交互**：
  1. 受害应用误将攻击者当作合法服务器，通过已建立的中间人信道直接向外发送明文业务载荷。
  2. 攻击者截获该应用在网络流量中暴露的敏感内容，实际影响范围取决于流量载荷，通常涵盖个人身份信息（PII）、隐私数据、敏感会话值（sensitive session values）以及业务服务凭据（service credentials）等。
  3. 针对该风险面，Android 官方明确规定 `HostnameVerifier` 类已被 `NetworkSecurityConfig` 取代，所有生产、测试、调试及开发阶段的连接均应通过 `NetworkSecurityConfig.xml` 统一管理，避免手写自定义 TLS/SSL 证书验证代码，并可配合 `AllowAllHostnameVerifierDetector` 检出 `verify` 恒返回 `true` 的实现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unsafe HostnameVerifier | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-hostname)
