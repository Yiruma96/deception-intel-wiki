# [事件] Apple官方WebClip（com.apple.webClip.managed）描述文件规范揭示IgnoreManifestScope全屏无地址栏与IsRemovable=false伪装原生App钓鱼链

* **攻击类型**：高危权限诱导 · 恶意 `.mobileconfig` WebClip 网页剪辑伪装原生 App 与全屏无地址栏钓鱼劫持
* **活跃时间与地区**：2026-06（档案整理收录时间；`WebClip` 基础属性适用 iOS 4+ / iPadOS 4+，`IgnoreManifestScope` 与 `TargetApplicationBundleIdentifier` 适用 iOS 14+ / iPadOS 14+，并支持 macOS Dock 与 Shared iPad） · 全球 · 原始技术规范未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：配置描述文件 `.mobileconfig`（`PayloadType: Configuration`）；WebClip 载荷类型 `com.apple.webClip.managed`（`object WebClip`）；关键诱骗与锁定字段：`FullScreen`、`IgnoreManifestScope`（iOS 14+ / iPadOS 14+）、`IsRemovable`、`Icon`（最高 400×400 px、<1 MB PNG；自动适配为 iPad Retina 144×144 px 或 iPhone 114×114 px）、`Label`、`Precomposed`、`URL`、`TargetApplicationBundleIdentifier`（需 MDM 安装）；支持通道：`Device channel: iOS`、`User channel: macOS, Shared iPad`、`Allow manual install: iOS, macOS`、`Requires supervision: N/A`、`Requires user-approved MDM: N/A`、`Allowed in user enrollment: iOS, macOS`、`Allow multiple payloads: iOS, macOS, Shared iPad`；未披露具体恶意样本哈希或钓鱼域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造高仿图标、钓鱼 URL 与防删除锁定描述文件

* **行为序列与强迫交互**：
  1. 攻击者准备高仿正版银行、政务服务或加密货币钱包/交易所 App 的名称与 PNG 图标，分别填入 `com.apple.webClip.managed` 载荷的 `Label`（主屏显示名称）和 `Icon`（支持最高 400×400 px、未压缩小于 1 MB 的方形 PNG 图像，系统自动裁剪缩放为 iPhone 114×114 px 或 iPad Retina 144×144 px；若未设图标则显示白色方块），并将 `Precomposed` 设为 `true` 以阻止 SpringBoard 自动叠加高光，令图标外观与原生应用毫无二致。
  2. 将 `URL` 指向钓鱼站点，并在 iOS 14+ / iPadOS 14+ 场景下同时设置 `FullScreen=true` 与 `IgnoreManifestScope=true`，确保全屏 Web Clip 在后续跳转至外部钓鱼域名时仍不会展示 Safari 浏览器界面。
  3. 将 `IsRemovable` 设为 `false`，阻止用户直接从主屏删除图标（若为 MDM 推送安装，还可借助 iOS 14+ 的 `TargetApplicationBundleIdentifier` 指定打开 URL 的目标应用）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原旧档案指出攻击者常以「免 App Store 直装版 / 官方极速版」或假冒软件升级/插件安装类话术诱骗 Apple 用户下载安装该配置描述文件（Apple 官方《WebClip》文档本身未披露实际在野诱骗原话）。

#### 阶段 2：诱导用户通过系统设置手动安装 `.mobileconfig`

* **行为序列与强迫交互**：
  1. 攻击者向目标 iOS/iPadOS 或 macOS 用户投递封装有 `com.apple.webClip.managed` 的 `.mobileconfig` 配置描述文件。
  2. 利用该 Payload 支持手动安装（`Allow manual install: iOS, macOS`）、无需设备处于监管状态（`Requires supervision: N/A`）且无需用户批准 MDM（`Requires user-approved MDM: N/A`）的低门槛条件，引导用户前往「系统设置」批准安装该描述文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：植入高仿快捷图标并封堵主屏直接删除路径

