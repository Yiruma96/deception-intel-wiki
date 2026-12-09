# [事件] Apple官方WebContentFilter（FilterPacketProvider）MDM规范揭示恶意网络包过滤系统扩展全流量审查与拦截滥用面

* **攻击类型**：高危权限诱导 · macOS/iOS MDM 网络内容与数据包过滤系统扩展滥用（`WebContentFilter` / `FilterPacketProvider` 全流量审查与拦截）
* **活跃时间与地区**：2026 年 6 月整理归档（Apple 官方文档记录时间为 2026-12-07） · 全球（适用平台：macOS 10.15+、iOS 7+/8+/14.5+/16+/18+/26+、iPadOS、visionOS 1.1+/2+/26+、Shared iPad） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉事 MDM 载荷类型为 `com.apple.webcontent-filter`（`WebContentFilter`）；关键配置属性涵盖 `FilterType`（`BuiltIn` / `Plugin`，macOS 仅支持 `Plugin`）、`FilterPackets`、`FilterPacketProviderBundleIdentifier`、`FilterPacketProviderDesignatedRequirement`、`FilterGrade`（`firewall` / `inspector`）、`FilterSockets`、`FilterDataProviderBundleIdentifier`、`FilterDataProviderDesignatedRequirement`、`FilterBrowsers`、`FilterURLs`、`URLFilterParameters`、`PluginBundleID`、`ContentFilterUUID`、`HideDenyListURLs`、`SafariHistoryRetentionEnabled`、`PayloadCertificateUUID`、`ServerAddress`、`UserName`、`Password`、`Organization`、`VendorConfig`、`DenyListURLs`、`PermittedURLs`、`AllowListBookmarks`；原文未披露具体恶意样本哈希、包名或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导注册恶意 MDM 或接管既有企业 MDM

* **行为序列与强迫交互**：
  1. 攻击者通过社会工程学手段诱导个人或企业 macOS/iOS 用户注册恶意移动设备管理（MDM）描述文件，或入侵并接管失陷的企业 MDM 控制平台，从而获得设备配置描述文件的下发能力。
  2. 依据 Apple 官方《WebContentFilter》Profile availability 规范，`com.apple.webcontent-filter` 载荷支持设备通道（Device channel：iOS、macOS、Shared iPad、visionOS）、允许手动安装（Allow manual install：iOS、macOS、visionOS），且无需监管（Requires supervision: N/A）与用户批准的 MDM（Requires user-approved MDM: N/A），同时允许在用户注册（Allowed in user enrollment：iOS、visionOS）中生效并支持多载荷并存（Allow multiple payloads），使攻击者能够以较低前置门槛部署过滤策略。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：下发配置 `FilterPacketProvider` 的恶意 `WebContentFilter` 载荷

* **行为序列与强迫交互**：
  1. 获取设备管理或手动描述文件安装通道后，攻击者下发 `PayloadType` 为 `com.apple.webcontent-filter` 的配置载荷；在 macOS 平台上将 `FilterType` 设为 `Plugin`（macOS 仅支持插件模式），并指定 `UserDefinedName` 与 `PluginBundleID`。
  2. 攻击者在载荷中配置 `FilterPackets=true` 以启用网络数据包过滤，同时填入恶意系统扩展的 `FilterPacketProviderBundleIdentifier`（过滤包提供者系统扩展 Bundle ID）及代码签名指定要求 `FilterPacketProviderDesignatedRequirement`；或同时启用 `FilterSockets=true` 并配置 `FilterDataProviderBundleIdentifier` 与 `FilterDataProviderDesignatedRequirement` 以拦截套接字流量，亦可开启 `FilterBrowsers=true` 过滤 WebKit 流量及 `FilterURLs=true`（iOS 26+/iPadOS 26+/macOS 26+）过滤 URL 请求。
  3. 攻击者可进一步利用 `ServerAddress`、`Organization`、`UserName`、`Password`、`PayloadCertificateUUID` 与 `VendorConfig` 字段向第三方过滤插件传入远程服务器地址、用户认证凭据及自定义参数；在 iOS 18+/iPadOS 18+/visionOS 2+ 上，还可配置 `HideDenyListURLs=true` 在「设置 > 通用 > VPN 与设备管理」界面中隐藏 `DenyListURLs` 列表，或启用 `SafariHistoryRetentionEnabled=true`（iOS 26+/iPadOS 26+/macOS 26+/visionOS 26+）强制保留浏览历史并禁止 Safari 使用无痕浏览模式。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：恶意网络过滤系统扩展静默挂载至底层网络栈

