# [事件] Apple官方AppLock（com.apple.app.lock）单应用锁定描述文件载荷规范：强锁屏Kiosk模式被流氓MDM滥用为勒索锁机面

* **攻击类型**：高危权限诱导 · 流氓 MDM（Mobile Device Management）单应用模式配置载荷（`com.apple.app.lock`）滥用与强锁屏勒索
* **活跃时间与地区**：规范适用版本覆盖 iOS 6.0+、iPadOS 6.0+、Mac Catalyst 6.0+、tvOS 10.2+（文档抓取与整理时间：2026-12） · 全球 · 原文为 Apple Developer 官方配置描述文件载荷规范文档，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉及 Apple 配置描述文件载荷 `AppLock`（`PayloadType`: `com.apple.app.lock`）、`AppLock.App`（必需字典，指定唯一可用应用的 `Identifier`）、外层 `Configuration` 描述文件（示例 `PayloadDisplayName`: `Single App Mode`）；文档示例配置中包含 `App.Identifier`: `com.apple.mobilenotes`、`PayloadIdentifier`: `com.example.myapplockpayload` / `com.example.myprofile`、`PayloadUUID`: `dc0c6fdd-aae0-4fd0-a19c-861ba28f4c55` / `736f867e-3972-4889-aa68-7ce5be12eff6`；现实滥用载体为流氓 MDM 描述文件或隐藏监管态二手设备下发的自制勒索/催收 App；运行前提为设备通道（Device channel：iOS、Shared iPad、tvOS）及强制受监管状态（Requires supervision：iOS、tvOS）；无关联恶意二进制样本 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：受监管状态植入与流氓 MDM 管控建立

* **行为序列与强迫交互**：
  1. 受害者购买了暗藏黑产 MDM 监管态（Supervision）的二手 iPhone/iPad 设备，或在“应用内测解锁”“网络加速”“安全认证”等借口下被诱导将个人设备纳入攻击者控制的流氓 MDM 监管之中。
  2. 由于 `AppLock` 载荷强制要求设备处于受监管状态（`Requires supervision: iOS, tvOS`），一旦设备完成监管注册，攻击者即具备经 MDM 设备通道下发系统级单应用锁定描述文件的权限基础。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：先期部署目标勒索应用并构造 `com.apple.app.lock` 载荷

* **行为序列与强迫交互**：
  1. 依据 Apple 官方《AppLock》规范限制，管理员仅可在目标应用安装完成后使用 `AppLock` 载荷（“Only use an app lock payload after installing the target app”）。
  2. 攻击者先经 MDM 通道向受管设备静默下发并安装预先定制的催收或勒索付款 App，随后构造 `PayloadType` 为 `com.apple.app.lock` 的配置描述文件，在必需字典 `App`（`AppLock.App`）中填入该恶意 App 的 Bundle Identifier。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：下发单应用锁定载荷实施物理与界面级强锁屏

* **行为序列与强迫交互**：
  1. 当受害者违约、拒绝配合或进入既定收割节点时，攻击者从流氓 MDM 后台推送该 `com.apple.app.lock` 配置描述文件（或通过受监管设备手动安装通道下发）。
  2. 描述文件生效后，设备立即被锁死在 `AppLock.App` 指定的单一应用界面内：用户无法返回主屏幕、无法切换至其他多任务应用、无法拨打求助电话，也无法打开“系统设置”手动移除该描述文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：唤醒与重启后自动回锁，维持勒索收割闭环

* **行为序列与强迫交互**：
  1. 依据 Apple 官方机制定义，只要该 `AppLock` 描述文件未被移除，设备在每次唤醒屏幕或重新启动后都会自动重新进入并锁定在该指定应用内（“With an app lock profile, the device locks to the specified app until removal of the profile. The device returns to the app automatically upon wake or restart.”）。
  2. 受害者无法通过重启设备解除锁定，完全丧失正常设备使用与端侧自救能力，只能被迫滞留于恶意软件展示的勒索付款或虚假催收界面内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **载荷约束与可用性边界**（摘自 Apple Developer 官方规范）：
  * **核心属性**：`App`（类型为 `AppLock.App` 字典，Required），用于定义受管设备上唯一允许运行的目标应用。
  * **通道与部署限制**：
    * `Device channel`：`iOS, Shared iPad, tvOS`
    * `User channel`：`N/A`
    * `Allow manual install`：`iOS, tvOS`
    * `Requires supervision`：`iOS, tvOS`（未受监管的个人设备无法生效）
    * `Requires user-approved MDM`：`N/A`
    * `Allowed in user enrollment`：`N/A`
    * `Allow multiple payloads`：`N/A`
* **官方 `com.apple.app.lock` 配置描述文件示例（XML Plist）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>App</key>
            <dict>
                <key>Identifier</key>
                <string>com.apple.mobilenotes</string>
            </dict>
            <key>PayloadIdentifier</key>
            <string>com.example.myapplockpayload</string>
            <key>PayloadType</key>
            <string>com.apple.app.lock</string>
            <key>PayloadUUID</key>
            <string>dc0c6fdd-aae0-4fd0-a19c-861ba28f4c55</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Single App Mode</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>736f867e-3972-4889-aa68-7ce5be12eff6</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AppLock | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/applock)
