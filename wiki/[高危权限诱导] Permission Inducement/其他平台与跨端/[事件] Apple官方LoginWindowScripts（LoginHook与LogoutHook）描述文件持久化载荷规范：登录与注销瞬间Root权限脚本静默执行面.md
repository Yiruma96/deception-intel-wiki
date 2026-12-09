# [事件] Apple官方LoginWindowScripts（LoginHook与LogoutHook）描述文件持久化载荷规范：登录与注销瞬间Root权限脚本静默执行面

* **攻击类型**：高危权限诱导 / 恶意配置描述文件（`.mobileconfig`）持久化驻留（利用 `com.apple.mcxloginscripts` 设备通道载荷与 `LoginHook` / `LogoutHook` 在登录与注销瞬间以高权限静默执行脚本）
* **活跃时间与地区**：2026-06（档案记录；机制适用于 macOS 10.7+）· 全球 · 原文未披露具体在野发案数或感染规模
* **涉事软件与样本**：
  * 官方描述文件载荷规范：`LoginWindowScripts`（`PayloadType`: `com.apple.mcxloginscripts`）
  * 关键系统配置文件与键值：`/var/root/Library/Preferences/com.apple.loginwindow.plist`（包含 `EnableMCXLoginScripts`、`LoginHook`、`LogoutHook`）
  * 载荷核心字段：`loginscripts`、`logoutscripts`（类型为 `[LoginWindowScripts.ScriptsItems]`，字典内含 `filename`、`filedata`）、`skipLoginHook`（默认 `false`）、`skipLogoutHook`（默认 `false`）
  * 通道与安装权限属性：支持设备通道（`Device channel: macOS`）与手动安装（`Allow manual install: macOS`）；用户通道、监管要求、用户批准 MDM 及多载荷均为 `N/A`
  * 样本哈希与涉诈域名：原文未披露具体在野恶意样本 SHA-256 或 C2 域名（官方配置示例中的占位标识为 `com.example.myprofile`、`com.example.myloginwindowscriptspayload` 与示例文件名 `ping.sh`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意 MDM 或配置描述文件下发与诱导安装

* **行为序列与强迫交互**：
  1. 攻击者通过流氓 MDM 服务器或伪装为企业配置描述文件的 `.mobileconfig` 文件，向 macOS 设备通道下发包含 `LoginWindowScripts`（`com.apple.mcxloginscripts`）的载荷。
  2. 依据 Apple Developer 官方《LoginWindowScripts》规范，该载荷不仅支持 macOS 设备通道，还标记为允许手动安装（`Allow manual install: macOS`），且不强制要求设备处于受监管状态（Supervision: `N/A`）或已通过用户批准的 MDM（User-approved MDM: `N/A`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：写入 `com.apple.loginwindow.plist` 钩子与配置脚本路径

* **行为序列与强迫交互**：
  1. 描述文件安装或由提权操作注入生效后，载荷配置 `loginscripts` 与 `logoutscripts` 字典数组中的可执行脚本数据（`filedata` 与 `filename`），并将指向预先落地或脚本目录中恶意可执行文件的路径写入 `/var/root/Library/Preferences/com.apple.loginwindow.plist` 的 `LoginHook` 与 `LogoutHook` 字符串键。
  2. 依据官方规范说明，系统需在 `/var/root/Library/Preferences/com.apple.loginwindow.plist` 中将 `EnableMCXLoginScripts` 设置为 `true` 方可启用该 MCX 登录/注销脚本载荷（否则系统将忽略该载荷），且当 `skipLoginHook` / `skipLogoutHook` 保持默认值 `false` 时才会执行对应钩子脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：登录与注销瞬间高权限静默触发并绕过常规登录项检查

* **行为序列与强迫交互**：
  1. 受害者此后每次登录或注销 macOS 桌面时，`Loginwindow` 进程自动读取 `/var/root/Library/Preferences/com.apple.loginwindow.plist` 中配置的 `LoginHook` 或 `LogoutHook` 可执行脚本路径。
  2. 系统在用户登录或注销瞬间于后台以 Root 级高权限自动静默触发目标脚本，并将当前用户名作为参数传入该脚本执行；由于该机制独立于普通用户常规核查的「系统设置 > 登录项（Login Items）」列表，具备极强的驻留隐蔽性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方 `LoginWindowScripts` 描述文件完整结构示例（`com.apple.mcxloginscripts`）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>loginscripts</key>
            <array>
                <dict>
                    <key>filedata</key>
                    <data>ExampleD</data>
                    <key>filename</key>
                    <string>ping.sh</string>
                </dict>
            </array>
            <key>skipLoginHook</key>
            <true/>
            <key>skipLogoutHook</key>
            <true/>
            <key>PayloadIdentifier</key>
            <string>com.example.myloginwindowscriptspayload</string>
            <key>PayloadType</key>
            <string>com.apple.mcxloginscripts</string>
            <key>PayloadUUID</key>
            <string>2bcd5563-f44d-4f74-b706-050a628c0caf</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Login Window Scripts</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>5cbf617d-16a5-4564-ba2c-728fd7f7d732</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

* **持久化关键配置键与触发约束**：
  * 描述文件载荷类型：`PayloadType` 为 `com.apple.mcxloginscripts`。
  * 字典属性：`loginscripts`（登录时运行的脚本字典数组）、`logoutscripts`（注销时运行的脚本字典数组）、`skipLoginHook`（布尔值，默认 `false`；设为 `true` 时跳过执行）、`skipLogoutHook`（布尔值，默认 `false`；设为 `true` 时跳过执行）。
  * 宿主偏好文件依赖：`/var/root/Library/Preferences/com.apple.loginwindow.plist` 中的 `EnableMCXLoginScripts`（需设为 `true` 才生效）及 `LoginHook`、`LogoutHook` 字符串路径键；触发执行时系统自动把当前用户名作为参数传给对应可执行文件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [LoginWindowScripts | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/loginwindowscripts)
