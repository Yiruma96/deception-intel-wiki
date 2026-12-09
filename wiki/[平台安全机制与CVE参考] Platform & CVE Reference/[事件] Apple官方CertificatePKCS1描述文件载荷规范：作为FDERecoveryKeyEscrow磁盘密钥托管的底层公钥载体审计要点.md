# [事件] Apple官方CertificatePKCS1描述文件载荷规范：作为FDERecoveryKeyEscrow磁盘密钥托管的底层公钥载体审计要点

* **攻击类型**：高危权限诱导 · Apple `.mobileconfig` 描述文件恶意配置诱骗（`com.apple.security.pkcs1` 与 `FDERecoveryKeyEscrow` 联动劫持 FileVault 磁盘恢复密钥）
* **活跃时间与地区**：规范披露与追踪整理至 2026-06（页面发布时间标注 `2026-12-07`） · 全球（支持 `iOS 4.0+`、`iPadOS 4.0+`、`Mac Catalyst 4.0+`、`macOS 10.7+`、`tvOS 9.0+`、`visionOS 1.0+`、`watchOS 3.0+`） · 暂无单独披露发案数或涉案金额统计
* **涉事软件与样本**：
  * **核心载荷类型**：`CertificatePKCS1`（`PayloadType`: `com.apple.security.pkcs1`），在 `macOS` 磁盘加密场景下与 `com.apple.security.FDERecoveryKeyEscrow`、`FDEFileVault` 同文件联动
  * **可用通道与安装属性**：设备通道（Device channel：`iOS, macOS, Shared iPad, tvOS, visionOS, watchOS`）、用户通道（User channel：`macOS`）；**允许手动安装**（Allow manual install：`iOS, macOS, tvOS, visionOS, watchOS`）；无需监督模式（Requires supervision：`N/A`）；无需用户批准的 MDM（Requires user-approved MDM：`N/A`）；允许用户注册（Allowed in user enrollment：`iOS, macOS, visionOS`）；允许多个载荷（Allow multiple payloads）
  * **关键载荷字段**：`PayloadCertificateFileName`（`string`，示例 `example-certificate.cer`）、`PayloadContent`（`data`，必填，Base64 编码证书二进制）、`PayloadDisplayName`、`PayloadIdentifier`、`PayloadUUID`（被 `FDERecoveryKeyEscrow` 的 `EncryptCertPayloadUUID` 引用）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意描述文件组装与合规伪装投递

* **行为序列与强迫交互**：
  1. 攻击者预先生成自控的非对称密钥对，并将公钥证书封装为 `com.apple.security.pkcs1`（`CertificatePKCS1`）载荷。
  2. 攻击者在同一 `.mobileconfig` 描述文件中同时打包 `com.apple.security.FDERecoveryKeyEscrow`（及 `FDEFileVault`）载荷，将 `EncryptCertPayloadUUID` 指向上述 `CertificatePKCS1` 载荷的 `PayloadUUID`，并将描述文件伪装成合法的合规配置或系统配置描述文件，投递给个人 `macOS` 用户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用允许手动安装特性诱导系统设置批准

* **行为序列与强迫交互**：
  1. 由于 Apple 官方规范明确 `CertificatePKCS1` 载荷支持 `Allow manual install`（包括 `macOS` 与 `iOS`），且 `Requires supervision` 与 `Requires user-approved MDM` 均为 `N/A`，攻击者无需预先部署企业 MDM 或取得受监管设备权限。
  2. 攻击者诱导目标 `macOS` 用户打开 `.mobileconfig` 文件，并前往“系统设置”手动批准安装该描述文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发 FileVault 加密并劫持恢复密钥

