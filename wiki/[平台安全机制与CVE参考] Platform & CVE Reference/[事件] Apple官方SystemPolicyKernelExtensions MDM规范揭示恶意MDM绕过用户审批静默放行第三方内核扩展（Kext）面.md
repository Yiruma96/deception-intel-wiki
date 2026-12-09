# [事件] Apple官方SystemPolicyKernelExtensions MDM规范揭示恶意MDM绕过用户审批静默放行第三方内核扩展（Kext）面

* **攻击类型**：高危权限诱导 · macOS 恶意或失陷 MDM 预批准免审批第三方内核扩展（`SystemPolicyKernelExtensions` 载荷滥用）
* **活跃时间与地区**：macOS 10.13.2+（其中 `AllowNonAdminUserApprovals` 适用于 macOS 11+） · 全球 · 依据 Apple Developer 官方设备管理文档规范披露（具体发案数与感染量原文未披露）
* **涉事软件与样本**：Apple Device Management `SystemPolicyKernelExtensions` 配置描述文件载荷（`PayloadType`: `com.apple.syspolicy.kernel-extension-policy`）；核心控制属性包含 `AllowedKernelExtensions`（`SystemPolicyKernelExtensions.AllowedKernelExtensions`）、`AllowedTeamIdentifiers`（`[string]`）、`AllowNonAdminUserApprovals`（macOS 11+）与 `AllowUserOverrides`；官方示例标识包含 `ABCDE12345`、`com.example.mydriver`、`com.example.kext.mydriver`、`com.example.myprofile`、`com.example.mysystempolicykernalextensionspayload`；部署条件为 Device channel（macOS）、Requires user-approved MDM（macOS）、Allow multiple payloads（macOS），不支持 User channel、手动安装（Allow manual install: N/A）、User Enrollment（N/A）；无本地挂载样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方内核扩展常规用户审批门槛与绕过动机

* **行为序列与强迫交互**：
  1. 在正常受控的 macOS 终端上加载第三方内核扩展（Kernel Extensions，Kext）时，系统要求在「系统设置 > 隐私与安全性」偏好设置中触发用户显式点击允许及重启确认，极易引起终端用户警觉并阻断加载。
  2. 攻击者瞄准 Apple Developer 设备管理规范中的 `SystemPolicyKernelExtensions` 载荷（`com.apple.syspolicy.kernel-extension-policy`），利用 MDM 管理员预批准机制消除终端用户交互确认环节。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导注册恶意 MDM 或攻陷企业既有 MDM 获取管理权

* **行为序列与强迫交互**：
  1. 根据 Apple 官方规范 `Profile availability` 定义，`com.apple.syspolicy.kernel-extension-policy` 不支持手动安装（`Allow manual install: N/A`），仅能通过设备通道（`Device channel: macOS`）下发且要求设备启用用户批准的 MDM（`Requires user-approved MDM: macOS`）。
  2. 攻击者通过社会工程学诱导存量 Intel Mac 等目标终端注册恶意 MDM，或直接攻陷企业既有 MDM 控制面以获得合法的下发权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：下发内核扩展免审批白名单与放宽本地审批限制

* **行为序列与强迫交互**：
  1. 攻击者向目标 macOS 终端推送 `PayloadType` 为 `com.apple.syspolicy.kernel-extension-policy` 的配置描述文件，通过 `AllowedTeamIdentifiers`（允许加载的开发者 Team ID 数组）或 `AllowedKernelExtensions`（将 Team ID 映射至特定 Bundle ID 数组，官方示例亦包含空 Team ID 键 `<key></key>` 映射至 `com.example.mydriver`）将恶意或含已知漏洞的合法签名内核扩展加入始终允许加载的白名单。
  2. 此外，若需进一步在终端侧降低人为授权门槛，攻击者还可配置 `AllowUserOverrides=true`（允许用户批准配置描述文件未明确允许的额外内核扩展）及在 macOS 11+ 上配置 `AllowNonAdminUserApprovals=true`（允许非管理员用户在「安全性与隐私」偏好设置中批准额外内核扩展）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免交互加载底层内核驱动并实现高隐蔽持久化

* **行为序列与强迫交互**：
  1. 描述文件生效后，目标终端在无需弹出常规「隐私与安全性」用户允许提示的前提下直接放行加载白名单中的第三方内核扩展。
  2. 恶意或易受攻击签名内核驱动进入内核态运行，使攻击者实现超越用户态 EDR 可见性的底层持久化、系统监控与流量/键鼠窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键载荷类型与属性字典定义**（源自 Apple Developer `SystemPolicyKernelExtensions` 规范）：
  * `PayloadType`：`com.apple.syspolicy.kernel-extension-policy`（macOS 10.13.2+）
  * `AllowedKernelExtensions`（`SystemPolicyKernelExtensions.AllowedKernelExtensions`）：将 Team ID 映射至 Bundle ID 数组的字典，表示系统始终允许在计算机上加载的内核扩展集合。
  * `AllowedTeamIdentifiers`（`[string]`）：定义哪些有效签名的内核扩展可被加载的 Team ID 数组。
  * `AllowNonAdminUserApprovals`（`boolean`，Available: `macOS 11+`，Default: `false`）：设为 `true` 时，非管理员用户可在 Security & Privacy 偏好设置中批准额外的内核扩展。
  * `AllowUserOverrides`（`boolean`，Default: `false`）：设为 `true` 时，用户可批准配置描述文件未明确允许的额外内核扩展。
* **官方描述文件 XML 示例（`Profile example` 原文片段）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>AllowUserOverrides</key>
            <false/>
            <key>AllowedTeamIdentifiers</key>
            <array>
                <string>ABCDE12345</string>
            </array>
            <key>AllowedKernelExtensions</key>
            <dict>
                <key></key>
                <array>
                    <string>com.example.mydriver</string>
                </array>
                <key>ABCDE12345</key>
                <array>
                    <string>com.example.kext.mydriver</string>
                </array>
            </dict>
            <key>PayloadIdentifier</key>
            <string>com.example.mysystempolicykernalextensionspayload</string>
            <key>PayloadType</key>
            <string>com.apple.syspolicy.kernel-extension-policy</string>
            <key>PayloadUUID</key>
            <string>3202f59b-3583-4e6c-82ae-776f3c815df1</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>System Policy Kernal Extension</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>d9fa7f5b-713d-48f8-a8bd-219cf3061873</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SystemPolicyKernelExtensions | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systempolicykernelextensions)
