# [事件] Apple官方CertificatePreference描述文件载荷规范：强制绑定指定域名客户端身份证书，防范伪造身份配置劫持

* **攻击类型**：高危权限诱导 · Apple `.mobileconfig` 描述文件恶意配置投毒（`com.apple.security.certificatepreference` 篡改客户端身份证书映射 / mTLS 与邮件加密身份劫持）
* **活跃时间与地区**：规范披露与追踪整理至 2026-06（页面发布时间标注 `2026-12-07`） · 全球（支持 `macOS 10.12+`） · 暂无单独披露发案数或涉案金额统计
* **涉事软件与样本**：
  * **核心载荷类型**：`CertificatePreference`（`PayloadType`: `com.apple.security.certificatepreference`），仅可出现在用户描述文件（user profile）中，不可出现在设备描述文件（device profile）中
  * **可用通道与安装属性**：设备通道（Device channel：`N/A`）、用户通道（User channel：`macOS`）；**允许手动安装**（Allow manual install：`macOS`）；无需监督模式（Requires supervision：`N/A`）；无需用户批准的 MDM（Requires user-approved MDM：`N/A`）；允许用户注册（Allowed in user enrollment：`macOS`）；允许多个载荷（Allow multiple payloads：`macOS`）
  * **关键载荷字段**：`Name`（`string`，必填，RFC 822 格式电子邮件地址或其他指定名称/主机名，用于请求匹配首选证书）、`PayloadCertificateUUID`（`string`，必填，指向同一描述文件内用于身份凭据的证书载荷 `PayloadUUID`）；官方示例另含 `PayloadIdentifier`（`com.example.mypcertprefpayload`）、`PayloadUUID`（`d669e184-6312-4214-9ebc-00346809f7f0`）、`PayloadDisplayName`（`Certificate Preferences`）
  * **关联机制**：`IdentityPreference`（同为身份偏好设置载荷，常与证书类载荷及代理配置联动审计）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：瞄准企业 mTLS 与加密通信场景投递伪装描述文件

* **行为序列与强迫交互**：
  1. 在目标企业环境中，`macOS` 用户日常依赖双向 TLS（mTLS）客户端身份证书或加密邮件证书访问内部研发、财务等受保护门户；正常管理场景下，`CertificatePreference` 用于在用户钥匙串中建立偏好项，省去每次访问内网服务时手动弹窗选择证书的流程。
  2. 定向攻击者制作恶意 `.mobileconfig` 用户描述文件，在同文件内捆绑伪造的客户端证书载荷与 `com.apple.security.certificatepreference` 载荷，并将目标企业服务域名、URL 或 RFC 822 邮箱地址填入 `Name` 字段，将 `PayloadCertificateUUID` 指向伪造证书，随后将其伪装为“企业证书修复包”向目标员工定向分发。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者向使用企业双向 TLS 客户端证书访问内部系统的 `macOS` 用户定向分发伪装为「企业证书修复包」的恶意 `.mobileconfig` 描述文件。

#### 阶段 2：利用非受管手动安装通道诱导批准配置

* **行为序列与强迫交互**：
  1. 由于 Apple 官方规范明确 `CertificatePreference` 支持 `Allow manual install: macOS`，且 `Requires supervision` 与 `Requires user-approved MDM` 均为 `N/A`，攻击者无需控制企业 MDM 服务器即可由用户侧直接导入。
  2. 受害者打开伪装描述文件后，在 `macOS` 系统设置界面批准安装该用户级描述文件，系统随即在用户钥匙串（user's keychain）中写入对应的证书偏好条目，并允许单文件内同时植入多个 `CertificatePreference` 载荷以覆盖多个目标主机或邮箱地址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默改写默认身份匹配与信任链劫持

* **行为序列与强迫交互**：
  1. 描述文件生效后，当受害者在 `macOS` 上再次访问被锁定的目标企业服务域名或触发对应邮件身份验证时，系统会依据钥匙串中已被篡改的 `CertificatePreference` 映射自动选用攻击者植入的异常身份证书，不再弹出常规选择确认。
  2. 若恶意 `.mobileconfig` 同时捆绑代理或其它高危网络配置载荷，还可进一步干扰正常认证流程、触发异常身份认证提示或误导加密通信信任链，实现对特定企业身份通信的定向配置劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`CertificatePreference` 描述文件（`.mobileconfig`）官方示例 XML Property List 结构**：
  * 核心识别字段为 `PayloadType` 等于 `com.apple.security.certificatepreference`，规范要求定义 `Name`（目标邮箱或主机名）与 `PayloadCertificateUUID`（引用同文件内证书载荷 UUID），且必须在用户通道（User channel）下安装。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>Password</key>
            <string>Password123</string>
            <key>PayloadContent</key>
            <data>ExampleD</data>
            <key>PayloadIdentifier</key>
            <string>com.example.mypcertprefpayload</string>
            <key>PayloadType</key>
            <string>com.apple.security.certificatepreference</string>
            <key>PayloadUUID</key>
            <string>d669e184-6312-4214-9ebc-00346809f7f0</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
            <key>updated_at_xid</key>
            <integer>23387</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Certificate Preferences</string>
    <key>PayloadIdentifier</key>
    <string>com.example.profile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>89d2e0a7-0821-45c2-a566-c23eb98b137e</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

* **静态审计约束**：
  * 任何非企业受管签名来源、却在用户描述文件中包含 `com.apple.security.certificatepreference` 且指向内网域名或高敏业务邮箱的 `.mobileconfig`，均属于潜在身份偏好配置篡改载荷；该载荷与 `CertificateRoot`、`CertificatePKCS1`、`SCEP` 等共同构成描述文件证书类高敏配置面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CertificatePreference | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificatepreference)
