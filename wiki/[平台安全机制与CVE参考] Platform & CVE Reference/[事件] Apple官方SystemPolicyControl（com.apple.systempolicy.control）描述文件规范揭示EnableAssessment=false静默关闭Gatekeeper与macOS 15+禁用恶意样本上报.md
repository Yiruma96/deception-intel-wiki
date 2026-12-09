# [事件] Apple官方SystemPolicyControl（com.apple.systempolicy.control）描述文件规范揭示EnableAssessment=false静默关闭Gatekeeper与macOS 15+禁用恶意样本上报

* **攻击类型**：高危权限诱导 · 恶意配置描述文件关闭 macOS Gatekeeper 与抑制 XProtect 样本上报（`com.apple.systempolicy.control` 载荷滥用）
* **活跃时间与地区**：macOS 10.8+（其中 `EnableXProtectMalwareUpload` 适用于 macOS 15+） · 全球 · 依据 Apple Developer 官方设备管理文档规范披露（具体发案数与感染量原文未披露）
* **涉事软件与样本**：Apple Device Management `SystemPolicyControl` 配置描述文件载荷（`PayloadType`: `com.apple.systempolicy.control`）；核心控制键值包含 `EnableAssessment`、`AllowIdentifiedDevelopers` 与 `EnableXProtectMalwareUpload`（macOS 15+）；官方示例标识包含 `com.example.myprofile`、`com.example.mysystempolicycontrolpayload`；部署条件为 Device channel（macOS）、Allow manual install（macOS）、Allow multiple payloads（macOS），无需 Supervision（N/A）与 User-approved MDM（N/A）；无本地挂载样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造关闭 Gatekeeper 的恶意 `.mobileconfig` 载荷

* **行为序列与强迫交互**：
  1. 攻击者依据 macOS 设备管理规范构造 `PayloadType` 为 `com.apple.systempolicy.control` 的 XML 配置描述文件，在其中将 `EnableAssessment` 设为 `false`（直接关闭 Gatekeeper），并在 macOS 15+ 环境下进一步将 `EnableXProtectMalwareUpload` 设为 `false`（阻止系统提示用户上传被拦截的恶意软件样本至 Apple）。
  2. 攻击者将该配置描述文件打包为 `.mobileconfig` 文件并伪装成正常功能配置文件向外投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导用户双击并进入系统设置手动安装描述文件

* **行为序列与强迫交互**：
  1. 依据 Apple Developer 官方文档 `Profile availability` 规范，`com.apple.systempolicy.control` 明确支持手动安装（`Allow manual install: macOS`），且不需要设备监管（`Requires supervision: N/A`）或用户批准的 MDM（`Requires user-approved MDM: N/A`）。
  2. 攻击者诱导 macOS 受害者双击下载的 `.mobileconfig` 文件，并引导其前往「系统设置 → 隐私与安全性 → 描述文件」输入管理员密码完成手动安装，绕开命令行限制直接修改系统安全策略。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：策略层静默禁用 Gatekeeper 评估与恶意样本上报提示

* **行为序列与强迫交互**：
  1. 描述文件安装生效后，`EnableAssessment=false` 立即从策略层彻底关闭 macOS Gatekeeper 的应用启动评估检查；同时根据规范，当 `EnableAssessment` 未设为 `true` 时，`AllowIdentifiedDevelopers`（控制 `"Mac App Store and identified developers"` 或 `"Mac App Store"` 选项）亦不再生效。
  2. 在 macOS 15+ 上，同步生效的 `EnableXProtectMalwareUpload=false` 会阻止 Gatekeeper 在拦截恶意软件时向用户弹出上传样本至 Apple 以改进检测的提示，降低攻击基础设施暴露风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：未签名与未公证恶意载荷免拦截运行

* **行为序列与强迫交互**：
  1. 在 Gatekeeper 评估防线被策略层静默瓦解后，攻击者随后向目标 Mac 投递任意未签名、未公证的恶意二进制或窃密程序。
  2. 目标载荷无需经过 Gatekeeper 常规阻断弹窗即可直接在端侧启动执行，完成后续载荷落地与收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键载荷类型与属性字典定义**（源自 Apple Developer `SystemPolicyControl` 规范）：
  * `PayloadType`：`com.apple.systempolicy.control`（macOS 10.8+）
  * `EnableAssessment`（`boolean`）：设为 `true` 启用 Gatekeeper；设为 `false` 禁用 Gatekeeper。
  * `AllowIdentifiedDevelopers`（`boolean`）：设为 `true` 启用 Gatekeeper 的 `"Mac App Store and identified developers"` 选项；设为 `false` 启用 `"Mac App Store"` 选项；若 `EnableAssessment` 未设为 `true`，该键无效果。
  * `EnableXProtectMalwareUpload`（`boolean`，Available: `macOS 15+`）：设为 `false` 时，阻止 Gatekeeper 提示用户将被拦截的恶意软件上传至 Apple 用于改进恶意软件检测。
* **官方描述文件 XML 示例（`Profile example` 原文片段，演示了 `EnableAssessment` 设为 `false` 的完整结构）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>AllowIdentifiedDevelopers</key>
            <true/>
            <key>EnableAssessment</key>
            <false/>
            <key>PayloadIdentifier</key>
            <string>com.example.mysystempolicycontrolpayload</string>
            <key>PayloadType</key>
            <string>com.apple.systempolicy.control</string>
            <key>PayloadUUID</key>
            <string>f26fc0a5-09f4-4d71-9a5c-6f1a7d30e905</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>System Policy Control</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>f379ac8d-8b9e-4e36-98e7-a43094d51e38</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SystemPolicyControl (com.apple.systempolicy.control) - Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systempolicycontrol)
