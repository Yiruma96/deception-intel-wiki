# [事件] macOS与iOS恶意WebContentFilter配置描述文件利用DenyListURLs屏蔽安全厂商更新并接管WebKit浏览流量案

* **攻击类型**：配置描述文件与 MDM 策略滥用（通过 `WebContentFilter` 接管 WebKit 浏览流量、借 `DenyListURLs` 批量封禁站点及联动系统扩展策略压制权限弹窗）
* **活跃时间与地区**：2026-10（Trend Micro 支持文档 `KA-0011072` 更新于 `2026/10/21`） · 全球 iOS（受监管设备 iOS 7.0 及以上）与 macOS（Monterey 12.x 至 Sequoia 15.x、Tahoe 及 Golden Gate）终端（来源为官方架构与 MDM 配置规范文档，未披露单一在野案件发案数或涉案金额）
* **涉事软件与样本**：核心载体为未加密 `.mobileconfig` / `.xml` / `.plist` 配置描述文件；涉及载荷域：`com.apple.webcontent-filter`、`com.apple.system-extension-policy`、PPPC（Full Disk Access / 安装器目录访问）、`SMLoginItems`；规范样例涉及 Apple Configurator、Profile Manager、iMazing Profile Editor、PPPC Utility，以及 TrendAI/Trend Micro Mac 安全代理示例标识（Team ID `E8P47U2H32`，代表性扩展 `com.trendmicro.icore.es.sa`、`com.trendmicro.icore.netfilter.sa`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造未加密 `.mobileconfig` 配置描述文件与复合策略载荷

* **行为序列与强迫交互**：
  1. 配置生成方可通过 Apple Configurator、Profile Manager、iMazing Profile Editor 或纯文本编辑器手工编写未加密 `.mobileconfig` / `.plist` 描述文件。
  2. 在 iOS/macOS Web 内容过滤场景中，载荷使用 `PayloadType=com.apple.webcontent-filter` 并配置 `AutoFilterEnabled`、`FilterBrowsers` 与 `DenyListURLs`；在 macOS 深度接管场景中，还可配合 `com.apple.system-extension-policy` 声明 `EndpointSecurityExtension` 与 `NetworkExtension` 放行列表及不可从 UI 移除的扩展项（部分第三方工具如 iMazing Profile Editor 无法解析该域，需直接手工修改 XML）。
* **真实诱骗原话 / 界面文案**：原文未披露施害方具体诱骗话术（参考文档展示了 iMazing Profile Editor 解析 `com.apple.system-extension-policy` 时的原生界面提示）。

![阶段 1 实景（报告原图）：iMazing Profile Editor 打开包含 com.apple.system-extension-policy 载荷的描述文件时显示 Unfamiliar Domain 提示并保留未知载荷](../../../../assets/report_screenshots/p1_perm/success-trendmicro-com-0f159dfeec_974037af.png)

#### 阶段 2：部署配置描述文件并静默压制终端权限提示

* **行为序列与强迫交互**：
  1. 合法管理场景下可通过 Workspace ONE（AirWatch）、Jamf Now、Microsoft Intune 或 FileWave 等 MDM 平台远程下发自定义 `.mobileconfig`；若遭恶意滥用，攻击者可借助未受控或被诱导安装的外部描述文件向终端注入同类配置。
  2. Trend Micro 文档明确指出，当设备正确部署包含系统扩展、Web 内容过滤、完全磁盘访问（`All Files -> Allow`）、后台登录项（`SMLoginItems`）及安装器目录访问（允许 `Installer.app` 访问 Desktop/Downloads/Documents）的描述文件后，系统将不再向终端用户弹出常规权限确认框（如 `"Installer" would like to access files in your Downloads folder.`）。
* **真实诱骗原话 / 界面文案**：原文未披露施害方具体诱骗话术（下方截图为未部署安装器预授权描述文件时触发的 macOS 原生 TCC 目录访问提示）。

![阶段 2 实景（报告原图）：未预置安装权限描述文件时，macOS 弹出的原生安装器下载目录访问权限确认框（"Installer" would like to access files in your Downloads folder.）](../../../../assets/report_screenshots/p1_perm/success-trendmicro-com-0f159dfeec_b6bddb3a.png)

#### 阶段 3：启用 `FilterBrowsers` 与网络内容过滤扩展接管 WebKit 流量

* **行为序列与强迫交互**：
  1. 描述文件生效后，设置 `FilterBrowsers=true` 即可在底层拦截所有基于 WebKit 引擎的浏览器与应用网页流量，覆盖 Safari、Mail、App Store 等核心内置应用。
  2. 在 macOS 上，若配置 `FilterType=Plugin`、`FilterGrade=firewall`、`FilterSockets=true` 并绑定指定 `FilterDataProviderBundleIdentifier` 及签名需求，同时在 `com.apple.system-extension-policy` 中启用 `NonRemovableFromUISystemExtensions`，过滤扩展将常驻系统网络栈审查出入流量且无法由普通用户在界面直接删除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：借 `DenyListURLs` 批量封禁目标站点阻断安全访问

* **行为序列与强迫交互**：
  1. `com.apple.webcontent-filter` 载荷中的 `DenyListURLs` 数组支持以独立字符串条目一次性封禁最多 **500 个**指定网站 URL，叠加 `AutoFilterEnabled=true` 对加载网页的实时内容扫描。
  2. 一旦该配置机制被恶意描述文件滥用，攻击者可在接管 WebKit 浏览流量的同时，将主流安全厂商官网、更新源或安全救援页面列入 500 条黑名单，使受害设备无法正常访问外部安全排查与下载资源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`com.apple.webcontent-filter` 基础黑名单过滤载荷结构（Hexnode 官方示例摘要）**：
  ```xml
  <dict>
    <key>AutoFilterEnabled</key><true/>
    <key>DenyListURLs</key>
    <array><string>Enter URL</string></array> <!-- 最多支持 500 条独立 URL -->
    <key>FilterBrowsers</key><true/>           <!-- 拦截 Safari/Mail/App Store 等 WebKit 流量 -->
    <key>PayloadType</key><string>com.apple.webcontent-filter</string>
  </dict>
  ```
* **macOS 网络过滤插件与防 UI 卸载策略字段（Trend Micro KA-0011072 示例摘要）**：
  * `com.apple.system-extension-policy`：通过 `AllowedSystemExtensionTypes`（放行 `EndpointSecurityExtension`、`NetworkExtension`）、`AllowedSystemExtensions` 与 `NonRemovableFromUISystemExtensions`（锁定扩展不可由用户界面卸载）实现系统扩展持久化。
  * `com.apple.webcontent-filter`（插件模式）：通过 `FilterType=Plugin`、`FilterGrade=firewall`、`FilterBrowsers=true`、`FilterSockets=true` 及 `FilterDataProviderBundleIdentifier` / `FilterDataProviderDesignatedRequirement` 将网络过滤扩展接入系统协议栈。
* **防御审计要点**：对外部来源 `.mobileconfig` 重点核查未授权的 `com.apple.webcontent-filter`（特别是含安全域名封禁的 `DenyListURLs` 与陌生 `PluginBundleID`）及带 `NonRemovableFromUISystemExtensions` 的系统扩展策略。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Web Content Filter Configuration Profile Architecture: FilterBrowsers WebKit Interception & 500-URL DenyListURLs - Hexnode Docs](https://www.hexnode.com/mobile-device-management/help/web-content-filter-configuration-profile-settings-for-ios)
  * [macOS MDM Profile & Web Content Filter System-Extension Policy Mechanics - Trend Micro Support](https://success.trendmicro.com/en-US/solution/ka-0011072)
