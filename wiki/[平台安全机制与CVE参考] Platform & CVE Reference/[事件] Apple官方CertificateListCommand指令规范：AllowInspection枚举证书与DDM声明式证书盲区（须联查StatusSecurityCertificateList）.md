# [事件] Apple官方CertificateListCommand指令规范：AllowInspection枚举证书与DDM声明式证书盲区（须联查StatusSecurityCertificateList）

* **攻击类型**：高危权限诱导 · Apple MDM 证书枚举指令滥用与 DDM 声明式证书审计盲区（恶意 MDM 情报摸底 / 未授权根证书隐蔽驻留）
* **活跃时间与地区**：规范披露与追踪整理至 2026-06（页面发布时间标注 `2026-12-07`） · 全球（覆盖 `iOS 4.0+`、`iPadOS 4.0+`、`Mac Catalyst 4.0+`、`macOS 10.7+`、`tvOS 9.0+`、`visionOS 1.1+`、`watchOS 10.0+`；其中 `iOS 15.0`–`15.4` 存在锁屏首次解锁前响应差异） · 暂无单独披露发案数或涉案金额统计
* **涉事软件与样本**：
  * **核心规范指令与端点**：`CertificateListCommand`（对象类型 `CertificateListCommand`、`CertificateListCommand.Command`，命令 `RequestType` 为 `CertificateList`）、Web 服务端点 `PUT https://yourmdmhost.example.com/mdm`（`Content-Type: application/x-apple-aspen-mdm`）、响应对象 `CertificateListResponse`（`Content-Type: application/xml`）
  * **关联声明式状态项（DDM）**：`StatusSecurityCertificateList`
  * **可用通道与权限要求**：设备通道（Device channel：`iOS, macOS, Shared iPad, tvOS, visionOS, watchOS`）、用户通道（User channel：`macOS`）；支持用户注册（Allowed in user enrollment：`iOS, macOS, visionOS`）；无需监督模式（Requires supervision：`N/A`）；要求访问权限 `AllowInspection`（Inspect Profile Manifest 权限）
  * **示例证书与载荷字段**：`ManagedOnly`、`CommonName`（示例值 `"Example Root Cert"`、`"Device Certificate"`）、`IsIdentity`（`false` / `true`）、`Data`（DER/Base64 编码证书数据）、`CommandUUID`（`0001_CertificateList` / `0001-CertificateList`）、`UDID`（示例值 `00008020-000915083C80012E`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高危管理通道接入与权限获取

* **行为序列与强迫交互**：
  1. 在恶意 MDM 场景中，攻击者诱导目标 `macOS` 或 `iOS` 设备注册接入其控制的 MDM 管理服务，或在异常声明式管理（Declarative Device Management, DDM）通道下发配置；由于 `CertificateList` 指令在“Requires supervision”一项为 `N/A`，且在 `iOS`、`macOS`、`visionOS` 上允许于用户注册（User Enrollment）模式使用，攻击者无需设备处于受监管状态即可具备下发条件。
  2. 为成功调用 `CertificateListCommand`，服务端只需持有 `AllowInspection`（Inspect Profile Manifest）访问权限；而在另一种攻防视角下，攻击者通过描述文件或异常声明式配置向目标 Mac 植入伪造 CA 根证书，以支撑后续 HTTPS 中间人流量劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：全量证书盘点枚举或声明式通道隐蔽植入

* **行为序列与强迫交互**：
  1. **恶意 MDM 摸底路径**：持有 `AllowInspection` 权限的流氓 MDM 服务端向设备下发 `CertificateList` 请求，并在 `Command` 字典中将 `ManagedOnly` 设为 `false`，从而绕过仅查托管证书的限制，在非 User Enrollment 场景下获取设备上已安装的全部根证书与客户端身份证书清单（包含 `CommonName`、`IsIdentity` 布尔标记及完整 Base64 证书二进制 `Data`）；若设备处于 User Enrollment 模式，该请求则仅返回由 MDM 推送的证书。
  2. **DDM 声明式逃逸路径**：当攻击者或异常配置通过 Declarative Device Management（DDM）通道安装信任证书时，传统 MDM 服务端即便定期下发 `CertificateListCommand` 盘点已装证书，Apple 官方规范明确指出该指令不会返回经由 DDM 安装的证书，导致经声明式通道落地的伪造根证书在传统清单中直接缺失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：边界状态利用与审计盲区形成

