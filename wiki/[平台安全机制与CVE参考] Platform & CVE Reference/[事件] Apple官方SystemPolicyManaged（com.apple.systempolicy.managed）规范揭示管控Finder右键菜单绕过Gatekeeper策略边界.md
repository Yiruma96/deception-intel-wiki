# [事件] Apple官方SystemPolicyManaged（com.apple.systempolicy.managed）规范揭示管控Finder右键菜单绕过Gatekeeper策略边界

* **攻击类型**：高危权限诱导 · macOS Finder 上下文菜单绕过 Gatekeeper 策略边界控制与描述文件双向对抗（`com.apple.systempolicy.managed` 载荷）
* **活跃时间与地区**：macOS 10.8+ · 全球 · 依据 Apple Developer 官方设备管理文档规范披露（具体发案数与感染量原文未披露）
* **涉事软件与样本**：Apple Device Management `SystemPolicyManaged` 配置描述文件载荷（`PayloadType`: `com.apple.systempolicy.managed`）；核心控制键值 `DisableOverride`（`boolean`，默认 `false`）；官方示例标识包含 `com.example.myprofile`、`com.example.mysystempolicymanagedpayload`；部署条件为 Device channel（macOS）、User channel（macOS）、Allow manual install（macOS）、Allow multiple payloads（macOS），无需 Supervision（N/A）与 User-approved MDM（N/A）；无本地挂载样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与假 DMG 安装器挂载引流

* **行为序列与强迫交互**：
  1. 在未下发 `com.apple.systempolicy.managed` 且 `DisableOverride` 保持默认值 `false` 的 macOS 终端上，Finder 上下文右键菜单允许用户手动覆盖（绕过）Gatekeeper 系统评估策略。
  2. 攻击者向目标用户投递未签名或未公证的恶意软件及伪装 `.dmg` 安装镜像，利用默认开启的 Finder 右键覆写入口作为核心社工突破口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内强迫交互与「右键点击 → 打开」图文拆解绕过

* **行为序列与强迫交互**：
  1. 受害者双击挂载恶意 `.dmg` 后，若直接双击未公证应用将触发 Gatekeeper 拦截。
  2. 假安装器通过挂载窗口背景大图与箭头图文向用户发出强引导指令，诱使受害者对恶意应用图标执行「右键点击 → 打开」操作，手动触发 Finder 上下文菜单项覆写 Gatekeeper 策略并放行运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：配置描述文件 `DisableOverride` 策略边界的双向攻防控制

* **行为序列与强迫交互**：
  1. 依据 Apple Developer 官方规范，`com.apple.systempolicy.managed` 载荷通过 `DisableOverride` 布尔键直接控制是否禁用 Finder 的上下文菜单绕过项（设为 `true` 时禁用该菜单项；默认值为 `false`）。
  2. 规范同时标注该载荷支持设备通道（Device channel: macOS）、用户通道（User channel: macOS）、手动安装（Allow manual install: macOS）及多载荷并存（Allow multiple payloads: macOS）。企业或安全基线可通过下发 `DisableOverride=true` 锁死 Finder 右键绕过入口；反之，若终端遭遇恶意 MDM 或外部未受控 `.mobileconfig` 配合其他策略将 `DisableOverride` 重置或保持为 `false`，即可弱化端侧启动审查边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：未公证恶意载荷启动执行与后续收割

* **行为序列与强迫交互**：
  1. 当 `DisableOverride` 未被锁定为 `true` 时，用户按照社工引导完成右键覆写确认后，未公证恶意二进制即绕过 Gatekeeper 拦截落地运行，进而执行窃密或持久化操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键载荷类型与属性字典定义**（源自 Apple Developer `SystemPolicyManaged` 规范）：
  * `PayloadType`：`com.apple.systempolicy.managed`（macOS 10.8+）
  * `DisableOverride`（`boolean`，Default: `false`）：设为 `true` 时，禁用 Finder 用于绕过系统策略（Gatekeeper）的上下文菜单项。
* **官方描述文件 XML 示例（`Profile example` 原文片段）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>DisableOverride</key>
            <true/>
            <key>PayloadIdentifier</key>
            <string>com.example.mysystempolicymanagedpayload</string>
            <key>PayloadType</key>
            <string>com.apple.systempolicy.managed</string>
            <key>PayloadUUID</key>
            <string>4ceaeaba-dfb9-4eb2-a641-a89c472856f0</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>System Policy Managed</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>4899fa10-e6e6-4d74-9fa3-64a2feb57c8e</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SystemPolicyManaged (com.apple.systempolicy.managed) | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systempolicymanaged)
