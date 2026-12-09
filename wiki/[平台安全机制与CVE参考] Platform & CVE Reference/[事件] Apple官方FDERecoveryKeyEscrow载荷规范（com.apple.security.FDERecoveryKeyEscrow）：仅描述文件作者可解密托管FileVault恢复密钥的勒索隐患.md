# [事件] Apple官方FDERecoveryKeyEscrow载荷规范（com.apple.security.FDERecoveryKeyEscrow）：仅描述文件作者可解密托管FileVault恢复密钥的勒索隐患

* **攻击类型**：高危权限诱导 / 恶意配置描述文件劫持全盘加密恢复密钥托管权（利用 `com.apple.security.FDERecoveryKeyEscrow` 载荷将 `FileVault` 个人恢复密钥 `PRK` 使用文件内嵌的 `com.apple.security.pkcs1` 公钥加密托管，使仅描述文件作者可提取解密恢复密钥，叠加伪造 `Location` 提示文案形成勒索隐患）
* **活跃时间与地区**：涵盖 `macOS 10.13+`（取代 `macOS 10.9–10.12` 时期旧载荷 `com.apple.security.FDERecoveryRedirect`）· 全球范围（信源为 Apple Developer 官方设备管理载荷规范文档，未披露单一案件发案数、感染量或涉案金额）
* **涉事软件与样本**：涉及 Apple 官方系统级配置载荷 `com.apple.security.FDERecoveryKeyEscrow`（`FDERecoveryKeyEscrow`），须同文件引用 `com.apple.security.pkcs1` 公钥证书载荷（由 `EncryptCertPayloadUUID` 绑定），并可组合 `com.apple.MCX.FileVault2` 载荷；关键字段包括 `EncryptCertPayloadUUID`、`Location` 与 `DeviceKey`；涉及系统密文落盘路径 `/var/db/FileVaultPRK.dat` 与 MDM 查询指令 `SecurityInfo`（原文未披露具体恶意样本哈希或域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造捆绑攻击者公钥证书与伪造托管机构的描述文件

* **行为序列与强迫交互**：
  1. 本条目依据 Apple Developer 官方《FDERecoveryKeyEscrow》（`com.apple.security.FDERecoveryKeyEscrow`）规范并结合恢复密钥劫持风险场景梳理，原文未披露具体实案受害者或特定欺诈文本。
  2. 攻击者针对尚未启用 `FileVault` 的个人 `macOS`（10.13+）设备制作恶意 `.mobileconfig` 系统级描述文件，将其伪装为“磁盘安全加固”或“企业合规配置包”：
     - 首先在 `PayloadContent` 中内嵌一张由攻击者持有对应私钥的 `com.apple.security.pkcs1` 公钥证书载荷；
     - 随后添加 `com.apple.security.FDERecoveryKeyEscrow` 载荷，将必需字段 `EncryptCertPayloadUUID` 指向上述公钥载荷的 `PayloadUUID`（常同时附带 `com.apple.MCX.FileVault2` 载荷以促发或强制开启加密）；
     - 在必需字段 `Location` 中填写仿冒官方云服务或企业 IT 支持中心的托管位置描述（系统在启用 `FileVault` 时会把 `Location` 原文插入用户可见的提示消息中）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用允许手动安装且无需监管的特性诱导落地系统级描述文件

* **行为序列与强迫交互**：
  1. 依据官方 Profile 可用性规范，`FDERecoveryKeyEscrow` 须存在于系统作用域描述文件（Device channel `macOS`）中，且每台计算机仅允许安装一个该类型载荷（多于一个会引发报错）。
  2. 值得注意的是，该载荷**允许手动安装（`Allow manual install: macOS`）**，且 **`Requires supervision: N/A`、`Requires user-approved MDM: N/A`**；受害者在社工话术引导下于系统设置中批准安装后，即可将后续 `FileVault` 个人恢复密钥的默认托管目标（默认在用户请求时发送给 Apple）劫持为该描述文件指定的公钥加密托管流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：启用 FileVault 瞬间用内嵌公钥加密 PRK 并写入本地密文文件