* **行为序列与强迫交互**：
  1. 一旦目标设备开启或触发 FileVault 全盘加密流程，macOS 会严格遵循同描述文件中 `FDERecoveryKeyEscrow` 载荷的 `EncryptCertPayloadUUID` 指向，调用内嵌 `CertificatePKCS1` 载荷所携带的公钥对 FileVault 个人恢复密钥（PRK）进行专属加密托管。
  2. 由于对应私钥完全掌握在描述文件作者手中，攻击者获得独占解密该磁盘恢复密钥的能力，从而形成对受害者整盘加密恢复凭证的高危密钥劫持风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`CertificatePKCS1` 描述文件（`.mobileconfig`）官方示例 XML Property List 结构**：
  * 核心识别字段为 `PayloadType` 等于 `com.apple.security.pkcs1`，内嵌 Base64 编码的 PKCS #1 格式证书 `PayloadContent`，并具备独立的 `PayloadUUID`（在联动劫持场景中会被同一描述文件内的 `FDERecoveryKeyEscrow` 载荷引用）。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>PayloadCertificateFileName</key>
            <string>example-certificate.cer</string>
            <key>PayloadContent</key>
            <data>
            MIIDXTCCAkWgAwIBAgIJAKoK/heBjcOuMA0GCSqGSIb3DQEBCwUAMEUxCzAJBgNV
            BAYTAkNBMRMwEQYDVQQIDApTb21lLVN0YXRlMSEwHwYDVQQKDBhJbnRlcm5ldCBX
            aWRnaXRzIFB0eSBMdGQwHhcNMjQwMTA1MjMwMDAwWhcNMjUwMTA1MjMwMDAwWjBF
            MQswCQYDVQQGEwJDQTETMBEGA1UECAwKU29tZS1TdGF0ZTEhMB8GA1UECgwYSW50
            ZXJuZXQgV2lkZ2l0cyBQdHkgTHRkMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIB
            CgKCAQEA3VoPN9PKUjKFLMwOge6+G/T8+J8vJKHjadgNkK5HKaVFxnC1JJ8FLZ2K
            7qtgzbhI8WnqK3r5PjM+ZA5k8sW8e7VhqYi2gDhNJqFRe4XKqL9U7LnG5i9jHHk1
            2nNSJd8HLZ8sW8e7VhqYi2gDhNJqFRe4XKqL9U7LnG5i9jHHk12nNSJd8HLZ8s7K
            qtgzbhI8WnqK3r5PjM+ZA5k8sW8e7VhqYi2gDhNJqFRe4XKqL9U7LnG5i9jHHk12
            nNSJd8HLZZ2K7qtgzbhI8WnqK3r5PjM+ZA5k8sW8e7VhqYi2gDhNJqFRe4XKqL9U
            7LnG5i9jHHk12nNSJd8HLZ8sW8e7VhqYi2gDhNJqFRQIDAQABo1AwTjAdBgNVHQ4E
            FgQUhKM6j7nHOBxp0eDe/N9vI4C/JM8wHwYDVR0jBBgwFoAUhKM6j7nHOBxp0eDe
            /N9vI4C/JM8wDAYDVR0TBAUwAwEB/zANBgkqhkiG9w0BAQsFAAOCAQEA2Z8B+vMT
            eW+/IEE8sJ8rI4w/b6VhW+j2R1L7R4m8tVz7qRxW2g3J8VzR8l1fYQ7p7R2kZ8u7
            5nR4gF8sJ8rI4w/b6VhW+j2R1L7R4m8tVz7qRxW2g3J8VzR8l1fYQ7p7R2kZ8u75
            nR4gF8sJ8rI4w/b6VhW+j2R1L7R4m8tVz7qRxW2g3J8VzR8l1fYQ7p7R2kZ8u75n
            R4gF8sJ8rI4w/b6VhW+j2R1L7R4m8tVz7qRxW2g3J8VzR8l1fYQ7p7R2kZ8u75nR
            4gF8sJ8rI4w==
            </data>
            <key>PayloadDisplayName</key>
            <string>CertificatePKCS1</string>
            <key>PayloadIdentifier</key>
            <string>com.example.mycertpkcs1payload</string>
            <key>PayloadType</key>
            <string>com.apple.security.pkcs1</string>
            <key>PayloadUUID</key>
            <string>72d2c549-2a97-4032-b818-d8ebf7cb88f2</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>CertificatePKCS1</string>
    <key>PayloadIdentifier</key>
    <string>com.example.profile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>d7d678c5-87ea-457d-82b9-25db21cd7868</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

* **静态共现审计特征**：
  * 单个未受信任来源的 `.mobileconfig` 中若同时包含 `com.apple.security.pkcs1` 与 `com.apple.security.FDERecoveryKeyEscrow`（或 `FDEFileVault`），且前者 `PayloadUUID` 被引用为加密恢复密钥的公钥载体，即构成高置信度磁盘恢复密钥劫持特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CertificatePKCS1 | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificatepkcs1)
