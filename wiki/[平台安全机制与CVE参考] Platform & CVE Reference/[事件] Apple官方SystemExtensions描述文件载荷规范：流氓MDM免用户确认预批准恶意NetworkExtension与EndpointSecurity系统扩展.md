# [事件] Apple官方SystemExtensions描述文件载荷规范：流氓MDM免用户确认预批准恶意NetworkExtension与EndpointSecurity系统扩展

* **攻击类型**：高危权限诱导 · macOS 流氓 MDM 预批准恶意系统扩展（`SystemExtensions` 描述文件载荷滥用）
* **活跃时间与地区**：macOS 10.15+（含 macOS 11.3 动态激活行为、macOS 12+ 自移除控制及 macOS 15+ 防卸载控制） · 全球 · 依据 Apple Developer 官方设备管理文档规范披露（具体发案数与感染量原文未披露）
* **涉事软件与样本**：Apple Device Management `SystemExtensions` 配置描述文件载荷（`PayloadType`: `com.apple.system-extension-policy`）；涉事系统扩展类型包含 `DriverExtension`（DriverKit）、`NetworkExtension`（透明代理/VPN/内容过滤）与 `EndpointSecurityExtension`（全系统进程与文件事件审计）；官方示例标识包含 `com.example.myprofile`、`com.example.mysystemextensionpayload`、`com.apple.nsextension`、`com.apple.share.System.send`；涉及系统接口 `OSSystemExtensionRequest.activationRequest(forExtensionWithIdentifier:queue:)` 与 `OSSystemExtensionDeactivationRequest`；部署条件为 Device channel（macOS）、Requires user-approved MDM（macOS）、Allow multiple payloads（macOS），不支持 User channel、手动安装（Allow manual install: N/A）、User Enrollment（N/A）；无本地挂载样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：常规系统扩展审批阻断与 MDM 绕过动机

* **行为序列与强迫交互**：
  1. 在未受管 macOS 终端上，第三方应用若直接调用 `OSSystemExtensionRequest.activationRequest(forExtensionWithIdentifier:queue:)` 激活 `NetworkExtension`（透明代理/VPN/内容过滤）或 `EndpointSecurityExtension`（全系统监控）等高敏用户态系统扩展，必须触发系统安全拦截并要求管理员在「系统设置 > 隐私与安全性」中手动授权放行，极易暴露攻击企图。
  2. 攻击者转向滥用 Apple `SystemExtensions` 设备管理载荷（`com.apple.system-extension-policy`），通过预先批准指定 `TeamIdentifier` 或扩展 `BundleIdentifier`，在受管设备上消除人工管理员授权步骤。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：社工诱骗受害者注册需用户批准的流氓 MDM

* **行为序列与强迫交互**：
  1. 根据 Apple Developer 官方规范 `Profile availability` 定义，`SystemExtensions` 载荷不支持手动直接安装（`Allow manual install: N/A`）和用户通道（`User channel: N/A`），但要求目标设备处于用户批准的 MDM（`Requires user-approved MDM: macOS`）且通过设备通道（`Device channel: macOS`）下发。
  2. 攻击者通过社会工程学手段诱骗个人或非受管 Mac 用户完成流氓 MDM 注册并点击批准管理配置，从而打通设备通道的配置下发权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默推送预批准载荷并零弹窗激活恶意系统扩展

* **行为序列与强迫交互**：
  1. 攻击者通过已获取的 MDM 设备通道下发 `PayloadType` 为 `com.apple.system-extension-policy` 的配置描述文件，利用 `AllowedTeamIdentifiers`（允许加载的开发者 Team ID 数组）或 `AllowedSystemExtensions`（将 Team ID 映射至指定 Bundle ID 数组）预先批准恶意系统扩展；若未在 `AllowedSystemExtensionTypes` 中显式限制类型，系统默认允许该 Team ID 下的全部扩展类型（`DriverExtension`、`NetworkExtension`、`EndpointSecurityExtension`）。
  2. 攻击者还可将 `AllowUserOverrides` 设为 `false`（多描述文件共存时任意一个设为 `false` 即生效），限制用户再自行审批其他未在描述文件中明确放行的扩展。
  3. 紧接着经 MDM 安装携带恶意扩展的宿主应用并调用 `activationRequest(forExtensionWithIdentifier:queue:)`；依据 macOS 11.3+ 机制，即便扩展处于待定（pending）状态，一旦安装允许该扩展的描述文件即可直接完成激活，完全跳过管理员隐私审批界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全机流量劫持、系统监控与 macOS 15+ 防卸载持久化

* **行为序列与强迫交互**：
  1. 恶意 `NetworkExtension` 或 `EndpointSecurityExtension` 静默激活后，持续对终端网络流量实施透明代理/过滤劫持或对全系统进程与文件事件进行隐蔽监控。
  2. 在 macOS 15+ 环境下，攻击者可进一步在载荷中配置 `NonRemovableFromUISystemExtensions`（禁止用户从系统设置或 Finder 禁用/卸载）与 `NonRemovableSystemExtensions`（在开启 SIP 时禁止禁用或卸载指定扩展），实现长期抗清理持久化；同时 `RemovableSystemExtensions`（macOS 12+）允许授权扩展通过 `OSSystemExtensionDeactivationRequest` 自行卸载而无需管理员认证，且不得与上述两项不可移除字典存在重叠。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键载荷类型与属性字典定义**（源自 Apple Developer `SystemExtensions` 规范）：
  * `PayloadType`：`com.apple.system-extension-policy`（macOS 10.15+）
  * `AllowedSystemExtensions`（`SystemExtensions.AllowedSystemExtensions`）：Team ID 到 Bundle ID 数组的映射字典；免除调用 `activationRequest(forExtensionWithIdentifier:queue:)` 时的管理员授权；同一 Team ID 不得同时出现在 `AllowedTeamIdentifiers` 与本字典中。
  * `AllowedSystemExtensionTypes`（`SystemExtensions.AllowedSystemExtensionTypes`）：Team ID 到允许类型数组（`DriverExtension`、`NetworkExtension`、`EndpointSecurityExtension`）的映射；若缺省某 Team ID 条目则允许全部类型。
  * `AllowedTeamIdentifiers`（`[string]`）：允许加载的签名系统扩展 Team ID 数组。
  * `AllowUserOverrides`（`boolean`，默认 `true`）：设为 `false` 时禁止用户审批描述文件未显式允许的额外系统扩展。
  * `NonRemovableFromUISystemExtensions`（`macOS 15+`）：禁止从 System Settings 或 Finder 禁用或卸载的系统扩展映射。
  * `NonRemovableSystemExtensions`（`macOS 15+`）：开启 SIP 时禁止禁用或卸载的系统扩展映射。
  * `RemovableSystemExtensions`（`macOS 12+`）：允许应用调用 `OSSystemExtensionDeactivationRequest` 免管理员授权自行停用的系统扩展映射。
* **官方描述文件 XML 示例（`Profile example` 原文片段）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>AllowedExtensions</key>
            <array>
                <string>com.apple.share.System.send</string>
            </array>
            <key>PayloadIdentifier</key>
            <string>com.example.mysystemextensionpayload</string>
            <key>PayloadType</key>
            <string>com.apple.nsextension</string>
            <key>PayloadUUID</key>
            <string>3b378001-8cff-4bde-a6af-843fdb02f36d</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>System Extensions</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>2e880ad8-e49e-47af-b416-7e6c3fba9df2</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SystemExtensions | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systemextensions)
