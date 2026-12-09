# [事件] Apple官方SystemPolicyRule与SetupAssistant描述文件规范揭示恶意MDM注入Gatekeeper放行白名单与跳过初始化引导界面风险

* **攻击类型**：高危权限诱导 · 恶意 MDM 描述文件配置滥用（Gatekeeper 系统策略白名单注入与新机初始化安全引导跳过）
* **活跃时间与地区**：2026-06（档案整理收录时间；`SystemPolicyRule` 规范适用 macOS 10.8+，官方文档页面发布时间为 2026-12-07） · 全球 · 原始技术规范未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：Apple 配置描述文件 `.mobileconfig`（`PayloadType: Configuration`）；系统策略规则载荷 `com.apple.systempolicy.rule`（`object SystemPolicyRule`，macOS 10.8+）；初始化引导载荷 `SetupAssistant`（`developer.apple.com/documentation/devicemanagement/setupassistant`）；关联系统策略载荷 `SystemPolicyControl`、`SystemPolicyKernelExtensions`、`SystemPolicyManaged`；关联系统机制与命令行工具 `Gatekeeper`、`spctl`、Code Signing Requirement Language；支持通道：`Device channel: macOS`、`User channel: N/A`、`Allow manual install: macOS`、`Requires supervision: N/A`、`Requires user-approved MDM: N/A`、`Allowed in user enrollment: N/A`、`Allow multiple payloads: macOS`；未披露具体恶意样本哈希或域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与诱导纳管 / 控权获取

* **行为序列与强迫交互**：
  1. 攻击者通过社会工程学手段诱导目标 macOS 用户注册并信任恶意 MDM 服务，或通过攻陷企业现有 MDM 管理后台获取向受管 Mac 下发设备通道（Device channel）配置描述文件的控制权限。
  2. 依据 Apple 官方 `SystemPolicyRule` 规范的 Profile availability 定义，该策略载荷同时允许手动安装（`Allow manual install: macOS`），且不强制要求设备处于监管模式或用户批准的 MDM（`Requires supervision: N/A`、`Requires user-approved MDM: N/A`），因此攻击者亦可在诱导用户手动安装设备级配置描述文件（device profile）的链路中植入策略规则。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原旧档案指出此类 macOS 诱骗场景常冒充 macOS 系统服务、守护进程或崩溃修复文字诱导用户交互；Apple 官方技术规范文档本身未披露具体在野捕获的诱骗原话。

#### 阶段 2：下发自定义 Gatekeeper 放行策略描述文件

* **行为序列与强迫交互**：
  1. 攻击者构造包含 `PayloadType: com.apple.systempolicy.rule` 的设备级配置描述文件（Apple 规范明确限定该 Payload 仅能存在于 device profile；若置于 user profile 中，安装过程将直接报错并失败）。
  2. 利用 `Allow multiple payloads: macOS` 特性，在同一配置描述文件中批量注入多组 `SystemPolicyRule` 策略字典。
  3. 在载荷属性中配置放行规则细节：通过 `Requirement` 填入符合 Apple Code Signing Requirement Language 语法的签名匹配条件（如特定 `identifier` 与开发团队标识 `certificate leaf[subject.OU]`），或通过 `LeafCertificate` 指定允许放行的单张叶证书数据，并设定 `OperationType`（默认 `operation:execute`，可选 `operation:execute`、`operation:install`、`operation:lsopen`）、`Priority`（优先级数值）及 `Expiration`（规则过期时间）。
  4. 通过 `Comment` 字段写入将显示在 macOS System Policy UI（系统策略界面）中的说明文本；若缺省 `Comment`，系统在将规则写入 System Policy 数据库前会自动将 `PayloadDisplayName` 或 `PayloadDescription` 填入该字段。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（Apple 官方文档仅说明 `Comment`、`PayloadDisplayName` 或 `PayloadDescription` 字符串会直接展示于 System Policy UI 中）。

#### 阶段 3：叠加 SetupAssistant 跳过初始化条款与安全向导

* **行为序列与强迫交互**：
  1. 在新机初始化或系统重装后的受控纳管阶段，攻击者通过 MDM 配合下发 `SetupAssistant` 配置描述文件。
  2. 依据原旧档案综合描述，`SetupAssistant` 允许 MDM 定制并跳过 macOS 新机初始化引导（Setup Assistant）中的条款声明、隐私说明与安全配置页面（注：本次本地归档的 `setupassistant` 网页源文因需 JavaScript 渲染仅保留页面占位文本，未展开具体键列表）。
  3. 遭供应链篡改或被恶意 MDM 纳管的终端用户在未感知安全基线缺失或未经过完整初始化安全确认的状态下直接进入桌面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免检放行恶意载荷与长期驻留

* **行为序列与强迫交互**：
  1. 依据 Apple 官方说明，`com.apple.systempolicy.rule` 载荷直接控制 Gatekeeper 的系统策略规则，其键值与功能同 `spctl` 命令行工具高度对应。
  2. 攻击者后续向目标终端投递符合预设 `Requirement` 或 `LeafCertificate` 规则的恶意二进制程序、安装包或启动项时，系统策略在 `operation:execute`、`operation:install` 或 `operation:lsopen` 阶段自动匹配放行。
  3. 恶意载荷在规避常规 Gatekeeper 未公证拦截提示的情况下于终端零阻断落地并实现长期驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Payload 核心属性规范（摘自 Apple Developer `SystemPolicyRule` 官方文档）**：
  * `PayloadType`：`com.apple.systempolicy.rule`（仅限 device profile；放入 user profile 会导致安装失败）
  * `Comment` (`string`)：显示于 System Policy UI 的注释；缺失时设备自动写入 `PayloadDisplayName` 或 `PayloadDescription`
  * `Expiration` (`date`)：规则过期时间
  * `LeafCertificate` (`data`)：加入放行白名单的单张应用叶证书数据
  * `OperationType` (`string`)：操作类型，默认 `operation:execute`，可选值 `operation:execute, operation:install, operation:lsopen`
  * `Priority` (`number`)：规则评估优先级
  * `Requirement` (`string`)：遵循 Code Signing Requirement Language 语法的策略表达式
* **官方 `.mobileconfig` XML 示例（Profile example）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>Priority</key>
            <real>101</real>
            <key>Requirement</key>
            <string>anchor apple generic and identifier "com.example.myapp" and (certificate leaf[field.9.8.765.432109.876.5.4.3] /* exists */ or certificate 1[field.1.2.840.113635.100.6.2.6] /* exists */ and certificate leaf[field.9.8.765.432109.876.5.4.3] /* exists */ and certificate leaf[subject.OU] = "ABCDE12345")</string>
            <key>PayloadIdentifier</key>
            <string>com.example.mysystempolicyrulepayload</string>
            <key>PayloadType</key>
            <string>com.apple.systempolicy.rule</string>
            <key>PayloadUUID</key>
            <string>624b5152-a1cd-4bac-baa3-51fbb1f04973</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>System Policy Rule</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>7fa54f02-e6e1-4042-bb75-a2a4d962ac6d</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SystemPolicyRule | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systempolicyrule)
  * [SetupAssistant | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/setupassistant)
