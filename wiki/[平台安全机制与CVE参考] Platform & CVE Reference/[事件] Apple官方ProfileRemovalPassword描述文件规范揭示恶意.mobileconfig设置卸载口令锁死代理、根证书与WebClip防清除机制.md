# [事件] Apple官方ProfileRemovalPassword描述文件规范揭示恶意.mobileconfig设置卸载口令锁死代理、根证书与WebClip防清除机制

* **攻击类型**：高危权限诱导 · 恶意配置描述文件（`.mobileconfig`）卸载口令锁定与持久化驻留
* **活跃时间与地区**：2026-06 收录分析（规范适用 iOS 4.0+、iPadOS 4.0+、Mac Catalyst 4.0+、macOS 10.7+、tvOS 9.0+） · 全球 · 官方设备管理规范分析（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：涉事配置描述文件载荷为 `ProfileRemovalPassword`（`PayloadType` 为 `com.apple.profileRemovalPassword`），在恶意 `.mobileconfig` 场景中常与 `NetworkProxyConfiguration`（网络代理配置）、`CertificateRoot`（根证书）或 `WebClip`（桌面网页快捷方式）载荷组合打包；原文未披露具体在野样本哈希、签名证书/TeamID 或钓鱼域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意配置打包与投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意网络代理（`NetworkProxyConfiguration`）、自签根证书（`CertificateRoot`）或仿冒银行等业务的 `WebClip` 载荷，与 `ProfileRemovalPassword`（`com.apple.profileRemovalPassword`）防移除载荷一同封装进 `.mobileconfig` 配置描述文件，并在其中预设未知的 `RemovalPassword` 值。
  2. 通过外部下载渠道向 macOS 或 iOS 用户投递该组合描述文件，诱导用户启动安装流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导系统设置安装与密码生效

* **行为序列与强迫交互**：
  1. 根据 Apple 官方规范，`ProfileRemovalPassword` 载荷在 iOS、macOS 与 tvOS 上均允许手动安装（`Allow manual install`），且在 macOS 设备与用户通道下不要求设备处于受监管状态（`Requires supervision` 仅标注适用于 iOS、tvOS）。
  2. 受害者在系统设置中点击安装描述文件并输入管理员密码或设备锁屏密码后，整份描述文件随加密机制一并生效，恶意代理、根证书或仿冒 `WebClip` 随同卸载密码锁定策略同时落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：异常暴露与卸载口令校验阻断

* **行为序列与强迫交互**：
  1. 受害者在使用过程中察觉网络流量异常、网页遭到劫持或桌面出现仿冒银行图标，随即前往系统设置尝试手动清除该配置描述文件。
  2. 当受害者在系统界面点击该描述文件的“移除（Remove）”按钮时，系统检测到描述文件包含 `com.apple.profileRemovalPassword` 且已设置 `RemovalPassword`（顶层配置含 `HasRemovalPasscode: true`），随即强制弹出卸载密码校验框要求输入移除口令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：未知口令锁死与持久化劫持

* **行为序列与强迫交互**：
  1. 由于受害者不知晓攻击者预设的移除口令，无法通过常规系统设置界面卸载该 `.mobileconfig` 描述文件。
  2. 恶意代理配置、自签根证书或仿冒 `WebClip` 借此大幅延长在端侧的驻留周期，持续实施流量劫持、中间人监听或凭据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **规范适用范围与通道边界（Apple 官方 `ProfileRemovalPassword` 规范）**：
  * 支持系统：`iOS 4.0+`、`iPadOS 4.0+`、`Mac Catalyst 4.0+`、`macOS 10.7+`、`tvOS 9.0+`。
  * 通道与安装约束：`Device channel` 支持 `iOS, macOS, tvOS`；`User channel` 支持 `macOS`；`Allow manual install` 支持 `iOS, macOS, tvOS`；`Requires supervision` 适用于 `iOS, tvOS`；`Requires user-approved MDM`、`Allowed in user enrollment`、`Allow multiple payloads` 均标注为 `N/A`。
  * 加密特性：系统会将该载荷连同整个描述文件其余部分一并加密保存；核心键为 `RemovalPassword`（`string` 类型，用于校验移除操作）。
* **官方配置描述文件载荷结构示例**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>RemovalPassword</key>
            <string>Password123</string>
            <key>PayloadIdentifier</key>
            <string>com.example.myprofileremovalpasswordprofile</string>
            <key>PayloadType</key>
            <string>com.apple.profileRemovalPassword</string>
            <key>PayloadUUID</key>
            <string>55f87465-a869-4ab0-9031-11ca1073641b</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Password Removal</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>a42bfe59-7f3a-46a0-9908-4a5095fd2c6d</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
    <key>HasRemovalPasscode</key>
    <true/>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ProfileRemovalPassword | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/profileremovalpassword)
