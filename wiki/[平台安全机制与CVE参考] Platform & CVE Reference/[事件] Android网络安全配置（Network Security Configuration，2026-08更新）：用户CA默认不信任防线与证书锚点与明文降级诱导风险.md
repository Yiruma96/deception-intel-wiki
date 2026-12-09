# [事件] Android网络安全配置（Network Security Configuration，2026-08更新）：用户CA默认不信任防线与证书锚点与明文降级诱导风险

* **攻击类型**：网络安全策略降级与中间人窃密风险面（Android Network Security Configuration 放宽用户级 CA 信任、明文 HTTP 放行、调试配置残留与证书锁定过期导致的 HTTPS 流量劫持诱导）
* **活跃时间与地区**：2016–2026 年持续演进（涵盖 Android 6.0 API 23 至 2026 年 Android 17 API 37 策略变更：API 24 起默认不再信任用户安装 CA；API 28 起默认禁用明文流量；Android 16 API 36 引入可选择启用的证书透明度 Certificate Transparency；Android 17 API 37 默认启用 CT 与 Encrypted Client Hello ECH RFC 9849，并为 `localhost` 引入隐式放宽规则） · 全球 Android 生态
* **涉事软件与样本**：核心配置载体与机制：`AndroidManifest.xml` 中 `<application android:networkSecurityConfig="@xml/network_security_config">`、`res/xml/network_security_config.xml`（包含 `<base-config>`、`<domain-config>`、`<debug-overrides>`、`<trust-anchors>`、`<certificates>`、`<pin-set>`、`<certificateTransparency>`、`<domainEncryption>`）；相关运行时接口：`NetworkSecurityPolicy.isCleartextTrafficPermitted()`、`InetAddress.isLoopback()`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标应用安全策略降级与配置薄弱点定位

* **行为序列与强迫交互**：
  1. 在标准 Android 平台演进下，面向 Android 7.0（API 24）及更高版本的应用在 `<base-config>` 默认仅信任系统预置 CA（`src="system"`），面向 Android 9（API 28）及更高版本的应用默认禁用明文流量（`cleartextTrafficPermitted="false"`）。
  2. 然而，当攻击者面对以下四类存在策略放宽或历史兼容的应用时，即可打开端侧流量劫持通道：（a）目标 API 低于 24（API ≤ 23 默认同时信任 `src="system"` 与 `src="user"`）或低于 28（API ≤ 27 默认 `cleartextTrafficPermitted="true"`）；（b）开发者在 `res/xml/network_security_config.xml` 的 `<base-config>` 或 `<domain-config>` 中显式配置 `<certificates src="user"/>` 或 `cleartextTrafficPermitted="true"`；（c）带有 `android:debuggable="true"` 且包含 `<debug-overrides>` 的非发布态包意外流出（正常应用商店会拦截 `debuggable` 包，而侧载渠道可能绕过）；（d）配置了 `overridePins="true"` 或已超过 `expiration="yyyy-MM-dd"` 时限的 `<pin-set>`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导安装用户级 CA 证书或接入非可信明文网络

* **行为序列与强迫交互**：
  1. 针对显式信任或默认信任用户级 CA 仓库的通道，攻击者或社工话术（如假冒企业 Wi-Fi 认证、客服抓包排查或插件配置引导）诱骗受害者在系统安全设置中手动导入自签恶意 CA 证书，并配合代理或本地流量转发介入 TLS 握手。
  2. 针对开启 `cleartextTrafficPermitted="true"` 的应用或特定域名规则，攻击者无需受害者安装任何证书，只需将目标置于恶意无线热点或劫持链路中即可直接捕获未加密 HTTP 请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：平台默认防线拦截与异常配置放行边界触发

