# [事件] Apple官方CertificateRoot MDM描述文件规范揭示恶意.mobileconfig植入受信任根证书实现全机HTTPS中间人窃密面

* **攻击类型**：高危权限诱导 · Apple `.mobileconfig` 描述文件恶意根证书植入（`com.apple.security.root` 配合代理配置实施全机 HTTPS 中间人解密窃密）
* **活跃时间与地区**：规范披露与追踪整理至 2026-06（页面发布时间标注 `2026-12-07`） · 全球（支持 `iOS 4.0+`、`iPadOS 4.0+`、`Mac Catalyst 4.0+`、`macOS 10.7+`、`tvOS 9.0+`、`visionOS 1.0+`、`watchOS 3.0+`） · 暂无单独披露发案数或涉案金额统计
* **涉事软件与样本**：
  * **核心载荷类型**：`CertificateRoot`（`PayloadType`: `com.apple.security.root`），常在恶意配置文件中与 HTTP 代理或 VPN 代理载荷捆绑分发
  * **可用通道与安装属性**：设备通道（Device channel：`iOS, macOS, Shared iPad, tvOS, visionOS, watchOS`）、用户通道（User channel：`macOS`）；**允许手动安装**（Allow manual install：`iOS, macOS, tvOS, visionOS, watchOS`）；无需监督模式（Requires supervision：`N/A`）；无需用户批准的 MDM（Requires user-approved MDM：`N/A`）；允许用户注册（Allowed in user enrollment：`iOS, macOS, visionOS`）；允许多个载荷（Allow multiple payloads）
  * **关键载荷字段**：`PayloadCertificateFileName`（`string`，示例 `CertificateRoot`）、`PayloadContent`（`data`，必填，Base64 编码根证书二进制）、`PayloadDescription`（示例 `"Adds Certificate Root"`）、`PayloadDisplayName`（示例 `"Example Root Certificate"`）、`PayloadIdentifier`（`com.example.mycertrootpayload`）、`PayloadUUID`（`6a20a2f5-97e5-4fd5-ac76-0d7708778e68`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：封装自签根证书与代理载荷并社工伪装分发

* **行为序列与强迫交互**：
  1. 在正常企业管理中，`CertificateRoot`（`com.apple.security.root`）用于向终端下发内部 PKI 根 CA 证书以支持内网 TLS 鉴权；但在恶意滥用场景中，攻击者将自控自签根 CA 证书的 Base64 二进制数据封装进 `CertificateRoot` 载荷，并与 HTTP 或 VPN 代理设置载荷捆绑打包进同一个 `.mobileconfig` 描述文件。
  2. 攻击者将该恶意 `.mobileconfig` 伪装成“免费VPN”、“Wi-Fi安全证书”、“网络加速”或“企业办公接入”配置文件，诱骗 `macOS` 或 `iOS` 用户下载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者将包含 `CertificateRoot` 与代理配置的恶意 `.mobileconfig` 文件伪装为「免费VPN」「Wi-Fi安全证书」「企业办公接入」或「网络加速/安全证书」，诱导用户下载安装。

#### 阶段 2：利用手动安装豁免诱导系统设置密码批准

* **行为序列与强迫交互**：
  1. Apple 官方规范确认 `CertificateRoot` 在 `macOS` 与 `iOS` 上均允许手动安装（`Allow manual install: iOS, macOS, tvOS, visionOS, watchOS`），且 `Requires supervision` 与 `Requires user-approved MDM` 均为 `N/A`，攻击者无需企业 MDM 监督权限即可完成部署。
  2. 攻击者引导受害者打开下载的 `.mobileconfig` 文件，并前往系统设置的“描述文件”页面输入设备锁屏密码或 `macOS` 管理员密码，点击批准完成描述文件安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导手动开启根证书“始终信任”

* **行为序列与强迫交互**：
  1. 仅安装描述文件后，攻击者进一步引导受害者在 `macOS`“钥匙串访问”（Keychain Access）或 `iOS`“证书信任设置”界面中，将刚植入的恶意根证书信任级别手动更改为“始终信任”（完全信任根证书）。
  2. 完成后，恶意自签根 CA 正式进入系统级受信任根证书锚点列表。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者进一步引导用户在「钥匙串访问」或系统「证书信任设置」中将刚安装的未知根证书设置为「始终信任」。

#### 阶段 4：全机 HTTPS 流量零告警中间人解密窃密

