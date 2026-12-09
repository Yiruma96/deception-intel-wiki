# [事件] Apple官方AccountConfigurationCommand指令规范（macOS 10.11+）：流氓MDM远端静默创建本地管理员后门账户机理

* **攻击类型**：高危权限诱导 / 流氓 MDM（移动设备管理）远端配置指令滥用与静默植入本地管理员后门账户机理
* **活跃时间与地区**：macOS 10.11+（持续适用于支持设备监管的现代 macOS 终端） · 全球 · Apple 开发者官方文档规范（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：MDM 指令对象 `AccountConfigurationCommand`（`AccountConfigurationCommand.Command`）与对应响应对象 `AccountConfigurationResponse`；Web 服务端点规范为 `PUT https://yourmdmhost.example.com/mdm`（请求体 `Content-Type: application/x-apple-aspen-mdm`，响应 `200 OK`、`Content-Type: application/xml`）；支持设备通道（Device channel: `macOS`），严格要求设备处于受监管状态（`Requires supervision: macOS`），不支持用户通道与用户注册（User enrollment）；关键字段包括 `RequestType`（`AccountConfiguration`）、`AutoSetupAdminAccounts`（含 `fullName`、`shortName`、`hidden`、`passwordHash`）、`DontAutoPopulatePrimaryAccountInfo`、`LockPrimaryAccountInfo`、`PrimaryAccountFullName`、`PrimaryAccountUserName`、`SetPrimarySetupAccountAsRegularUser`、`SkipPrimarySetupAccountCreation`；关联远程控制指令：`Enable Remote Desktop`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：二手受监管设备流转或开箱设置阶段诱导接入流氓 MDM

* **行为序列与强迫交互**：
  1. 受害者购入暗藏黑产监管配置（或未解除 ADE/DEP 监管绑定）的二手 Mac 设备，或在设备初始化开箱设置（initial device setup）与办公环境配置流程中被诱导接入攻击者控制的流氓 MDM 服务器。
  2. 由于 Apple 官方规范限定 `AccountConfigurationCommand` 仅在设备处于受监管（supervision）状态下的初始设置期间生效（设备从一个 MDM 服务器迁移至另一个 MDM 服务器时会忽略该指令），攻击者专门利用初始激活注册窗口获取该高危权限指令的执行资格。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：流氓 MDM 服务端远端下发 AccountConfigurationCommand

* **行为序列与强迫交互**：
  1. 设备接入受控 MDM 服务端后，服务端向受管 macOS 终端通过 `Content-Type: application/x-apple-aspen-mdm` 下发 `AccountConfigurationCommand`（`RequestType: AccountConfiguration`）与唯一 `CommandUUID`。
  2. 指令体内的 `AutoSetupAdminAccounts` 数组预先嵌入攻击者设定的本地管理员账户参数，包括 `fullName`、`shortName`、布尔标志 `hidden` 以及经 `SALTED-SHA512-PBKDF2`（含 `entropy`、`salt`、`iterations`）编码的 `passwordHash`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内静默创建隐藏管理员账户并可同步降级用户主账户

* **行为序列与强迫交互**：
  1. macOS 系统底层在设备初始化阶段静默执行该指令，自动创建攻击者预设的本地管理员账户；若恶意指令将 `hidden` 设为 `true`，该管理员账户可在登录界面与常规视图中隐蔽存在，受害者难以从直观交互中察觉。
  2. 同时，攻击者可通过 `PrimaryAccountFullName`、`PrimaryAccountUserName`、`LockPrimaryAccountInfo` 及 `SetPrimarySetupAccountAsRegularUser: true` 等字段约束受害者在 Setup Assistant 中创建的主账户，将其直接降级为普通标准用户（Regular User）而非管理员，形成“受害者仅持有低权限标准账户、攻击者暗握本地隐藏管理员权限”的不对称控制格局。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：设备回传确认并长期维系脱离 MDM 后的本机持久化后门

