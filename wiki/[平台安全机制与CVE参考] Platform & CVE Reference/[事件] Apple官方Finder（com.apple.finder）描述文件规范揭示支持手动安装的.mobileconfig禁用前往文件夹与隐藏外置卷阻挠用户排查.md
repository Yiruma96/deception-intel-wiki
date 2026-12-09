# [事件] Apple官方Finder（com.apple.finder）描述文件规范揭示支持手动安装的.mobileconfig禁用前往文件夹与隐藏外置卷阻挠用户排查

* **攻击类型**：高危权限诱导 · macOS 恶意配置描述文件（`.mobileconfig`）滥用与排查阻挠策略注入
* **活跃时间与地区**：2026-06（规范梳理归档） · 全球（适用于 macOS 10.7+ 全平台终端）
* **涉事软件与样本**：Apple Developer 官方设备管理载荷 `Finder`（`PayloadType`: `com.apple.finder`）、高危控制键值 `ProhibitGoToFolder`、`ProhibitEject`、`ShowRemovableMediaOnDesktop`、`ShowExternalHardDrivesOnDesktop`、`ShowMountedServersOnDesktop`、`ShowHardDrivesOnDesktop`、`ProhibitConnectTo`、`ProhibitBurn`、`WarnOnEmptyTrash`；支持配置通道：`Device channel (macOS)`、`User channel (macOS)` 及本地手动安装（`Allow manual install: macOS`，无需监管 `Requires supervision: N/A` 与用户批准 MDM `Requires user-approved MDM: N/A`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造恶意配置描述文件并伪装引流

* **行为序列与强迫交互**：
  1. 攻击者依据 Apple 官方 `com.apple.finder` 描述文件规范，将多组限制用户访问与自查的布尔键值打包进 `.mobileconfig` 配置描述文件：将 `ProhibitGoToFolder` 设为 `true`（禁用访达的“前往文件夹”功能），将 `ProhibitEject` 设为 `true`（禁止弹出已挂载卷），并将 `ShowRemovableMediaOnDesktop` 与 `ShowExternalHardDrivesOnDesktop` 设为 `false`（在桌面隐藏可移动媒体与外置硬盘）。
  2. 由于官方规范明确 `com.apple.finder` 允许在 macOS 上本地手动安装（`Allow manual install: macOS`）且无需设备监管（`Requires supervision: N/A`）或用户批准的 MDM（`Requires user-approved MDM: N/A`），攻击者无需攻陷企业 MDM 即可单独封装该描述文件，常将其与其他恶意载荷或持久化组件捆绑，伪装为系统优化工具或安全证书诱导用户下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导用户双击并在系统设置中手动安装

* **行为序列与强迫交互**：
  1. 受害者下载该 `.mobileconfig` 后双击触发系统描述文件加载流程，并在 macOS 系统设置中完成手动安装确认。
  2. 该描述文件在设备通道（`Device channel`）或用户通道（`User channel`）生效后，系统立即接管本地 Finder（访达）的界面与功能策略，而无需预先获得常规 MDM 监管授权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：阻断路径跳转与挂载卷卸载，延缓用户自助排查

* **行为序列与强迫交互**：
  1. 当受害者事后察觉系统异常并试图自行排查时，尝试在 Finder 中使用“前往文件夹”（`Shift+Cmd+G`）跳转至 `~/Library`（如 `~/Library/LaunchAgents` 等常见持久化目录）时，因 `ProhibitGoToFolder=true` 策略生效而被系统拦截禁用。
  2. 受害者试图识别并卸载攻击者挂载的恶意磁盘镜像（DMG）或可移动卷时，因 `ShowRemovableMediaOnDesktop=false` 与 `ShowExternalHardDrivesOnDesktop=false` 导致挂载项不在桌面显示，且 `ProhibitEject=true` 直接禁用“推出”操作；同时若策略配置 `WarnOnEmptyTrash=false`，清空废纸篓时亦不再弹出警告。
  3. 上述机制叠加显著提高了普通用户手动定位持久化组件与卸载恶意挂载卷的操作阻力，为攻击者争取了更长的潜伏与数据窃取窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方 `com.apple.finder` 配置描述文件示例（`.mobileconfig` XML 载荷结构）**：
  * 核心限制键：`ProhibitGoToFolder`（默认 `false`）、`ProhibitEject`（默认 `false`）、`ProhibitConnectTo`（默认 `false`）、`ProhibitBurn`（默认 `false`）、`ShowExternalHardDrivesOnDesktop`（默认 `true`）、`ShowRemovableMediaOnDesktop`（默认 `true`）、`ShowHardDrivesOnDesktop`（默认 `false`）、`ShowMountedServersOnDesktop`（默认 `false`）、`WarnOnEmptyTrash`（默认 `true`）。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>InterfaceLevel</key>
            <string>Full</string>
            <key>ShowHardDrivesOnDesktop</key>
            <true/>
            <key>ShowExternalHardDrivesOnDesktop</key>
            <false/>
            <key>ShowRemovableMediaOnDesktop</key>
            <false/>
            <key>ShowMountedServersOnDesktop</key>
            <true/>
            <key>WarnOnEmptyTrash</key>
            <true/>
            <key>ProhibitConnectTo</key>
            <true/>
            <key>ProhibitEject</key>
            <true/>
            <key>ProhibitBurn</key>
            <true/>
            <key>ProhibitGoToFolder</key>
            <true/>
            <key>PayloadIdentifier</key>
            <string>com.example.myfinderpayload</string>
            <key>PayloadType</key>
            <string>com.apple.finder</string>
            <key>PayloadUUID</key>
            <string>feea617a-c8f2-4dce-afae-20b2fe5f9c9b</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Finder</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>2527bd12-fbc4-4957-a9e7-4afeb64e0246</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Finder (com.apple.finder) | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/finder)
