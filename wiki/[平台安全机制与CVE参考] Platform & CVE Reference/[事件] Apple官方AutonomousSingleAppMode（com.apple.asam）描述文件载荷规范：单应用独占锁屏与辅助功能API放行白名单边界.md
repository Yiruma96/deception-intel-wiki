# [事件] Apple官方AutonomousSingleAppMode（com.apple.asam）描述文件载荷规范：单应用独占锁屏与辅助功能API放行白名单边界

* **攻击类型**：高危权限诱导 · 流氓 MDM（Mobile Device Management）自主单应用模式配置载荷（`com.apple.asam`）滥用、强锁屏勒索与辅助功能（Accessibility APIs）特权静默放行
* **活跃时间与地区**：规范适用版本为 macOS 10.13.4+（文档抓取与整理时间：2026-12） · 全球 · 原文为 Apple Developer 官方配置描述文件载荷规范文档，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉及 Apple 配置描述文件载荷 `AutonomousSingleAppMode`（`PayloadType`: `com.apple.asam`）、`AutonomousSingleAppMode.AllowedApplicationsItem`（构成必需数组属性 `AllowedApplications`，包含 `BundleIdentifier` 与 `TeamIdentifier`）、外层 `Configuration` 描述文件（示例 `PayloadDisplayName`: `Autonomous Single App Mode`）；文档示例配置中包含 `BundleIdentifier`: `com.apple.safari`、`TeamIdentifier`: `team-id`、`PayloadIdentifier`: `com.example.myasampayload` / `com.example.profile`、`PayloadUUID`: `c324fd3e-d98a-4ea8-818a-5991024cddd0` / `467ab3a0-9423-4c16-a05c-5c99d771088f`；运行前提为 macOS 设备通道（Device channel：macOS）且强制要求经由用户批准的 MDM 服务器安装（Requires user-approved MDM：macOS），不支持手动安装（Allow manual install：N/A）；无关联恶意二进制样本 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工诱骗个人设备接入流氓 MDM（User-Approved MDM）

* **行为序列与强迫交互**：
  1. 攻击者以应用内测解锁、网络加速、企业安全认证或远程办公配置等借口，诱导受害者下载配置描述文件并在 macOS 系统设置中完成安装与信任批准。
  2. 一旦受害者批准该 MDM 注册，攻击者控制的流氓 MDM 后台即获得“用户批准的 MDM（User-Approved MDM）”资质，满足了后续推送 `com.apple.asam` 高危载荷的前置条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：静默部署恶意应用并构造 `com.apple.asam` 白名单载荷

* **行为序列与强迫交互**：
  1. 攻击者先行向受管 macOS 终端安装预先准备的勒索、钓鱼或监控应用。
  2. 随后，攻击者在 MDM 服务端构造 `PayloadType` 为 `com.apple.asam` 的配置描述文件，并在必需属性 `AllowedApplications` 数组中写入 `AutonomousSingleAppMode.AllowedApplicationsItem` 字典，将该恶意应用的 `BundleIdentifier` 与签名团队标识 `TeamIdentifier` 列入允许名单（依据官方规范，若出现两个字典包含相同 `BundleIdentifier` 但不同 `TeamIdentifier`，系统会报错并拒绝安装该描述文件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程下发 `com.apple.asam` 静默授予辅助功能（Accessibility APIs）权限

* **行为序列与强迫交互**：
  1. 攻击者通过 User-Approved MDM 设备通道将唯一允许安装的一份 `com.apple.asam` 描述文件推送至受害者 Mac（该载荷禁止本地手动安装，且系统仅允许存在一份同类型描述文件）。
  2. 描述文件落地后，系统直接向 `AllowedApplications` 名单中的恶意应用授予访问辅助功能 API（Accessibility APIs）的底层特权，绕开了常规应用须诱导用户手动前往系统隐私面板勾选放行的交互摩擦。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：自主进入单应用锁屏并实施键盘记录与跨上下文 UI 操控

* **行为序列与强迫交互**：
  1. 列入白名单的恶意应用在运行时自主进入单应用独占模式（Autonomous Single App Mode），将受控 macOS 设备锁死在单一勒索付款或钓鱼界面内，阻断用户正常切换窗口与退出操作。
  2. 依据 Apple 官方文档的明确风险界定，列入该描述文件的应用不仅可锁定界面，还直接拥有对系统的底层访问能力，包括但不限于全局键盘记录（key logging）以及在应用自身上下文之外操控其他用户界面（user interface manipulation outside the app’s context），可借此实施凭据窃取、系统设置篡改及持续锁屏勒索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **载荷权限边界与安全风险警示**（摘自 Apple Developer 官方规范）：
  * **核心属性**：`AllowedApplications`（`[AutonomousSingleAppMode.AllowedApplicationsItem]`，Required），指定系统为其授予 Accessibility APIs 访问权限的应用列表。
  * **官方高危权限警示**：`Apps listed in this profile have low-level access to the system, including, but not limited to, key logging and user interface manipulation outside the app’s context.`（此描述文件中列出的应用具有系统底层访问权限，包括但不限于键盘记录以及在应用上下文之外的用户界面操控。）
  * **校验与部署限制**：
    * 系统仅允许安装一份 `com.apple.asam` 描述文件（`Allow multiple payloads: N/A`）。
    * 若两个字典条目具有相同的 `BundleIdentifier` 但不同的 `TeamIdentifier`，将触发错误并导致系统拒绝安装。
    * `Device channel`：`macOS`；`User channel`：`N/A`；`Allow manual install`：`N/A`；`Requires supervision`：`N/A`；`Requires user-approved MDM`：`macOS`；`Allowed in user enrollment`：`N/A`。
* **官方 `com.apple.asam` 配置描述文件示例（XML Plist）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>AllowedApplications</key>
            <array>
                <dict>
                    <key>BundleIdentifier</key>
                    <string>com.apple.safari</string>
                    <key>TeamIdentifier</key>
                    <string>team-id</string>
                </dict>
            </array>
            <key>PayloadIdentifier</key>
            <string>com.example.myasampayload</string>
            <key>PayloadType</key>
            <string>com.apple.asam</string>
            <key>PayloadUUID</key>
            <string>c324fd3e-d98a-4ea8-818a-5991024cddd0</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Autonomous Single App Mode</string>
    <key>PayloadIdentifier</key>
    <string>com.example.profile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>467ab3a0-9423-4c16-a05c-5c99d771088f</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AutonomousSingleAppMode | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/autonomoussingleappmode)
