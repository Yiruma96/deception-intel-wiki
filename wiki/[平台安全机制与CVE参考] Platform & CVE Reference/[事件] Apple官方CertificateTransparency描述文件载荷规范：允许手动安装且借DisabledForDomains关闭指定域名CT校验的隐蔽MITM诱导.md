# [事件] Apple官方CertificateTransparency描述文件载荷规范：允许手动安装且借DisabledForDomains关闭指定域名CT校验的隐蔽MITM诱导

* **攻击类型**：高危权限诱导 · Apple `.mobileconfig` 描述文件安全策略降级诱骗（`com.apple.security.certificatetransparency` 借 `DisabledForDomains` / `DisabledForCerts` 关闭证书透明度校验以掩护定向 HTTPS 中间人攻击）
* **活跃时间与地区**：规范披露与追踪整理至 2026-06（页面发布时间标注 `2026-12-07`） · 全球（支持 `iOS 12.1.1+`、`iPadOS 12.1.1+`、`Mac Catalyst 12.1.1+`、`macOS 10.14.2+`、`tvOS 12.1.1+`、`visionOS 1.0+`、`watchOS 5.1.1+`） · 暂无单独披露发案数或涉案金额统计
* **涉事软件与样本**：
  * **核心载荷类型**：`CertificateTransparency`（`PayloadType`: `com.apple.security.certificatetransparency`）
  * **可用通道与安装属性**：设备通道（Device channel：`iOS, macOS, Shared iPad, tvOS, visionOS, watchOS`）、用户通道（User channel：`N/A`）；**允许手动安装**（Allow manual install：`iOS, macOS, tvOS, visionOS, watchOS`）；无需监督模式（Requires supervision：`N/A`）；无需用户批准的 MDM（Requires user-approved MDM：`N/A`）；允许用户注册（Allowed in user enrollment：`iOS, macOS, visionOS`）；允许多个载荷（Allow multiple payloads）
  * **关键载荷字段**：
    * `DisabledForDomains`（`[string]`）：关闭证书透明度（CT）强制校验的域名数组；支持前导点号（`.`）匹配所有子域，不支持通配符，且带前导点号时不能使用 `.com` 或 `.co.uk` 等顶级域
    * `DisabledForCerts`（`[CertificateTransparency.SubjectPublicKeyInfoHashDict]`）：指定豁免 CT 校验的证书数组（`Algorithm` 如 `sha256` 及 `Hash` 二进制数据），需满足服务器证书 `subjectPublicKeyInfo` 哈希匹配、或满足 X.509v3 `nameConstraints`（`permittedSubtrees` 中 `directoryName` 含 `organizationName`）或 `Subject` 中 `organizationName` 字节级一致约束的 CA 证书 `subjectPublicKeyInfo` 哈希匹配
    * 示例元字段：`PayloadIdentifier`（`com.example.mycerttransparencypayload`）、`PayloadUUID`（`0ae54b4a-cbf5-4323-8524-262a3cc4b733`）、`PayloadDescription`（`Configures Certificate Transparency`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：绕过现代 Safari/macOS 证书透明度强制校验的设计构造

* **行为序列与强迫交互**：
  1. 现代 `macOS`、`iOS` 与 Safari 浏览器强制要求公开受信任 TLS 证书具备合法的证书透明度（Certificate Transparency, CT）日志记录，显著提高了利用伪造或错签证书实施静默中间人（MITM）拦截的门槛。
  2. 为规避特定目标站点触发 CT 日志校验失败告警，攻击者在恶意 `.mobileconfig` 描述文件中构建 `com.apple.security.certificatetransparency` 载荷：通过 `DisabledForDomains` 数组精确填入目标金融或企业域名（或利用前导点号 `.` 一并覆盖目标域名的全部子域），或通过 `DisabledForCerts` 写入伪造服务端/CA 证书的 `subjectPublicKeyInfo` SHA-256 哈希，并与自签根证书载荷及代理配置载荷同包打包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用非受监管手动安装属性诱导双击批准

* **行为序列与强迫交互**：
  1. 根据 Apple 官方文档标注，`CertificateTransparency` 载荷不仅允许在受监管外设下使用（`Requires supervision: N/A`、`Requires user-approved MDM: N/A`），且明确支持在 `macOS` 与 `iOS` 上直接手动安装（`Allow manual install: iOS, macOS, tvOS, visionOS, watchOS`）以及在用户注册（`Allowed in user enrollment`）场景部署。
  2. 攻击者将包含上述组合载荷的 `.mobileconfig` 投递给目标用户，诱导受害者双击文件并在系统设置中批准安装该描述文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：精准关闭目标域名 CT 校验掩护隐蔽 MITM

* **行为序列与强迫交互**：
  1. 描述文件安装生效后，系统针对 `DisabledForDomains` 所列公共域名及其子域，或命中 `DisabledForCerts` 指定公钥哈希及组织名称（`organizationName`）约束链的证书，将不再强制执行证书透明度校验。
  2. 配合同文件植入的恶意根证书或错误签发证书与代理路由，攻击者得以在不触发 CT 异常拦截告警的情况下，对特定金融、企业门户实施高隐蔽性的定向 HTTPS 中间人劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`CertificateTransparency` 描述文件（`.mobileconfig`）官方示例 XML Property List 结构**：
  * 核心识别字段为 `PayloadType` 等于 `com.apple.security.certificatetransparency`，同时展示 `DisabledForCerts`（`Algorithm` 为 `sha256` 与 `Hash` Base64 数据）以及 `DisabledForDomains`（域名字符串数组）两类豁免开关。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>DisabledForCerts</key>
            <array>
                <dict>
                    <key>Algorithm</key>
                    <string>sha256</string>
                    <key>Hash</key>
                    <data>AAolBg==</data>
                </dict>
            </array>
            <key>DisabledForDomains</key>
            <array>
                <string>example.com</string>
            </array>
            <key>PayloadDescription</key>
            <string>Configures Certificate Transparency</string>
            <key>PayloadDisplayName</key>
            <string>Domains</string>
            <key>PayloadIdentifier</key>
            <string>com.example.mycerttransparencypayload</string>
            <key>PayloadType</key>
            <string>com.apple.security.certificatetransparency</string>
            <key>PayloadUUID</key>
            <string>0ae54b4a-cbf5-4323-8524-262a3cc4b733</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Certificate Transparancy</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>a54d018e-864e-4ec9-9638-85fc50410ae3</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

* **静态审计约束**：
  * 在非企业受管 MDM 签发的手动安装 `.mobileconfig` 中，若出现 `com.apple.security.certificatetransparency` 载荷且 `DisabledForDomains` 指向外部公共域名（如金融、邮箱或企业公网域名，含前导点号 `.` 子域通配用法），或利用 `DisabledForCerts` 豁免特定公钥哈希，即为高危 HTTPS 安全降级与隐蔽 MITM 配合信号。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CertificateTransparency | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificatetransparency)