* **行为序列与强迫交互**：
  1. 描述文件下发或安装生效后，系统依据 `FilterPacketProviderBundleIdentifier` 与代码签名指定要求直接启动对应的恶意网络过滤系统扩展，绕过传统浏览器层面的逐项授权提示。
  2. 攻击者利用 `FilterGrade` 属性指定过滤等级（`firewall` 或 `inspector`，默认为 `firewall`）。按官方规范，`firewall` 等级过滤器会在 `inspector` 等级过滤器之前处理网络流量，且系统不限定同等级内部的先后顺序，从而使恶意过滤扩展能够稳定接入 macOS 底层网络栈前端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全机网络流量持续审查、拦截与凭据窃取

* **行为序列与强迫交互**：
  1. 当所有过滤规则同时激活时，系统仅放行通过全部规则的 URL 与站点；恶意包过滤系统扩展在底层网络栈对全机应用的数据包与套接字流量实施持续静默审查、记录、拦截或重定向。
  2. 在 URL 过滤层面，系统采用基于字符串的规则匹配（若配置值作为子串出现在请求 URL 中即触发匹配，自动忽略 `www` 子域前缀，且对以 `/` 结尾的路径显式匹配其子路径），攻击者借此可隐蔽劫持或阻断特定网络会话并窃取敏感凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 官方 `WebContentFilter` 描述文件 XML 规范结构（`com.apple.webcontent-filter`）**：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>AutoFilterEnabled</key>
            <true/>
            <key>DenylistURLs</key>
            <array>
                <string>https://notallowed.example.com</string>
            </array>
            <key>FilterBrowsers</key>
            <true/>
            <key>FilterSockets</key>
            <true/>
            <key>FilterType</key>
            <string>BuiltIn</string>
            <key>PermittedURLs</key>
            <array>
                <string>https://allowed.example.com</string>
            </array>
            <key>PayloadIdentifier</key>
            <string>com.example.mywebcontentfilterpayload</string>
            <key>PayloadType</key>
            <string>com.apple.webcontent-filter</string>
            <key>PayloadUUID</key>
            <string>fb5d598f-0a96-4b77-9702-9edfc3417601</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Web Content Filter</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>b510e0c6-dc81-4b62-88d0-6a3ef82925e7</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

* **高危滥用核心配置键约束**：
  * `FilterPackets`（boolean，macOS 10.15+）：设为 `true` 且 `FilterType` 为 `Plugin` 时启用网络包过滤，强制要求配套 `FilterPacketProviderBundleIdentifier` 与 `FilterPacketProviderDesignatedRequirement`。
  * `FilterSockets`（boolean）：设为 `true` 且 `FilterType` 为 `Plugin` 时启用套接字过滤，强制要求配套 `FilterDataProviderBundleIdentifier` 与 `FilterDataProviderDesignatedRequirement`（macOS 10.15+）。
  * `FilterGrade`（string，macOS 10.15+）：取值为 `firewall`（默认）或 `inspector`，决定系统扩展在底层网络栈中的截获优先级。
  * `HideDenyListURLs`（boolean，iOS 18+ / iPadOS 18+ / visionOS 2+）：设为 `true` 时在系统设置的描述文件详情页隐藏 `DenyListURLs` 规则。
  * `SafariHistoryRetentionEnabled`（boolean，默认 `true`，iOS 26+ / iPadOS 26+ / macOS 26+ / visionOS 26+）：强制保留浏览历史并禁用 Safari 无痕浏览。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [WebContentFilter | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/webcontentfilter)