* **行为序列与强迫交互**：
  1. 若安全巡检仅依赖传统 `CertificateListCommand` 而未同步联查 DDM 状态项 `StatusSecurityCertificateList`，通过声明式通道植入的根证书将形成持续性检测盲区，掩护后续 HTTPS 中间人（MitM）流量解密。
  2. 在系统状态边界上，Apple 官方同时披露：自 `iOS 15.4` 起，受密码保护的设备在重启后首次解锁前（before first unlock）收到 `CertificateList` 命令会返回 `Not Now` 响应；而在 `iOS 15.0` 至 `iOS 15.4` 之间，处于该锁屏未解锁状态的设备不会返回 `Not Now`，但其返回的证书列表中可能缺失部分身份证书，进一步造成传统指令单源审计的不完整。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MDM 请求协议载荷（`CertificateListCommand` 示例 XML Property List）**：
  * 核心参数 `ManagedOnly` 设为 `<false/>` 时用于拉取非仅限 MDM 托管的已安装证书；`RequestType` 固定为 `CertificateList`。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Command</key>
    <dict>
        <key>ManagedOnly</key>
        <false/>
        <key>RequestType</key>
        <string>CertificateList</string>
    </dict>
    <key>CommandUUID</key>
    <string>0001_CertificateList</string>