* **行为序列与强迫交互**：
  1. 当流量经过遵守 Android 7.0+ 与 Android 9+ 默认安全基线的高敏应用（未额外声明信任 `user` 且禁止明文）时，系统网络栈直接拒绝用户手动安装的自签 CA 证书并阻断未加密连接，传统“装根证书 + 挂代理”对高版本主流金融 App 失效。
  2. 但在放宽配置的薄弱应用上，配置继承机制（特定 `<domain-config>` 覆盖 `<base-config>` 最长匹配域规则）生效：一旦匹配规则包含 `src="user"`，不仅该恶意用户 CA 可签发任意伪造服务端证书通过校验，系统还将同时自动跳过该连接的证书透明度（CT）校验（Android 文档明确指出使用自定义或 `"user"` 信任锚点时默认不执行 CT 验证，除非显式声明 `<certificateTransparency enabled="true"/>`）；若同时开启 `overridePins="true"`，还会一并绕过 `<pin-set>` 公钥锁定防护。
  3. 此外，在 Android 17（API 37）及更高版本中，若未对 `localhost`、`ip6-localhost` 或回环 IP（`InetAddress.isLoopback()` 为 `true`，如 `127.0.0.1`、`[::1]`）显式定义配置，系统将应用隐式规则：允许明文流量、不强制 CT 校验且不强制证书锁定（仅信任锚点仍委托给 `<base-config>`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：TLS 会话解密、降级通信与凭据截获

* **行为序列与强迫交互**：
  1. 恶意证书被薄弱应用的 TLS 栈接受后，中间人完成“客户端—中间人”与“中间人—真实服务器”的双段解密转发，或直接记录 `cleartextTrafficPermitted="true"` 放行的明文请求。
  2. 攻击者静默窃取会话令牌、登录凭据及 API 返回的敏感业务数据，并在必要时篡改服务端下发内容实施进一步交互欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 入口声明（`AndroidManifest.xml`）**：

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest ...>
    <application android:networkSecurityConfig="@xml/network_security_config" ...>
        ...
    </application>
</manifest>
```

* **不同 API 级别的系统默认 `<base-config>` 安全基线（静默降级审计对照）**：

```xml
<!-- Android 9 (API 28) 及以上默认配置：禁用明文，仅信系统 CA -->
<base-config cleartextTrafficPermitted="false">
    <trust-anchors>
        <certificates src="system" />
    </trust-anchors>
</base-config>

<!-- Android 7.0 (API 24) - 8.1 (API 27) 默认配置：允许明文，仅信系统 CA -->
<base-config cleartextTrafficPermitted="true">
    <trust-anchors>
        <certificates src="system" />
    </trust-anchors>
</base-config>

<!-- Android 6.0 (API 23) 及以下默认配置：允许明文，同时信任系统 CA 与用户安装 CA -->
<base-config cleartextTrafficPermitted="true">
    <trust-anchors>
        <certificates src="system" />
        <certificates src="user" />
    </trust-anchors>
</base-config>
```

* **高危放宽与降级配置特征（审计重点识别模式）**：

```xml
<!-- 危险模式 1：全局或按域名放开明文 HTTP 流量 -->
<network-security-config>
    <base-config cleartextTrafficPermitted="true" />
</network-security-config>

<!-- 危险模式 2：显式信任 user CA 或开启 overridePins 绕过证书锁定（debug-overrides 内默认为 true） -->
<trust-anchors>
    <certificates src="system" />
    <certificates src="user" overridePins="true" />
</trust-anchors>

<!-- 危险模式 3：Android 16/17 显式关闭证书透明度（CT）或 Encrypted Client Hello（ECH） -->
<domain-config>
    <domain includeSubdomains="true">secure.example.com</domain>
    <certificateTransparency enabled="false"/>
    <domainEncryption mode="disabled"/>
</domain-config>

<!-- 危险模式 4：过期的证书锁定窗口（到期后 pinning 自动失效） -->
<pin-set expiration="2018-01-01">
    <pin digest="SHA-256">7HIpactkIAq2Y49orFOOQKurWxmmSFZhBCoQYcRhJ3Y=</pin>
    <pin digest="SHA-256">fwza0LRMXouZHRC8Ei+4PyuldPDcf3UKgO/04cDM1oE=</pin>
</pin-set>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Network security configuration - Android Developers](https://developer.android.com/privacy-and-security/security-config)
