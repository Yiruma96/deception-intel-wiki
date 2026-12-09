# [事件] Apple官方FDEFileVault载荷规范（FileVault2强制登录加密与移除载荷不可逆特性）：防范恶意强制加密锁盘

* **攻击类型**：高危权限诱导 / 恶意配置描述文件强制全盘加密锁盘（滥用 `com.apple.MCX.FileVault2` 载荷将 `DeferForceAtUserLoginMaxBypassAttempts` 设为 `0` 逼迫用户下次登录强制启用 `FileVault 2` 全盘加密，并利用移除描述文件不会关闭加密的不可逆特性实施持久化控制）
* **活跃时间与地区**：涵盖 `macOS 10.9+`（手动安装自 `macOS 10.15` 起须用户批准或受监管；`ForceEnableInSetupAssistant` 为 `macOS 14+`）· 全球范围（信源为 Apple Developer 官方设备管理载荷规范文档，未披露单一案件发案数、感染量或涉案金额）
* **涉事软件与样本**：涉及 Apple 官方配置载荷 `com.apple.MCX.FileVault2`（`FDEFileVault`），关键字段包括 `Enable`（`On` / `Off`）、`Defer`、`DeferDontAskAtUserLogout`、`DeferForceAtUserLoginMaxBypassAttempts`（`-1` 至 `9999`）、`ForceEnableInSetupAssistant`、`ShowRecoveryKey`、`UseRecoveryKey`、`UseKeychain`、`PayloadCertificateUUID`、`Certificate`、`UserEntersMissingInfo`、`Username`、`Password` 与 `OutputPath`；可与 `FDERecoveryKeyEscrow` 恢复密钥托管载荷组合投递（原文未披露具体恶意样本哈希或域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱骗手动安装或借流氓 MDM 下发 FileVault2 强制加密载荷

* **行为序列与强迫交互**：
  1. 本条目依据 Apple Developer 官方《FDEFileVault》（`com.apple.MCX.FileVault2`）设备管理规范并结合恶意强制加密风险场景梳理，原文未披露具体实案受害者或特定欺诈文本。
  2. 攻击者通过流氓 MDM 服务端下发，或以合规加固/软件激活等名义诱骗个人 `macOS` 用户手动安装包含 `com.apple.MCX.FileVault2`（常搭配 `FDERecoveryKeyEscrow`）载荷的配置描述文件。
  3. 依据官方 Profile 可用性规范，`FDEFileVault` 仅支持 `macOS` 设备通道，明确允许手动安装（`Allow manual install: macOS`）并要求经用户批准的 MDM（`Requires user-approved MDM: macOS`）；自 `macOS 10.15` 起，手动安装 `FileVault` 设置必须经过用户批准或处于设备监管（supervision）状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：配置零次跳过强迫登录加密或隐藏个人恢复密钥展示

* **行为序列与强迫交互**：
  1. 在恶意构造的 `com.apple.MCX.FileVault2` 载荷中，攻击者将必需键 `Enable` 设为 `On` 并设置 `Defer` 为 `true`（延迟至注销或登录时启用，避免 MDM 载荷必须携带完整明文账号密码认证信息）。
  2. 为彻底剥夺用户拒绝或延后加密的选择权，攻击者将 `DeferForceAtUserLoginMaxBypassAttempts` 设为 **`0`**——官方文档明确说明，当该值为 `0` 时，系统将要求用户在下一次尝试登录时必须启用 `FileVault` 方可进入系统（设 `-1` 才禁用此强制逻辑）。对于 `macOS 14+` 设备，若在安装设置助手阶段配合 ADE 的 Await Device Configured 选项并在 `DeviceConfiguredCommand` 之前下发，还可将 `ForceEnableInSetupAssistant` 设为 `true` 在初始化阶段强开（需存在管理员 `SecureToken` 用户）。
  3. 此外，攻击者可将 `ShowRecoveryKey` 设为 `false`，阻止系统在启用 `FileVault` 后向受害者本人展示个人恢复密钥；若配合同描述文件内的非对称恢复密钥证书载荷（通过 `PayloadCertificateUUID` 引用）或托管载荷，密钥控制权将进一步偏向载荷作者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：登录窗口被迫触发全盘加密且移除载荷无法回滚

