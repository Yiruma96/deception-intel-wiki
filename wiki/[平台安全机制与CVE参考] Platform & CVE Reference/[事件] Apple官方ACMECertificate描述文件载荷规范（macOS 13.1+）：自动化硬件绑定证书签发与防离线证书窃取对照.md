# [事件] Apple官方ACMECertificate描述文件载荷规范（macOS 13.1+）：自动化硬件绑定证书签发与防离线证书窃取对照

* **攻击类型**：高危权限诱导 / 描述文件（`.mobileconfig`）载荷滥用风险与硬件绑定防离线证书窃取对照机制
* **活跃时间与地区**：macOS 13.1+、iOS 16+、iPadOS 16+、tvOS 16+、visionOS 1+、watchOS 10+（其中 `HardwareBound: true` 与 `Attest: true` 对 macOS 14 及 Apple silicon / T2 芯片有明确硬件约束） · 全球 · Apple 开发者官方文档规范（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：描述文件载荷类型为 `com.apple.security.acme`（`ACMECertificate`）；支持设备通道（iOS、macOS、Shared iPad、tvOS、visionOS、watchOS）与用户通道（macOS），且允许手动安装（`Allow manual install`），无需设备监管（`Requires supervision: N/A`）或用户批准的 MDM（`Requires user-approved MDM: N/A`）；核心配置属性包括 `DirectoryURL`、`ClientIdentifier`、`HardwareBound`、`Attest`、`KeyIsExtractable`、`AllowAllAppsAccess`、`KeyType`（`RSA` / `ECSECPrimeRandom`）、`KeySize`、`Subject`、`SubjectAltName`、`ExtendedKeyUsage`、`UsageFlags`；文档示例载荷标识符为 `com.example.myprofile` / `com.example.myacmepayload`，示例端点为 `https://acme.example.com/acme`、`site.example.com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传统静态证书窃密对照与未知描述文件手动投递风险

* **行为序列与强迫交互**：
  1. 在传统企业部署场景中，终端依赖静态分发 PKCS#12 客户端证书并存入钥匙串，macOS 窃密木马可在诱骗用户输入钥匙串密码后将私钥连同证书打包导出并离线复用，从而实现跨设备横向移动。
  2. 为阻断离线盗证，Apple 自 macOS 13.1 与 iOS 16 起引入 `com.apple.security.acme` 载荷；然而由于 `ACMECertificate` 的档案可用性规范明确允许手动安装（`Allow manual install: iOS, macOS, tvOS, visionOS, watchOS`）且无需设备监管或用户批准 MDM，在端侧安全对抗中，攻击者亦可能向未受管 Mac 投递夹带外部恶意 `DirectoryURL` 的未知 `.mobileconfig` 描述文件并诱导用户手动安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：触发密钥生成并向指定 ACME DirectoryURL 发起新订单请求

* **行为序列与强迫交互**：
  1. 描述文件在终端生效后，设备首先依据载荷中的 `KeyType`（`RSA` 或 `ECSECPrimeRandom`）、`KeySize` 与 `HardwareBound` 字段在本地生成非对称密钥对。
  2. 随后设备直接与载荷指定的 HTTPS 端点 `DirectoryURL` 通信，以 `ClientIdentifier` 作为 `permanent-identifier` 向 ACME 服务端请求新的证书订单（new order）；若该 `DirectoryURL` 指向攻击者控制的未知外部 ACME 服务器，则设备会主动向陌生端点发起注册与交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：响应 device-attest-01 质询与 WebAuthn 设备属性证明交互

* **行为序列与强迫交互**：
  1. ACME 服务端返回类型为 `device-attest-01` 的质询（challenge）。若载荷将 `Attest` 设为 `true`（需同时满足 `HardwareBound` 为 `true`，且在 Mac 上需 Apple silicon 芯片与 macOS 14+ 支持，T2 芯片将忽略 `Attest`，T1 及更早芯片必须设为 `false`），设备会请求针对密钥与设备属性的证明（attestation）。
  2. 设备通过 WebAuthn attestation statement 回复 `device-attest-01` 质询（其中新鲜度代码 OID 为质询 `token` 的 SHA-256 哈希，证明内容遵循 `DevicePropertiesAttestation` 规范），并提交匹配该密钥的证书签名请求（CSR，包含 `ClientIdentifier`、`Subject`、`SubjectAltName`、`UsageFlags` 与 `ExtendedKeyUsage`）。若由恶意描述文件发起，此阶段可将受控设备的硬件与属性证明或唯一标识符暴露给外部恶意 ACME 端点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：证书身份落地钥匙串与私钥可导出性/全应用访问权限边界

* **行为序列与强迫交互**：
  1. ACME 服务端签发客户端证书后，设备将生成的身份凭证存储至本地钥匙串，其他载荷可通过 `PayloadUUID` 引用该身份凭证。
  2. 在防盗证加固配置下，若设置 `HardwareBound: true`（macOS 14 on Apple silicon / T2，搭配 `ECSECPrimeRandom` 256 或 384 位密钥），私钥由安全隔区（Secure Enclave）生成并与系统密钥加密绑定，系统无法导出私钥；在 macOS 13.1+ 中还可将 `KeyIsExtractable` 设为 `false`（默认值为 `true`）以将私钥标记为“不可提取（non-extractable）”，并保持 `AllowAllAppsAccess` 为默认值 `false`。
  3. 反之，若未知或恶意 `.mobileconfig` 载荷将 `AllowAllAppsAccess` 显式设为 `true` 或保留 `KeyIsExtractable` 默认值 `true`、`HardwareBound` 设为 `false`，则本机所有应用均可访问对应私钥并可能提取密钥，或使设备被绑定至攻击者控制的证书基础设施用于指纹追踪与隐蔽网络接入认证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键载荷字段安全约束对照（源自 Apple 官方规范）**：
  * `PayloadType`：固定为 `com.apple.security.acme`。
  * `DirectoryURL`（必填）：ACME 服务器目录地址，必须使用 `https` 协议，是识别未知外部服务器注册的核心审计锚点。
  * `ClientIdentifier`（必填）：设备唯一标识字符串，官方文档注明若被攻击者截获则其作为信任依据的指示强度较弱。
  * `HardwareBound`（必填）：设为 `true` 时由安全隔区生成密钥并与系统密钥加密绑定、禁止系统导出；此时 `KeyType` 必须为 `ECSECPrimeRandom` 且 `KeySize` 须为 `256` 或 `384`。
  * `KeyIsExtractable`（macOS 13.1+，默认 `true`）：仅当显式设为 `false` 时才在钥匙串中标记为“non-extractable”。
  * `AllowAllAppsAccess`（macOS 13.1+，默认 `false`）：若设为 `true`，设备上的所有应用程序均可访问该私钥。
  * `UsageFlags`：位掩码字段，`0x01` 表示数字签名，`0x04` 表示加密（示例中使用 `5` 即两者兼备）。

* **Apple 官方示例 `.mobileconfig` XML Plist 载荷**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>ClientIdentifier</key>
            <string>this is an identifier</string>
            <key>ExtendedKeyUsage</key>
            <array>
                <string>1.3.6.1.5.5.7.3.2</string>
            </array>
            <key>HardwareBound</key>
            <true/>
            <key>KeySize</key>
            <integer>384</integer>
            <key>KeyType</key>
            <string>ECSECPrimeRandom</string>
            <key>UsageFlags</key>
            <integer>5</integer>
            <key>PayloadIdentifier</key>
            <string>com.example.myacmepayload</string>
            <key>PayloadType</key>
            <string>com.apple.security.acme</string>
            <key>PayloadUUID</key>
            <string>cbdc6238-feec-4171-878d-34e576bbb813</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
            <key>Subject</key>
            <array>
                <array>
                    <array>
                        <string>C</string>
                        <string>US</string>
                    </array>
                </array>
                <array>
                    <array>
                        <string>O</string>
                        <string>Example Inc.</string>
                    </array>
                </array>
                <array>
                    <array>
                        <string>1.2.840.113635.100.6.99999.99999</string>
                        <string>test custom OID value</string>
                    </array>
                </array>
            </array>
            <key>SubjectAltName</key>
            <dict>
                <key>dNSName</key>
                <string>site.example.com</string>
            </dict>
            <key>DirectoryURL</key>
            <string>https://acme.example.com/acme</string>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>ACME</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>ce876f81-abf0-46f9-9e68-9b3a7ede8097</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ACMECertificate | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/acmecertificate)
