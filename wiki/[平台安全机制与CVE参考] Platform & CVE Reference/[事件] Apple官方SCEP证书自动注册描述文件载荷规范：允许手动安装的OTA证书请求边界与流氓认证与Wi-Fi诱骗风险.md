# [事件] Apple官方SCEP证书自动注册描述文件载荷规范：允许手动安装的OTA证书请求边界与流氓认证与Wi-Fi诱骗风险

* **攻击类型**：高危权限诱导 · 允许手动安装的 SCEP 证书自动注册载荷（`.mobileconfig`）与恶意网络/VPN 复合劫持
* **活跃时间与地区**：2026-06 收录分析 · 全球 · 官方设备管理载荷规范分析（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：涉事描述文件载荷为 `SCEP`（`SCEP.PayloadContent` / `SCEPPayloadContent`，`PayloadType` 为 `com.apple.security.scep`），常与 VPN、Wi-Fi、代理（Proxy）或根证书（`CertificateRoot`）载荷一同封装于 `.mobileconfig` 文件中；原文未披露具体在野恶意样本哈希、实际攻击 SCEP 服务器域名或签名证书

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼页或假网络服务页投递复合描述文件

* **行为序列与强迫交互**：
  1. 攻击者通过钓鱼网页或假冒免费 Wi-Fi、网络加速器引导页面，向个人 macOS 或 iOS 用户投递 `.mobileconfig` 配置描述文件。
  2. 该描述文件在 `PayloadContent` 中将 `SCEP`（`com.apple.security.scep`）证书自动注册载荷与恶意 VPN、Wi-Fi 或代理配置进行复合捆绑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用允许手动安装特性绕过受监管门槛

* **行为序列与强迫交互**：
  1. 根据 Apple 官方 `SCEP` 规范，该载荷在 macOS（设备通道与用户通道）以及 iOS、tvOS、visionOS、watchOS 上均支持手动安装（`Allow manual install`），且 `Requires supervision` 与 `Requires user-approved MDM` 均标注为 `N/A`。
  2. 因此非受监管的个人 Mac 或移动设备用户双击安装该 `.mobileconfig` 并在系统设置输入密码批准后，不会遭遇设备受监管门槛阻断即可直接落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：自动向恶意 SCEP 服务器申领客户端凭证

* **行为序列与强迫交互**：
  1. 依据 Apple OTA（Over-the-Air）描述文件交付与配置机制，带有 `com.apple.security.scep` 载荷的描述文件安装生效后，设备会自动向载荷中指定的 SCEP 服务器 `URL` 发起证书请求。
  2. 终端使用载荷内嵌的 `Challenge`、密钥参数（`Key Type`、`Keysize`、`Key Usage`）及主题字段（`Subject`、`SubjectAltName`），静默向攻击者控制的 SCEP 服务端完成客户端证书申领与注册。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：完成恶意网络认证并拉起劫持流量隧道

* **行为序列与强迫交互**：
  1. 设备获取恶意 SCEP 服务器签发的客户端证书后，自动将其用于随同捆绑的恶意 VPN、Wi-Fi 或代理配置认证。
  2. 恶意流量隧道或网络接入随即自动拉起，使受害者终端流量持续经过攻击者控制的网关节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **载荷通道与权限边界（Apple 官方 `SCEP` 规范）**：
  * `Device channel`：`iOS, macOS, Shared iPad, tvOS, visionOS, watchOS`；`User channel`：`macOS`。
  * `Allow manual install`：`iOS, macOS, tvOS, visionOS, watchOS`；`Requires supervision`：`N/A`；`Requires user-approved MDM`：`N/A`；`Allowed in user enrollment`：`iOS, macOS, visionOS`；`Allow multiple payloads`：`iOS, macOS, Shared iPad, tvOS, visionOS, watchOS`。
* **官方 `com.apple.security.scep` 描述文件载荷示例**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>PayloadContent</key>
            <dict>
                <key>Challenge</key>
                <string>Example</string>
                <key>Key Type</key>
                <string>RSA</string>
                <key>Key Usage</key>
                <integer>5</integer>
                <key>Keysize</key>
                <integer>0</integer>
                <key>Name</key>
                <string>example.org</string>
                <key>Subject</key>
                <array>
                    <array>
                        <array>
                            <string>C</string>
                            <string>US</string>
                        </array>
                        <array>
                            <string>O</string>
                            <string>Example Inc.</string>
                        </array>
                        <array>
                            <string>CN</string>
                            <string>foo</string>
                        </array>
                        <array>
                            <string>1.2.5.3</string>
                            <string>bar</string>
                        </array>
                    </array>
                </array>
                <key>SubjectAltName</key>
                <dict>
                    <key>dNSName</key>
                    <string>example.com</string>
                    <key>ntPrincipalName</key>
                    <string>hostname.example.com</string>
                </dict>
                <key>URL</key>
                <string>https://hostname.example.com/</string>
            </dict>
            <key>PayloadIdentifier</key>
            <string>com.example.myscepcertpayload</string>
            <key>PayloadType</key>
            <string>com.apple.security.scep</string>
            <key>PayloadUUID</key>
            <string>c0264fd7-1d89-4385-8806-759fbe78a622</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>SCEP Certificate</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>bc0328a9-c199-4572-9e5e-ed59a73454fa</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SCEP | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/scep)
