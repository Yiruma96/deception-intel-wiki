# [事件] Apple官方ExtensibleSingleSignOn（PlatformSSO与通配域名劫持）描述文件载荷规范：企业单点登录劫持与静默注册诱导边界

* **攻击类型**：高危权限诱导 / 企业单点登录描述文件劫持（通过恶意配置描述文件内嵌 `com.apple.extensiblesso` 载荷，利用 `Credential` 前导点号通配子域名匹配规则或 `Redirect` 身份提供商 URL 重定向，以及 `PlatformSSO` 静默注册令牌劫持企业认证请求）
* **活跃时间与地区**：涵盖 `iOS 13.0+`、`iPadOS 13.0+`、`Mac Catalyst 13.0+`、`macOS 10.15+`（`PlatformSSO` 为 `macOS 13+` / `14+`）及 `visionOS 1.1+` · 全球范围（信源为 Apple Developer 官方设备管理载荷规范文档，未披露单一案件发案数、感染量或涉案金额）
* **涉事软件与样本**：涉及 Apple 官方描述文件载荷 `com.apple.extensiblesso`（`ExtensibleSingleSignOn` 及其子字典 `ExtensibleSingleSignOn.PlatformSSO`、`ExtensibleSingleSignOn.ExtensionData`），关键字段包括 `Type`（`Credential` / `Redirect`）、`Hosts`、`URLs`、`ExtensionIdentifier`、`TeamIdentifier`、`Realm`、`RegistrationToken`、`ScreenLockedBehavior`（`Cancel` / `DoNotHandle`）及 `DeniedBundleIdentifiers`；诱骗载体为伪装成“修复企业单点登录/升级 Platform SSO”的恶意 `.mobileconfig` 配置描述文件及关联 SSO App 扩展（原文未披露具体恶意样本哈希、TeamID 或控制端域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以企业 IT 运维升级名义投递恶意单点登录描述文件

* **行为序列与强迫交互**：
  1. 本条目依据 Apple Developer 官方《ExtensibleSingleSignOn》设备管理规范并结合企业身份认证劫持场景梳理，原文未披露具体实案受害者或特定欺诈文本。
  2. 攻击者针对企业 Mac 或移动端员工发起仿冒 IT 运维钓鱼，分发伪装为“修复企业单点登录”或“升级 Platform SSO”的恶意配置描述文件（`.mobileconfig`），并可能诱导用户安装配合该载荷运行的第三方宿主应用（内含 SSO App Extension）。
  3. 官方 Profile 可用性规范显示，`com.apple.extensiblesso` 载荷支持设备通道（`iOS`、`macOS`、`visionOS`）、用户通道（`macOS 11+`、`Shared iPad`）及 User Enrollment，但在 `macOS` 上明确标注 `Allow manual install: N/A` 且 `Requires user-approved MDM: macOS`，即合规下发依赖经用户批准的 MDM 通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：配置前导点号通配域名、Redirect URL 或静默注册令牌

* **行为序列与强迫交互**：
  1. 攻击者在描述文件的 `PayloadContent` 中声明 `PayloadType` 为 `com.apple.extensiblesso`，并通过必需字段 `ExtensionIdentifier`（执行 SSO 的 App 扩展 Bundle ID）及 `TeamIdentifier`（`macOS` 系统强制校验此字段，其他平台忽略）绑定攻击者控制的扩展组件。
  2. 根据 `Type` 字段取值，载荷可构造两种劫持路径：
     - **`Credential` 模式**：通过必需的 `Hosts` 数组指定拦截目标主机或域名（系统不区分大小写且要求各扩展 SSO 载荷的域名唯一）。官方文档特别注明：**以 `"."` 开头的域名作为通配符后缀匹配目标域名的全部子域名**（例如 `.com.example.com`），否则必须精确匹配；
     - **`Redirect` 模式**：忽略 `Hosts` 与 `Realm`，通过必需的 `URLs` 数组指定以 `http://` 或 `https://` 开头的身份提供商（IdP）URL 前缀（不区分大小写，禁止查询参数与 URL 片段，且要求所有已安装载荷的 URL 唯一），将企业 IdP 认证重定向至攻击者控制的端点。
  3. 面向 `macOS 13+` / `14+` 设备，载荷还可在 `Type` 设为 `Redirect` 时配置 `PlatformSSO` 字典，并携带 `RegistrationToken`（在 `PlatformSSO` 的 `AuthenticationMethod` 非空时使用）实现与身份提供商的**静默注册**（silent registration）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导批准受管描述文件安装并绕过锁屏限制