* **行为序列与强迫交互**：
  1. 在该描述文件安装后，一旦目标设备开启 `FileVault`（无论由用户手动开启或由同包 `com.apple.MCX.FileVault2` 载荷触发），系统会向用户展示嵌入了 `Location` 字段文案的托管提示，同时用 `EncryptCertPayloadUUID` 指向的证书公钥加密新生成的 `FileVault` 个人恢复密钥（PRK）。
  2. 加密后的 PRK 由 CMS 信封封装并存储于本地 **`/var/db/FileVaultPRK.dat`**；若设备接入了 MDM，服务端可通过 `SecurityInfo` 命令远程拉取该加密数据，站点管理软件亦可随时从该路径提取密文。
  3. Apple 官方文档明确指出：**“Because the PRK is encrypted using the certificate provided in the profile, only the author of the profile can extract the data”（由于 PRK 使用描述文件提供的证书加密，因此只有该描述文件的作者才能提取解密出恢复密钥）**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：恢复权旁落勒索隐患与端侧非企业托管拦截边界

* **行为序列与强迫交互**：
  1. 攻击者通过 MDM `SecurityInfo` 指令或其他采集途径获得 `/var/db/FileVaultPRK.dat` 后，即可利用独家掌握的私钥解出受害者磁盘的个人恢复密钥；若再叠加远程改密或锁机手段，磁盘恢复权将完全受制于攻击者而构成勒索隐患。
  2. 端侧防护应严禁非可信企业 MDM 签名的 `.mobileconfig` 描述文件携带 `com.apple.security.FDERecoveryKeyEscrow` 载荷，并在用户启用 `FileVault` 或安装系统级描述文件时，针对内嵌未知 `com.apple.security.pkcs1` 证书与可疑 `Location` 托管描述执行硬拦截并提示核验托管目标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方描述文件载荷字段规范（`com.apple.security.FDERecoveryKeyEscrow`）**：
  * **核心属性与约束**：
    * `EncryptCertPayloadUUID`（必需，`string`）：同一描述文件内用于加密恢复密钥的证书载荷 UUID，引用的载荷类型必须为 `com.apple.security.pkcs1`。
    * `Location`（必需，`string`）：恢复密钥托管位置的描述文案，系统在启用 FileVault 时将该文本插入向用户展示的提示信息中。
    * `DeviceKey`（`string`，可选）：当用户忘记密码时包含在帮助文本中的设备查找键（取代旧版 `RecordNumber` 键；若缺失则使用设备序列号）。
    * **密文存储与提取机制**：CMS 封装的加密 PRK 存放于 `/var/db/FileVaultPRK.dat`，MDM 服务端通过 `SecurityInfo` 命令获取；**仅描述文件证书作者持有私钥可解密提取 PRK**。
    * **系统兼容与注意事项**：仅支持系统作用域描述文件且单机限装一个；`macOS 10.13+` 已不再支持旧载荷 `com.apple.security.FDERecoveryRedirect`（系统会忽略旧载荷，但若仅装旧载荷而在偏好设置开启 FileVault 会报错阻止启用）。