</dict>
</plist>
```

* **设备响应结构（`CertificateListResponse` 示例 XML Property List）**：
  * 返回 `CertificateList` 数组，逐条暴露证书的 `CommonName`、Base64 编码 DER 证书主体 `Data` 以及标识是否为身份证书（含私钥关联身份）的 `IsIdentity` 字段，同时回传设备 `UDID` 与命令状态 `Status`。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CertificateList</key>
    <array>
        <dict>
            <key>CommonName</key>
            <string>Example Root Cert</string>
            <key>Data</key>
            <data>
            MIIFeDCCA2ACCQC1lXUyZrOlDjANBgkqhkiG9w0BAQsFADB+MQsw
            CQYDVQQGEwJVUzETMBEGA1UECAwKQ2FsaWZvcm5pYTESMBAGA1UE
            BwwJQ3VwZXJ0aW5vMRMwEQYDVQQKDApBcHBsZSBJbmMuMRowGAYD
            VQQLDBFEZXZpY2UgTWFuYWdlbWVudDEVMBMGA1UEAwwMTUMgUm9v
            dCBDZXJ0MB4XDTE5MDUwMTA3MTQzMVoXDTI5MDQyODA3MTQzMVow
            fjELMAkGA1UEBhMCVVMxEzARBgNVBAgMCkNhbGlmb3JuaWExEjAQ
            BgNVBAcMCUN1cGVydGlubzETMBEGA1UECgwKQXBwbGUgSW5jLjEa
            MBgGA1UECwwRRGV2aWNlIE1hbmFnZW1lbnQxFTATBgNVBAMMDE1D
            IFJvb3QgQ2VydDCCAiIwDQYJKoZIhvcNAQEBBQADggIPADCCAgoC
            ggIBAJYUAHIa+Dr5CBsxD962SE75XntS3fLF2DbHtqScpuzlEXDx
            /2isUXuJVHXvSdZLwbjEDRJ11yZSoK1S12U8UTKUl+bGQ/Gn71VB
            gnV6aqbdVW4E8lImMk7jZDMH1mxkw19fGtDDhEN105Gx7+dUnJs1
            7s4p+jbHQ8po3Hck4nUz82U6JRbWuNRdSq5b/h3SW9A3iZ1tODyM
            lLN+VrhtDbLaE/TFY5xZ/v4bRfvEFJ6/UT6lg7EZ+r0XvycWKo2v
            T/fOuEGmNBs1rbcOgwiBVDR7WDnOotTVDm1LrtVEamVYcPwqJ9nc
            MaJMxcMI4vCk4xxPp7/cxBspd0+gbGYXIYdbr9bS6CTa0y3Nb1x+
            vrY7TSXPGHTMC0/apPCmBF0rDWs6mYs+E+4PhCKh52xTQ8zyZ5Q6
            Nr9XjQRJj9vbJkjL1656rpTPEWmBS2qCVjMLilP80a505dwI1c6p
            kSkP730kHhLmCTxfBpoRbwZy1kBMj3laZA9cmTRQbOZP2F35Unvl
            5/1n4nVwCxGS3se55lnw8wK5/FkAazmKWCw0NvcEG9OAmAB+5jZU
            WMewhzqrMgLP1PnmjGKpzctto/NlPdOuAXggP4f9OiY26UxSGqny
            GhWjiHm6Hyy/1cn5tXeSLqVHK6hirH6MhzK8+DyFH67Dwvb2NtJR
            HZuHSoAWTpKfAgMBAAEwDQYJKoZIhvcNAQELBQADggIBAGUixT10
            inJqUjoCmMjG6Rp/XFEHg6hBiz8U/yRVPHo0oQ4TDvr0X0E9y7/+
            waw9rZHE7jwUNzwmYvEyl036BpT2UVAioX0206jreWJOgMV1lYAU
            hXe65zivjOVDOkTQWiFJozcmv0uvZnk+EixxPrPBX98NXQ4AyUky
            KngY5GJyOmnb+vgRQB3nrMzImr2zLMbZvomCOZDWAJdawRSYMpE8
            fkyPfv7C5V9wKVYqTRMwQDnMX/X9yATMutAet15w7kZ7rXzw8dLc
            dPp2PRBBHzmdYawzflWVOgA+7GI70Vgm4DzRLBVbciG2eMfTKXzf
            Wxg+lxPilZs/6Of5hocuTVyXDxrgE0D6KlUR+i47z/d4Sik+IWIF
            LwcmW8HEzQ2W9SjApH4ShhD+0sQt6o6L604r0jO1mHXnHqJcFFeZ
            b9N72k0IMe2o0Z+iwubbXjfPg9LWQ3jeI9ROfBsZP5fA52LbFPyR
            bJLN89xrnCxKvO5lPzvXzpaykECVDmNkIY2TNXn2RufAWCazEUiK
            wiOCRKf2RLpOfTonHaWHf/A70jY2WoRFCyZWPgCu6Amd0SM+zvrm
            MB/R/6BaT/X1crAPGP+6EsSFxpdDrjeGKaiX3ytReAJqE0APakx8
            CWGhZ2EU9Igcyh516lf89yTq0DliBR3CYRenl0ba1+z3RzVVaEh/
            </data>
            <key>IsIdentity</key>
            <false/>
        </dict>
        <dict>
            <key>CommonName</key>
            <string>Device Certificate</string>
            <key>Data</key>
            <data>
            MIIEQjCCAiqgAwIBAgICAaIwDQYJKoZIhvcNAQELBQAwfjELMAkG
            A1UEBhMCVVMxEzARBgNVBAgMCkNhbGlmb3JuaWExEjAQBgNVBAcM
            CUN1cGVydGlubzETMBEGA1UECgwKQXBwbGUgSW5jLjEaMBgGA1UE
            CwwRRGV2aWNlIE1hbmFnZW1lbnQxFTATBgNVBAMMDE1DIFJvb3Qg
            Q2VydDAiGA8yMDE5MDkvNDA0MDgyN1oYDzIwMTkxMDA0MDQwODI3
            WjAyMRMwEQYDVQQKEwpBY21lLCBJbmMuMRswGQYDVQQDExJEZXZp
            Y2UgQ2VydGlmaWNhdGUwggEiMA0GCSqGSIb3DQEBAQUAA4IBDwAw
            ggEKAoIBAQDHZSEI6rkl/ELttn5zIb+0R5N7sXKgXwrQhWRNIMys
            xjql8LEDnPbIJnx0K2VrxjPrdAbHnirtwp9MmO//TUCtiHcIDtQT
            K5YE6HZHjEeQDuqRhcTtSfCG6dhpdrO284XD57L3j8aHY65d+vi4
            RUnxS7SrOHUj4/C4XIpy+upEmvMuGyHJxzJJceRa+rhYqYoi3qkG
            4cWfPZ5zHV4kQF4DVZsIWFXry0IhnHjFTMMrmIUctK/zAd4ldVwl
            f9Tt2y0g5F5nDatrVLKXce3avx21oVMh53Z7OlqQI7e2QhwmnMBP
            rsIgO4RPpxcAw2JnZqWj9yE6y2zS6Eho1zYDldWxAgMBAAGjEjAQ
            MA4GA1UdDwEB/wQEAwIFoDANBgkqhkiG9w0BAQsFAAOCAgEAauHB
            JMkRqyVpKMOmc1dH3iA69AHbGGJlTht0gAZk9SksIbOQ1E2pIBBd
            P8jBk+DMXTwXTcSpzHVw9cQroKj6U69U8w21y0d1S6Paw3xHp3HP
            bd/zjU+jBO2QbPmS3yorYPeHWAmU/JQ1WsawjKCVAaLjckK3fjqM
            fbdzq7oxON9wajsvx6aV+SGUfchvXYOV1aBLtMyDMeb397cRvHcD
            AxWJF55f3vCfwtNJ2ByaC9UhSDpaLOWVea87zP6WZBQ8B2jsdu8y
            sTSJdgAOjLYD0YD6DXBhxGixCGdaZpUPGsIQ8I1BNPmImKdnvxv2
            TaU1v6TqwOocbhngLszf3ZPXHAk/PGoLJGyHgov7qfoCkJFYLiEl
            CJNQzBDER60Pm8RukbKBbZ0oGW6+BiRK32x41ICWXZ3QcEo/eRu4
            QRQB5h65k/xVyez2Fwj8kDut/F7W0OBnNHuMnH/UEftbO2OxbVY6
            psF7eZO+4XyTH3TaYkUeZDDgU6rvPmvcyzk4MDP0LnN8vcwex+N2
            G6hyZDLsyW351R3dBmCkm2kLjwNAzJqf3JKOk2f7N7HTvUby7X0j
            JpOvmy4h56wW1vIYpt8LE/SBp7wldsLxiYsLBsbtBSh7w/7eAIU8
            lHsQh3MCk4mBRrrtedXGdwcmceXtXBJvvmogX8z+n3I4ItuE6IcU
            2sE=
            </data>
            <key>IsIdentity</key>
            <true/>
        </dict>
    </array>
    <key>CommandUUID</key>
    <string>0001-CertificateList</string>
    <key>Status</key>
    <string>Acknowledged</string>
    <key>UDID</key>
    <string>00008020-000915083C80012E</string>
</dict>
</plist>
```

* **静态与协议审计核心约束**：
  * 传统 `CertificateListCommand` 与声明式 `StatusSecurityCertificateList` 存在数据源隔离，终端与 MDM 合规检测必须双源联查。
  * 在 `Command` 字典结构上，`CertificateListCommand` 仅要求必填键 `Command`（`CertificateListCommand.Command`）与 `CommandUUID`（`string`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CertificateListCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificatelistcommand)
  * [Certificate List | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificate-list-command)