* **行为序列与强迫交互**：
  1. 设备执行完成后向 MDM 服务端返回 `200 OK` 与 `AccountConfigurationResponse` XML 响应，包含 `CommandUUID`、`Status: Acknowledged` 以及设备唯一标识符 `UDID`。
  2. 此后攻击者可结合同属设备管理框架下的 `Enable Remote Desktop`（远程桌面启用指令）或开启 SSH 远程登录，随时凭该后门管理员账户远程登入并完全控制整机；即便后续终端离线或尝试剥离 MDM 配置，已写入本机目录服务的本地管理员后门账户仍可长期保留最高管理权限。终端侧需通过核查本地用户列表（如 `dscl . list /Users`）与 `admin` 管理员组成员（如 `dseditgroup -o read admin`）排查非本人创建的未知或隐藏管理员账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **指令通道与权限前提（源自 Apple 官方文档）**：
  * 请求方式与内容类型：`PUT https://yourmdmhost.example.com/mdm`，`Content-Type: application/x-apple-aspen-mdm`。
  * 生效前提：`Device channel: macOS`、`Requires supervision: macOS`、`User channel: N/A`、`Allowed in user enrollment: N/A`。
  * 生命周期限制：仅在初始设备设置（initial device setup）期间由设备使用，跨 MDM 服务器迁移时忽略。

* **Apple 官方 `AccountConfigurationCommand` 请求与响应 XML Plist 示例**：

```xml
<!-- Request (Content-Type: application/x-apple-aspen-mdm) -->
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Command</key>
    <dict>
        <key>AutoSetupAdminAccounts</key>
        <array>
            <dict>
                <key>fullName</key>
                <string>Administrator</string>
                <key>hidden</key>
                <false/>
                <key>shortName</key>
                <string>admin</string>
                <key>passwordHash</key>
                <data>
                    PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4K
                    PCFET0NUWVBFIHBsaXN0IFBVQkxJQyAiLS8vQXBwbGUvL0RURCBQ
                    TElTVCAxLjAvL0VOIiAiaHR0cDovL3d3dy5hcHBsZS5jb20vRFRE
                    cy9Qcm9wZXJ0eUxpc3QtMS4wLmR0ZCI+CjxwbGlzdCB2ZXJzaW9u
                    PSIxLjAiPgo8ZGljdD4KCTxrZXk+U0FMVEVELVNIQTUxMi1QQktE
                    RjI8L2tleT4KCTxkaWN0PgoJCTxrZXk+ZW50cm9weTwva2V5PgoJ
                    CTxkYXRhPgoJCXJiSXZtVGlQQlJ3cWZ6dmFQQnhPT1VLRHVnTnRM
                    YVVQZ2lIVnpBUWNsNDNjSmUzaGZ6ZW05TDVhczAyRQoJCXp2TEFl
                    aTJFT0tqMFNaOENpKzNXV0tQN2orMklSdWU0T1ZyTzBsYnhGOHR5
                    K3pZb0hTMTVRU3hGcUplagoJCU5qdkk1NTk1N1JjZUVLaXFSRjZ1
                    UEpQUTYvbUxEc0xnSTR4dko3NVpEa0JlYW51QkI0TT0KCQk8L2Rh
                    dGE+CgkJPGtleT5zYWx0PC9rZXk+CgkJPGRhdGE+CgkJTXVpS2g1
                    MjR3QkJMV0ZoQ3lzRFIzRnJPOGM0WlFIUGZTRE5JbDZvQjlCST0K
                    CQk8L2RhdGE+CgkJPGtleT5pdGVyYXRpb25zPC9rZXk+CgkJPGlu
                    dGVnZXI+NDAwMDA8L2ludGVnZXI+Cgk8L2RpY3Q+CjwvZGljdD4K
                    PC9wbGlzdD4K
                </data>
            </dict>
        </array>
        <key>DontAutoPopulatePrimaryAccountInfo</key>
        <false/>
        <key>LockPrimaryAccountInfo</key>
        <true/>
        <key>PrimaryAccountFullName</key>
        <string>User</string>
        <key>PrimaryAccountUserName</key>
        <string>user</string>
        <key>RequestType</key>
        <string>AccountConfiguration</string>
        <key>SetPrimarySetupAccountAsRegularUser</key>
        <true/>
        <key>SkipPrimarySetupAccountCreation</key>
        <false/>
    </dict>
    <key>CommandUUID</key>
    <string>0001_AccountConfiguration</string>
</dict>
</plist>
```

```xml
<!-- Response (200 OK, Content-Type: application/xml) -->
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CommandUUID</key>
    <string>0001_AccountConfiguration</string>
    <key>Status</key>
    <string>Acknowledged</string>
    <key>UDID</key>
    <string>91FE0F6E-F91C-589A-95E6-02835CE7126D</string>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AccountConfigurationCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/accountconfigurationcommand)
  * [Account Configuration | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/account-configuration-command)
