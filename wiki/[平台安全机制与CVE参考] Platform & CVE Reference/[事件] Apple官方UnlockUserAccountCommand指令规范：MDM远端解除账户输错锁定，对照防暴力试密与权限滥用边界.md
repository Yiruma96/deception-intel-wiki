# [事件] Apple官方UnlockUserAccountCommand指令规范：MDM远端解除账户输错锁定，对照防暴力试密与权限滥用边界

* **攻击类型**：高危权限诱导 · MDM 高危远控指令滥用（远端调用 `UnlockUserAccountCommand` 重置本地账户输错密码锁定以削弱防暴力试密保护）
* **活跃时间与地区**：2026-06（档案整理收录时间；规范适用 macOS 10.13+，官方文档页面发布时间为 2026-12-07） · 全球 · 原始技术规范未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：MDM Web Service Endpoint `PUT https://yourmdmhost.example.com/mdm`；请求指令对象 `UnlockUserAccountCommand`（`RequestType: UnlockUserAccount`，`Content-Type: application/x-apple-aspen-mdm`）；响应对象 `UnlockUserAccountResponse`（`Content-Type: application/xml`，返回 `Status: Acknowledged`）；所需访问权限 `DeviceLockAndRemovePasscode`；通道与环境要求：`Device channel: macOS`、`User channel: N/A`、`Requires supervision: macOS`、`Allowed in user enrollment: N/A`；关联高敏密码管理指令：`Clear Passcode`、`Clear Restrictions Password`、`Set Auto Admin Password`、`Set Firmware Password`、`Verify Firmware Password`；未披露具体在野恶意样本哈希或域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标设备受控纳管与本地账户输错锁定触发

* **行为序列与强迫交互**：
  1. 目标 macOS 设备（macOS 10.13+）处于受监管模式（`Requires supervision: macOS`）并接入 MDM 设备通道（`Device channel: macOS`）；攻击者通过诱导注册流氓 MDM，或利用社工/远控手段渗透攻陷企业 MDM 管理后台并窃取具备 `DeviceLockAndRemovePasscode` 权限的管理员凭证。
  2. 在物理接触设备或远程桌面会话中尝试对目标本地用户账户（如示例载荷中的 `UserName: graham`）进行口令猜解时，因连续输错登录密码次数达到系统阈值，macOS 触发账户锁定机制，阻断后续登录尝试。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原旧档案指出相关远控与权限滥用前序可涉及「企业财税通知 / 官方技术支持 / 办公软件更新文字」等社工话术配合桌面远控介入；Apple 官方《Unlock User Account》文档本身为服务端指令规范，未披露具体在野诱骗原话。

#### 阶段 2：经由 MDM 通道下发 `UnlockUserAccountCommand` 远端解锁指令

* **行为序列与强迫交互**：
  1. 攻击者通过失陷的企业 MDM 服务端或自建流氓 MDM 服务器，向 `PUT https://yourmdmhost.example.com/mdm` 交互链路推送 `UnlockUserAccountCommand`（HTTP Body 媒体类型 `application/x-apple-aspen-mdm`）。
  2. 指令 XML plist 字典中指定 `RequestType` 为 `UnlockUserAccount`，`UserName` 设为被锁定的本地账户名（如 `graham`），并附带 `CommandUUID`。
  3. 依据原旧档案记录，该指令即便在设备处于 Power Nap 状态时仍可立即被接收执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：终端静默重置锁定状态并回传确认响应

* **行为序列与强迫交互**：
  1. 目标 macOS 设备校验 MDM 具备 `DeviceLockAndRemovePasscode` 权限后，解除该本地用户账户因密码连续输错触发的系统锁定。
  2. 系统随后向 MDM 返回 `200 OK` 与 `UnlockUserAccountResponse`（`Content-Type: application/xml`），其中包含匹配的 `CommandUUID`、状态 `Acknowledged` 及设备 `UDID`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：高频循环解锁配合持续口令暴力猜解

* **行为序列与强迫交互**：
  1. 在物理接触或未断开的远控界面下，攻击者借助 MDM 远端接口反复重复“口令试错触发账户锁定 → 下发 `UnlockUserAccountCommand` 立即清零锁定”的循环操作。
  2. 由此绕过 macOS 本地防连续输错锁死的防御边界，使其得以持续进行低速率或高频次本地密码暴力猜解。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MDM 接口与权限约束（摘自 Apple Developer `Unlock User Account` 官方文档）**：
  * 端点：`PUT https://yourmdmhost.example.com/mdm`
  * 支持平台与通道：`macOS 10.13+`，`Device channel: macOS`，`User channel: N/A`，`Requires supervision: macOS`，`Allowed in user enrollment: N/A`
  * 必需访问权限：`DeviceLockAndRemovePasscode`
  * 请求/响应媒体类型：请求 `application/x-apple-aspen-mdm`；响应 `application/xml`（`200 OK`）
* **官方请求指令报文示例（`UnlockUserAccountCommand`）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Command</key>
    <dict>
        <key>RequestType</key>
        <string>UnlockUserAccount</string>
        <key>UserName</key>
        <string>graham</string>
    </dict>
    <key>CommandUUID</key>
    <string>0001_UnlockUserAccount</string>
</dict>
</plist>
```

* **官方设备响应报文示例（`UnlockUserAccountResponse`）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CommandUUID</key>
    <string>0001_UnlockUserAccount</string>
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
  * [Unlock User Account | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/unlock-user-account-command)