* **行为序列与强迫交互**：
  1. 安装完成后，系统在 iPhone/iPad 主屏幕或 Mac Dock 栏生成高仿正版 App 的快捷图标，呈现与官方应用一致的名称与视觉样式。
  2. 依据 Apple 官方文档规定，在 iOS 设备上如果设置了禁止用户移除该 Web Clip（`IsRemovable=false`），用户无法直接长按图标卸载，**唯一的移除路径是前往系统设置删除安装了该 Web Clip 的配置描述文件**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全屏无地址栏启动并跨站跳转窃取凭据

* **行为序列与强迫交互**：
  1. 受害者点击主屏幕伪装图标后，由于 `FullScreen=true`，iOS 将 `URL` 作为全屏 Web App 启动，界面内无浏览器地址栏、搜索栏及书签栏（no URL, search bar, or bookmarks）。
  2. 当网页发生跳转或重定向至外部恶意钓鱼域名时，因 `IgnoreManifestScope=true` 生效，系统依然不会弹出 Safari UI 边框与真实网址栏（注：仅当 `FullScreen` 为 `false` 时 `IgnoreManifestScope` 才不产生作用）。
  3. 受害者在缺少域名核验界面线索的状态下误以为正在使用正版原生金融或钱包 App，直接输入并提交账号密码、验证码或助记词等敏感凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **WebClip 核心属性与通道约束（摘自 Apple Developer `WebClip` 官方文档）**：
  * `PayloadType`：`com.apple.webClip.managed`
  * `FullScreen` (`boolean`, iOS 4+ | iPadOS 4+)：`true` 时作为全屏 Web App 启动，无地址栏、搜索栏与书签
  * `IgnoreManifestScope` (`boolean`, iOS 14+ | iPadOS 14+)：`true` 时全屏 Web Clip 跳转至外部网站仍不显示 Safari UI（`FullScreen` 为 `false` 时无效）
  * `IsRemovable` (`boolean`, iOS 4+ | iPadOS 4+)：控制是否允许用户移除 Web Clip；在 iOS 上设为 `false` 时仅可通过移除对应配置描述文件删除
  * `Icon` (`data`)：主屏 PNG 图标（≤ 400×400 px、< 1 MB；自动缩放裁剪为 iPad Retina 144×144 px、iPhone 114×114 px）；iOS 上 Payload 必须具备显示名称与图标 URL 方有效
  * `Label` (`string`)：主屏显示名称
  * `Precomposed` (`boolean`, iOS 4+ | iPadOS 4+)：`true` 时阻止 SpringBoard 为图标添加高光
  * `TargetApplicationBundleIdentifier` (`string`, iOS 14+ | iPadOS 14+)：打开 URL 的目标应用 Bundle ID（仅限通过 MDM 安装时使用）
  * `URL` (`string`)：Web Clip 目标网址
  * Profile availability：`Device channel: iOS`、`User channel: macOS, Shared iPad`、`Allow manual install: iOS, macOS`、`Requires supervision: N/A`、`Requires user-approved MDM: N/A`、`Allowed in user enrollment: iOS, macOS`、`Allow multiple payloads: iOS, macOS, Shared iPad`
* **官方 `.mobileconfig` XML 示例（Profile example）**：

```xml
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>FullScreen</key>
            <true/>
            <key>IgnoreManifestScope</key>
            <false/>
            <key>IsRemovable</key>
            <true/>
            <key>Label</key>
            <string>Example</string>
            <key>Precomposed</key>
            <false/>
            <key>URL</key>
            <string>example.com</string>
            <key>PayloadIdentifier</key>
            <string>com.example.mywebclippayload</string>
            <key>PayloadType</key>
            <string>com.apple.webClip.managed</string>
            <key>PayloadUUID</key>
            <string>1d6d6912-708e-441a-9272-526ef05bbe3c</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Web Clip</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>289fc7fc-2870-479d-b30f-8d0592b7ef04</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [WebClip (com.apple.webClip.managed) | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/webclip)