* **Apple 官方三载荷组合 Profile XML 示例（`pkcs1` + `FileVault2` + `FDERecoveryKeyEscrow`）**：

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
            <data>
            MIIDHjCCAgagAwIBAgIEeRGqmzANBgkqhkiG9w0BAQsFADBAMR8w
            HQYDVQQDDBZGaWxlVmF1bHQgUmVjb3ZlcnkgS2V5MR0wGwYDVQQN
            DBRpb3MtdGFyZGlzLmFwcGxlLmNvbTAeFw0xODA2MTkyMTA2Mzla
            Fw0xOTA2MTkyMTA2MzlaMEAxHzAdBgNVBAMMFkZpbGVWYXVsdCBS
            ZWNvdmVyeSBLZXkxHTAbBgNVBA0MFGlvcy10YXJkaXMuYXBwbGUu
            Y29tMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAtOPt
            QOZ38VJMyMHWcWcs5S8D1xXVZ9OjQ7+8s7q+xNeGUZZXlHXehBHA
            iV8o7F9LvkOuJuwiWuw+9xj+ye7G4EnAtDA0p3bqZNoBIc3HIqDE
            BKTCPufqHEZfX6AH05mnYqr6fz8FbICQpx+1x6hO9f8ZSNrBJUxe
            viPCkYTvRFel9VvBS06Jijn3THFBZ9UAJjxTjU8PGQYHNRpa4pVh
            y1yIXjRwSKrmCv6NyF7vz9BQ8X4ExanGBG3P20tl5JhUTZlI+qo2
            B/ZYlQDvR+DMhrdaKtbJphdi4GNK8B87+bG7EmPCpiwLzVtkzSUK
            Y4WNbYCwUhJTjOclQsZFQKvT4QIBAQABoyAwHjALBgNVHQ8EBAMC
            ArQwDwYDVR0TAQH/BAUwAwEBADANBgkqhkiG9w0BAQsFAAOCAQEA
            rPLq0RFfAJO0Hq/Z+NLZp/EI3mBXD8a5Gq5VUepB4AYgxbmtS5Dr
            XJMlzi1ctYGj3+QN+9XbgNv/p3cphHvSBmvFmjL8gJ6AuqNG9/hV
            TYEsoS5i9pGIlWozTziS+EPbdHt76g4xOOPoQ3SDur+qpc3Hfi1A
            imCaRB2Ga/eIITDqQUi1Sfgz0r0Md0jIEpXnW8RSvAQm9tlt35os
            onzTvHiKjXkOxBrXGg84YSK9/MsvwcPUM/XZ9HmZMTVYnPRacZlX
            9m4yKJligP7vmSjpbQ6u5zngsilhLUezX9stOyduAKLxk354yW85
            CQEgrRbwQQzGSWlf8KV0sbubwz4H8w==
            </data>
            <key>PayloadIdentifier</key>
            <string>com.example.mypkcs1payload</string>
            <key>PayloadType</key>
            <string>com.apple.security.pkcs1</string>
            <key>PayloadUUID</key>
            <string>5ddd0439-620a-4939-8bbc-838ae490b12f</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
        <dict>
            <key>Defer</key>
            <true/>
            <key>DeferDontAskAtUserLogout</key>
            <false/>
            <key>DeferForceAtUserLoginMaxBypassAttempts</key>
            <integer>-1</integer>
            <key>Enable</key>
            <string>On</string>
            <key>PayloadCertificateUUID</key>
            <string>5ddd0439-620a-4939-8bbc-838ae490b12f</string>
            <key>ShowRecoveryKey</key>
            <true/>
            <key>UseKeychain</key>
            <true/>
            <key>UseRecoveryKey</key>
            <true/>
            <key>UserEntersMissingInfo</key>
            <false/>
            <key>PayloadIdentifier</key>
            <string>com.example.myfv2payload</string>
            <key>PayloadType</key>
            <string>com.apple.MCX.FileVault2</string>
            <key>PayloadUUID</key>
            <string>8d5d8dfb-688a-436d-b827-b81e550702b3</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
        <dict>
            <key>EncryptCertPayloadUUID</key>
            <string>5ddd0439-620a-4939-8bbc-838ae490b12f</string>
            <key>Location</key>
            <string>Your Information is now escrowed</string>
            <key>PayloadIdentifier</key>
            <string>com.example.myfderecoverykeyescrowpayload</string>
            <key>PayloadType</key>
            <string>com.apple.security.FDERecoveryKeyEscrow</string>
            <key>PayloadUUID</key>
            <string>202ffa93-e1ae-43b5-b9de-e656ac0c2045</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>FDE Recovery Key Escrow</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>bf625ece-5e99-489b-b197-6f1d7c52a601</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FDERecoveryKeyEscrow | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/fderecoverykeyescrow)
