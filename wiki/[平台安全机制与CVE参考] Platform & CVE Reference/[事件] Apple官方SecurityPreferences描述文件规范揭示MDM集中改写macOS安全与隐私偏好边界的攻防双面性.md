# [事件] Apple官方SecurityPreferences描述文件规范揭示MDM集中改写macOS安全与隐私偏好边界的攻防双面性

* **攻击类型**：高危权限诱导 / 诱骗安装恶意 MDM 配置描述文件（`com.apple.preference.security`）锁死防火墙、锁屏提示与密码修改界面，剥夺用户自查与止损能力
* **活跃时间与地区**：2026-06（档案更新）· 全球 · `SecurityPreferences` 描述文件载荷支持 macOS 10.10+（原文未披露具体在野感染量或涉案金额）
* **涉事软件与样本**：
  * 官方配置描述文件载荷：`SecurityPreferences`（`PayloadType`: `com.apple.preference.security`；核心配置键：`dontAllowFireWallUI`、`dontAllowLockMessageUI`、`dontAllowPasswordResetUI`）
  * 关联联动载荷与机制：`Restrictions`、系统网络代理、根证书与登录项载荷、流氓 MDM 服务端及手动安装型 `.mobileconfig` 描述文件
  * 样本哈希与域名：原文未披露具体涉案样本 SHA-256 哈希、签名 TeamID 或钓鱼域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以企业证书或 IT 合规接入名义诱导安装恶意描述文件

* **行为序列与强迫交互**：
  1. 攻击者伪装企业内部证书、IT 合规接入或系统安全认证，通过钓鱼网页诱导个人或非受管 Mac 用户下载并安装恶意配置描述文件，或引导其将 Mac 接入攻击者控制的流氓 MDM 服务器。
  2. 依据 Apple 官方 `SecurityPreferences` 规范，该描述文件载荷同时支持 Device channel 与 User channel，并且允许手动安装（`Allow manual install: macOS`），既不强制要求设备处于监管状态（`Requires supervision: N/A`），也不强制要求用户批准的 MDM（`Requires user-approved MDM: N/A`），使得诱导单机手动安装描述文件即可直接生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：下发或注入 `SecurityPreferences` 载荷锁定系统安全偏好界面

* **行为序列与强迫交互**：
  1. 恶意描述文件安装生效或流氓 MDM 接入成功后，攻击者下发定制的 `com.apple.preference.security` 载荷。
  2. 通过将 `dontAllowFireWallUI`、`dontAllowLockMessageUI` 与 `dontAllowPasswordResetUI` 设为 `true`，恶意配置集中改写 macOS 安全与隐私偏好边界，直接禁用用户在系统设置界面修改防火墙设置、锁屏提示信息与账户密码的操作入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：联动限制、代理与根证书载荷弱化终端防线与自救门槛

* **行为序列与强迫交互**：
  1. 攻击者将 `SecurityPreferences` 与 `Restrictions`、网络代理、恶意根证书或登录项载荷组合下发，进一步弱化终端锁屏唤醒口令策略与安全预警门槛。
  2. 由于防火墙等安全偏好界面已被策略锁死，受害者在察觉异常时无法通过系统设置界面恢复防火墙规则或重设账户密码，安全自查与人工干预受阻。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：维持对受控 Mac 的长期低阻力控制

* **行为序列与强迫交互**：
  1. 借助被策略锁定的安全偏好边界及配套代理/登录项持久化配置，攻击者实现对受控 Mac 的长期低阻力控制与后续流量劫持或渗透。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **官方 `SecurityPreferences` 描述文件载荷规范与属性定义**：
  * **载荷类型标识**：`com.apple.preference.security`（适用于 `macOS 10.10+`）。
  * **核心布尔控制键（默认均为 `false`）**：
    * `dontAllowFireWallUI`（`boolean`）：设为 `true` 时，禁止用户更改防火墙设置。
    * `dontAllowLockMessageUI`（`boolean`）：设为 `true` 时，禁止用户更改锁屏提示信息。
    * `dontAllowPasswordResetUI`（`boolean`）：设为 `true` 时，禁止用户更改密码。
  * **部署可用性特征**：`Device channel: macOS`、`User channel: macOS`、`Allow manual install: macOS`、`Requires supervision: N/A`、`Requires user-approved MDM: N/A`、`Allowed in user enrollment: N/A`、`Allow multiple payloads: N/A`。
* **官方描述文件 plist 载荷结构示例**：
  ```xml
  <?xml version="1.0" encoding="UTF-8"?>
  <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
  <plist version="1.0">
  <dict>
      <key>PayloadContent</key>
      <array>
          <dict>
              <key>dontAllowFireWallUI</key>
              <true/>
              <key>PayloadIdentifier</key>
              <string>com.example.mysecuritypreferencespayload</string>
              <key>PayloadType</key>
              <string>com.apple.preference.security</string>
              <key>PayloadUUID</key>
              <string>d99bb019-a61d-447f-8fed-8f223cc56be3</string>
              <key>PayloadVersion</key>
              <integer>1</integer>
          </dict>
      </array>
      <key>PayloadDisplayName</key>
      <string>Security Preferences</string>
      <key>PayloadIdentifier</key>
      <string>com.example.myprofile</string>
      <key>PayloadType</key>
      <string>Configuration</string>
      <key>PayloadUUID</key>
      <string>b44b6a04-6527-4333-87e5-46422e8a5844</string>
      <key>PayloadVersion</key>
      <integer>1</integer>
  </dict>
  </plist>
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SecurityPreferences | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/securitypreferences)