* **行为序列与强迫交互**：
  1. 借助同描述文件下发的代理节点配置与系统已信任的恶意根 CA，攻击者对受害者设备的全机网络请求进行流量劫持并动态签发任意域名的伪造叶子证书。
  2. 在浏览器与系统应用零证书安全告警的前提下，攻击者对网银、邮箱与云端管理后台等 HTTPS 加密会话实施全程中间人（MitM）解密，直接窃取明文账号密码与会话 Cookie。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`CertificateRoot` 描述文件（`.mobileconfig`）官方示例 XML Property List 结构**：
  * 核心识别字段为 `PayloadType` 等于 `com.apple.security.root`；Apple 官方文档给出的示例配置本身即以 SSL 抓包代理根证书（Charles Proxy）作为 Base64 `PayloadContent` 演示载体，直观体现了根证书描述文件与中间人解密代理的直接关联性。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>PayloadCertificateFileName</key>
            <string>CertificateRoot</string>
            <key>PayloadContent</key>
            <data>
            MIIFkjCCBHqgAwIBAgIGAVGFkFcjMA0GCSqGSIb3DQEBCwUAMIHN
            MV8wXQYDVQQDDFZDaGFybGVzIFByb3h5IEN1c3RvbSBSb290IENl
            cnRpZmljYXRlIChidWlsdCBvbiBHcmFoYW1zLU1hY0Jvb2stUHJv
            LmxvY2FsLCA4IERlYyAyMDE1KTEkMCIGA1UECwwbaHR0cDovL2No
            YXJsZXNwcm94eS5jb20vc3NsMREwDwYDVQQKDAhYSzcyIEx0ZDER
            MA8GA1UEBwwIQXVja2xhbmQxETAPBgNVBAgMCEF1Y2tsYW5kMQsw
            CQYDVQQGEwJOWjAeFw0wMDAxMDEwMDAwMDBaFw00NTAyMDQwNzA2
            NDdaMIHNMV8wXQYDVQQDDFZDaGFybGVzIFByb3h5IEN1c3RvbSBS
            b290IENlcnRpZmljYXRlIChidWlsdCBvbiBHcmFoYW1zLU1hY0Jv
            b2stUHJvLmxvY2FsLCA4IERlYyAyMDE1KTEkMCIGA1UECwwbaHR0
            cDovL2NoYXJsZXNwcm94eS5jb20vc3NsMREwDwYDVQQKDAhYSzcy
            IEx0ZDERMA8GA1UEBwwIQXVja2xhbmQxETAPBgNVBAgMCEF1Y2ts
            YW5kMQswCQYDVQQGEwJOWjCCASIwDQYJKoZIhvcNAQEBBQADggEP
            ADCCAQoCggEBALZ+RVqfvyCzq6/q+kS3BdntLhaJi22GlOoHyx4L
            qgZl7T+wjjZ8gdM6lIm6P7WiKN86tVEqP/7rH6m5t/3IHMnE279H
            N6NSsiAkCw8WQiMkqxxJj4bBhuUcNP84d9b2zTqUqAbklQCuy/DA
            /rxJqcsbvqkbToJA5bWBX0wrGlpXlGr5do/K5t7bxpERh6T/m7W6
            S4Gc7ad3+l6izeue+8M5onCqXyu9Xcj+3wrXmzcndlNCv4mMvHEj
            Rpun/k5ECPBqju6jDou3YMCVOGMaRNZPagk2s/rFykY6mUfYG9Nl
            XRHP7zvtlxWyocsP7MoiXF3RtKZ+/A58T3cOs9/ZsvMCAwEAAaOC
            AXQwggFwMA8GA1UdEwEB/wQFMAMBAf8wggEsBglghkgBhvhCAQ0E
            ggEdE4IBGVRoaXMgUm9vdCBjZXJ0aWZpY2F0ZSB3YXMgZ2VuZXJh
            dGVkIGJ5IENoYXJsZXMgUHJveHkgZm9yIFNTTCBQcm94eWluZy4g
            SWYgdGhpcyBjZXJ0aWZpY2F0GSBpcyBwYXJ0IG9mIGEgY2VydGlm
            aWNhdGUgY2hhaW4sIHRoaXMgbWVhbnMgdGhhdCB5b3UncmUgYnJv
            d3NpbmcgdGhyb3VnaCBDaGFybGVzIFByb3h5IHdpdGggU1NMIFBy
            b3h5aW5nIGVuYWJsZWQgZm9yIHRoaXMgd2Vic2l0ZS4gUGxlYXNl
            IHNlZSBodHRwOi8vY2hhcmxlc3Byb3h5LmNvbS9zc2wgZm9yIG1v
            cmUgaW5mb3JtYXRpb24uMA4GA1UdDwEB/wQEAwICBDAdBgNVHQ4E
            FgQUcc8I4xXSdaFRISmIwGeCqhY6nhwwDQYJKoZIhvcNAQELBQAD
            ggEBADBuM0VZmxjQejORsGewl0Oy3K/Lfm5+STHiZH+cWACIQF4K
            EUMuf13/Hxy9EZbtckgDyOlT4lMge7PKYw/qrVo2Zm4xj1cVOHef
            +H4jRwoQ7UZBUAQhsQDMow408F6A6UY/AGdIGcrUp/ulQmMNr5+6
            yTnzm1RiMjajpTi9oxxV+1oUVSIMu7nk9qFplbCjEPxU8UB2R0YV
            d2vhaEdrdq1LwGTWj5sJiVBaFdzIu/ABV+H2Frij2wASrv1JdR2b
            uDTfgTacGqkfm6ajIlF5JyqXe1ZlIb38mlelg5maZNPjsljvNQ+F
            SnOctNmcbAmvH9FxsQ/wYThbkYM63Dii9EQ=
            </data>
            <key>PayloadDescription</key>
            <string>Adds Certificate Root</string>
            <key>PayloadDisplayName</key>
            <string>Example Root Certificate</string>
            <key>PayloadIdentifier</key>
            <string>com.example.mycertrootpayload</string>
            <key>PayloadType</key>
            <string>com.apple.security.root</string>
            <key>PayloadUUID</key>
            <string>6a20a2f5-97e5-4fd5-ac76-0d7708778e68</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>CertificateRoot</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>6594337c-742b-4841-bbed-76d79cdef34e</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

* **静态审计关键组合**：
  * 未经企业受管 MDM 分发、允许用户手动安装的 `.mobileconfig` 若出现 `com.apple.security.root` 载荷，尤其是同时与 HTTP Proxy、VPN 或 DNS 代理配置载荷同包共现时，构成全机 HTTPS 中间人劫持的核心载体特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CertificateRoot | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificateroot)