* **行为序列与强迫交互**：
  1. 受害者在钓鱼指引下批准安装流氓 MDM 描述文件并在系统设置输入密码授权后，恶意 `com.apple.extensiblesso` 载荷即在目标设备上激活（系统允许同时存在多个不冲突域名的扩展 SSO 载荷）。
  2. 攻击者还可通过 `DeniedBundleIdentifiers`（`iOS 15+` / `macOS 12+`）排除特定安全校验客户端，并利用 `ScreenLockedBehavior`（默认为 `Cancel`；若设为 `DoNotHandle`，锁屏时的认证请求将跳过 SSO 继续执行，且对 `userInterfaceEnabled` 为 `false` 或后台 `URLSession` 请求不生效）调控认证触发条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默劫持企业 SaaS 与内网认证流收割凭据及安全校验边界

* **行为序列与强迫交互**：
  1. 配置生效后，员工后续在设备上访问企业云盘、邮件或内网 SaaS 服务时，命中 `Hosts` 通配域名或 `URLs` IdP 前缀的 SSO 认证请求即被系统自动路由至恶意扩展或钓鱼身份验证端点，导致企业账号口令、Kerberos/OpenID 凭据与会话令牌被静默收割。
  2. 端侧安全检测应对非官方受控企业 MDM 通道下发、或违规试图落地的含 `com.apple.extensiblesso` / `PlatformSSO` 载荷的描述文件，执行域名归属与 `TeamIdentifier` / `ExtensionIdentifier` 白名单强校验并予以阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方描述文件载荷字段规范（`com.apple.extensiblesso`）**：
  * **核心属性约束**：
    * `Type`（必需，`string`）：`Credential` 或 `Redirect`。
    * `ExtensionIdentifier`（必需，`string`）：执行 SSO 的 App Extension Bundle ID。
    * `TeamIdentifier`（`macOS 10.15+` 必需，`string`）：App 扩展所属开发者 Team ID。
    * `Hosts`（`[string]`，`Credential` 必需）：不区分大小写匹配；**前导 `"."` 匹配所有子域**，且所有已安装载荷的域名必须唯一。
    * `URLs`（`[string]`，`Redirect` 必需）：必须以 `http://` 或 `https://` 开头，不允许带查询参数或片段，且在所有已安装载荷中唯一。
    * `PlatformSSO`（`macOS 14+`）：要求 `Type` 为 `Redirect`；搭配 `RegistrationToken`（`macOS 13+`）在 `PlatformSSO.AuthenticationMethod` 非空时向 IdP 静默注册。
* **Apple 官方 Profile XML 示例（`com.apple.extensiblesso`）**：

```xml
<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>ExtensionData</key>
            <dict>
                <key>useSiteAutoDiscovery</key>
                <true/>
            </dict>
            <key>ExtensionIdentifier</key>
            <string>com.example.com</string>
            <key>TeamIdentifier</key>
            <string>RandomTeamID</string>
            <key>Hosts</key>
            <array>
                <string>.com.example.com</string>
            </array>
            <key>Realm</key>
            <string>COM.URL.COM</string>
            <key>Type</key>
            <string>Credential</string>
            <key>PayloadIdentifier</key>
            <string>com.example.myessopayload</string>
            <key>PayloadType</key>
            <string>com.apple.extensiblesso</string>
            <key>PayloadUUID</key>
            <string>dbed949d-39a2-440d-a84b-e0c825cdcb2e</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Extensible SSO</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>da3bbbec-a753-4aa7-aeae-a74b7a65c0b5</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ExtensibleSingleSignOn | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/extensiblesinglesignon)