* **行为序列与强迫交互**：
  1. 受害者下次重启或登录 Mac 时，系统登录界面弹出强制启用 `FileVault` 提示并索要登录密码认证，且没有任何跳过选项，迫使受害者激活 `FileVault 2`（对卷内容执行全盘 `XTS-AES 128` 加密）。
  2. 一旦全盘加密被激活且恢复密钥被托管或隐藏，即便受害者事后察觉描述文件异常并在系统设置中删除了该配置描述文件，Apple 官方文档明确指出：**“Removing the FileVault payload doesn’t disable FileVault”（移除 FileVault 载荷并不会关闭 FileVault）**，全盘加密状态依然保持不可逆生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：识别并阻断非受监管终端安装未知 FileVault2 配置

* **行为序列与强迫交互**：
  1. 端侧安全防护应对非企业受监管个人 Mac 上尝试手动安装或由未知 MDM 通道下发 `com.apple.MCX.FileVault2` 描述文件的行为执行强风险拦截。
  2. 重点审计载荷中是否出现 `DeferForceAtUserLoginMaxBypassAttempts=0`、`ForceEnableInSetupAssistant=true`、`ShowRecoveryKey=false` 或指向未知公钥证书的 `PayloadCertificateUUID` / `Certificate`（注：Apple silicon Mac 不支持机构恢复密钥 `Certificate` 键），防止磁盘在不可逆加密激活瞬间失控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方描述文件载荷字段规范（`com.apple.MCX.FileVault2`）**：
  * **关键参数与平台限制**：
    * `Enable`（必需，`string`）：`On` 或 `Off`；通过 MDM 设为 `On` 时，要么在载荷内提供完整认证信息（`Username`/`Password`），要么将 `Defer` 设为 `true` 在用户启用时提示输入。
    * `DeferForceAtUserLoginMaxBypassAttempts`（`integer`，`-1` 到 `9999`）：设为 `0` 时强制用户在下次登录时必须启用 `FileVault`；`-1` 为禁用强制跳过限制。
    * `ForceEnableInSetupAssistant`（`boolean`，`macOS 14+`，默认 `false`）：在 ADE 配置等待期间且存在管理员 `SecureToken` 用户时于设置助手强开。
    * `ShowRecoveryKey`（`boolean`，默认 `true`）：设为 `false` 可阻止启用后向用户展示个人恢复密钥。
    * `Certificate`（`data`）：DER 编码机构恢复密钥证书（**不支持 Apple silicon Mac**）；`UseKeychain`（`boolean`）未提供证书时使用 `/Library/Keychains/FileVaultMaster.keychain`。
    * `PayloadCertificateUUID`（`string`）：同描述文件内非对称恢复密钥证书载荷的 UUID。
    * 官方不可逆警示：`FileVault 2` 执行全盘 `XTS-AES 128` 加密，**移除 FileVault 载荷不会关闭 FileVault**。
* **Apple 官方 Profile XML 示例（`com.apple.MCX.FileVault2`）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>Defer</key>
            <true/>
            <key>Enable</key>
            <string>On</string>
            <key>ShowRecoveryKey</key>
            <true/>
            <key>UseKeychain</key>
            <false/>
            <key>UseRecoveryKey</key>
            <true/>
            <key>UserEntersMissingInfo</key>
            <false/>
            <key>PayloadIdentifier</key>
            <string>com.example.myfdefilevaultpayload</string>
            <key>PayloadType</key>
            <string>com.apple.MCX.FileVault2</string>
            <key>PayloadUUID</key>
            <string>c2c5f5e9-8ffc-4d8f-9108-fd655b90fdb2</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>FDE File Vault</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>5ba0de0e-ff06-4c0b-8dca-f5b55ed9de86</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FDEFileVault | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/fdefilevault)
