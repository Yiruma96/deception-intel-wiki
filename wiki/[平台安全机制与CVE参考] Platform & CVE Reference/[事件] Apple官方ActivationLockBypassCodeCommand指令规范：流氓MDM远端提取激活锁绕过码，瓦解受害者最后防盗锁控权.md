# [事件] Apple官方ActivationLockBypassCodeCommand指令规范：流氓MDM远端提取激活锁绕过码，瓦解受害者最后防盗锁控权

* **攻击类型**：高危权限诱导 · 流氓 MDM（Mobile Device Management）受监管设备接管与激活锁绕过码（Activation Lock Bypass Code）远端提取机制滥用
* **活跃时间与地区**：协议规范适用版本覆盖 iOS 7.1+、iPadOS 7.1+、Mac Catalyst 7.1+、macOS 10.15+、visionOS 2.0+（文档抓取与整理时间：2026-12） · 全球 · 原文为 Apple Developer 官方 MDM 协议规范文档，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉及 Apple MDM 协议对象 `ActivationLockBypassCodeCommand`、`ActivationLockBypassCodeCommand.Command`、`ActivationLockBypassCodeResponse` 及服务端接口 `PUT https://yourmdmhost.example.com/mdm`（`RequestType`: `ActivationLockBypassCode`，关联清理命令 `Clear Activation Lock Bypass Code`）；文档示例载荷中包含 `CommandUUID`: `0001_ActivationLockBypassCode`、设备 `UDID`: `00008020-000915083C80012E`、绕过码示例 `A8QK7-GFG21-6RHT-V0U9-756P-L7E3`；攻击滥用载体为流氓 MDM 配置描述文件或预置隐藏监管态（Supervision）的二手设备；运行前提为设备通道（Device channel）及强制受监管状态（Requires supervision：iOS、macOS、visionOS）；无关联恶意二进制样本 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与设备监管权植入

* **行为序列与强迫交互**：
  1. 攻击者通过虚假企业福利、内部测试授权或低价转售预设隐藏 MDM 监管锁的二手 Apple 设备（iPhone、iPad、Mac 或 visionOS 设备），诱导或直接使受害者使用的设备纳入攻击者控制的 MDM 服务端监管（Supervision）之下。
  2. 根据 Apple 官方规范，设备在首次初始设置、抹除且未从备份恢复、或抹除后从另一台设备的备份恢复时，受监管设备（Supervised Device）会自动在本地生成与设备绑定的 Activation Lock Bypass Code（激活锁绕过码）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导受害者绑定个人账户并产生归属错觉

* **行为序列与强迫交互**：
  1. 受害者拿到设备或完成 MDM 配置后，正常登录个人 Apple Account 并开启“查找（Find My）”激活锁（Activation Lock）。
  2. 受害者误认为只要设备已绑定个人 Apple Account 且开启激活锁，设备防盗与抹除控制权便完全归属自己，从而忽略设备底层仍处于未知机构 MDM 的监管通道控制下。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：流氓 MDM 后台静默下发指令提取绕过码

* **行为序列与强迫交互**：
  1. 攻击者从其控制的 MDM 服务端经设备通道（Device channel）下发 `ActivationLockBypassCodeCommand` 指令（HTTP `PUT` 至 MDM 端点，请求体 `Content-Type: application/x-apple-aspen-mdm`）。
  2. 该指令执行无需用户弹窗确认。受监管设备收到 `RequestType` 为 `ActivationLockBypassCode` 的指令后，返回 `200 OK`（`Content-Type: application/xml`）及 `ActivationLockBypassCodeResponse` 响应，将设备专属的 `ActivationLockBypassCode` 明文字符串回传并持久化存储于攻击者服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：物理扣押或远程抹除后强行解除激活锁

* **行为序列与强迫交互**：
  1. 当发生诈骗纠纷、设备被攻击者物理扣押/窃取，或攻击者配合其他 MDM 指令对设备实施远程锁定与抹除后，设备进入激活锁验证流程。
  2. 攻击者无需知晓受害者的个人 Apple Account 账号与密码，只需在设备激活前向 Apple 激活服务器提交此前通过 `ActivationLockBypassCodeCommand` 提前抽取的绕过码，激活服务器核验通过后即可直接移除受害者的 Activation Lock，使受害者彻底丧失最后的防盗锁控权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MDM 指令可用性与权限边界**（摘自 Apple Developer 官方端点规范）：
  * **HTTP 端点与载荷类型**：`PUT https://yourmdmhost.example.com/mdm`；请求 `Content-Type: application/x-apple-aspen-mdm`；响应 `200 OK`、`Content-Type: application/xml`。
  * **适用通道与监管门槛**：
    * `Device channel`：`iOS, macOS, visionOS`
    * `User channel`：`N/A`
    * `Requires supervision`：`iOS, macOS, visionOS`（未受监管的个人设备或普通 BYOD 的 `User Enrollment` 均无法执行该指令）
    * `Allowed in user enrollment`：`N/A`
    * `Required access right`：`N/A`
  * **绕过码生成与重置触发条件**：
    1. 设备首次设置时（Setting up the device the first time）；
    2. 抹除设备且不从备份恢复时（Erasing and not restoring the device from a backup）；
    3. 抹除设备并从另一台不同设备的备份恢复时（Erasing and restoring the device from a backup from a different device）。
* **官方 MDM 请求载荷（`ActivationLockBypassCodeCommand` XML Plist）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Command</key>
    <dict>
        <key>RequestType</key>
        <string>ActivationLockBypassCode</string>
    </dict>
    <key>CommandUUID</key>
    <string>0001_ActivationLockBypassCode</string>
</dict>
</plist>
```

* **官方 MDM 响应载荷（`ActivationLockBypassCodeResponse` XML Plist）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>ActivationLockBypassCode</key>
    <string>A8QK7-GFG21-6RHT-V0U9-756P-L7E3</string>
    <key>CommandUUID</key>
    <string>0001_ActivationLockBypassCode</string>
    <key>Status</key>
    <string>Acknowledged</string>
    <key>UDID</key>
    <string>00008020-000915083C80012E</string>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ActivationLockBypassCodeCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/activationlockbypasscodecommand)
  * [Activation Lock Bypass Code | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/activation-lock-bypass-code-command)
