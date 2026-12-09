# [事件] macOS网络系统扩展NEDNSProxyProvider宿主应用诱导系统设置放行并提权至root拦截全局DNS流量案

* **攻击类型**：高危权限诱导 · macOS 系统扩展与网络扩展滥用（诱导放行 `NEDNSProxyProvider` 提权至 `root` 拦截全局 DNS 流量）
* **活跃时间与地区**：2019 年 6 月起（macOS 10.15 Catalina 引入 `SystemExtensions` 取代 Kext）至 2022–2023 年持续演进 · 全球 macOS 终端（Objective-See 开源框架研究与 SentinelOne 平台安全评估披露）
* **涉事软件与样本**：内嵌 `Contents/Library/SystemExtensions/` 扩展的宿主 `.app` 应用包；涉及 `SystemExtensions` 与 `NetworkExtension` 框架、`NEDNSProxyProvider` / `NEDNSProxyManager` 类、`com.apple.developer.networking.networkextension`（`dns-proxy-systemextension`）及 `com.apple.developer.system-extension.install` 权限；参考架构实现为 `DNSMonitor`（`com.objective-see.dnsmonitor` / `com.objective-see.dnsmonitor.extension.systemextension`）；原始研究亦对照分析了 3CX 供应链攻击（异常解析 `msstorageboxes.com`）、OSX.Dummy、OSX.GoRAT 与 IPStorm 等利用网络通信的 macOS 威胁。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：宿主应用封装与前置条件准备

* **行为序列与强迫交互**：
  1. 自 macOS 10.15 Catalina 起，苹果弃用内核扩展（Kext）并推行用户态 `SystemExtensions`，要求所有网络扩展必须打包在宿主 `.app` 的 `Contents/Library/SystemExtensions/` 目录内随应用分发。
  2. 与需要苹果单独审批的 Endpoint Security 权限不同，网络扩展权限（`com.apple.developer.networking.networkextension`）对普通开发者账号开放申请，使伪装工具能够以合法开发者签名与公证身份降低入口审查阻力。
  3. macOS 强制要求激活系统扩展的宿主应用必须位于 `/Applications/` 目录，否则激活将报错失败，因此宿主程序通常会先诱导用户将其拖入“应用程序”文件夹再启动。
* **真实诱骗原话 / 界面文案**：

> **【macOS 系统扩展路径校验提示】**
> * `"App containing System Extension to be activated must be in /Applications folder"`（「包含待激活系统扩展的应用必须位于 `/Applications` 文件夹中」）

#### 阶段 2：借系统弹窗疲劳诱导在“隐私与安全性”放行扩展与代理

* **行为序列与强迫交互**：
  1. 宿主应用运行后通过 `OSSystemExtensionRequest` 申请安装激活网络扩展，并调用 `NEDNSProxyManager` 请求配置系统 DNS 代理。
  2. SentinelOne 指出，Catalina 大幅增加了桌面/文档访问、输入监控、录屏与系统扩展等各类用户授权弹窗，易引发“弹窗疲劳（Dialog fatigue）”，促使终端用户养成机械点击通过的习惯。
  3. 伪装为网络优化、广告过滤或安全辅助工具的宿主应用借此诱导用户进入系统设置 **Security & Privacy（隐私与安全性）** 面板批准系统扩展加载，并确认添加 DNS 代理配置。
* **真实诱骗原话 / 界面文案**：原文未披露特定恶意样本的定制诱骗话术；SentinelOne 报告展示了同类系统授权提示的典型句式与设置界面：

> **【macOS 典型权限弹窗句式（报告举例）】**
> * `"SomeApp would like to access files in your Desktop folder"`（「SomeApp 想要访问您“桌面”文件夹中的文件」）

![阶段 2 实景（报告原图）：macOS 隐私与安全性（Security & Privacy → General）设置面板，第三方应用与系统扩展放行核心入口](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-56284046b2_d19fac86.png)

#### 阶段 3：系统校验拷贝并以 `root` 特权常驻拉起

* **行为序列与强迫交互**：
  1. 用户完成系统设置放行后，macOS 自动将扩展二进制从宿主应用的 `Contents/Library/SystemExtensions/` 复制到系统受保护路径 `/Library/SystemExtensions/<UUID>/`。
  2. 系统验证签名与配置描述文件后，直接以 `root` 最高权限启动独立的系统扩展守护进程；即便宿主前端退出（若未主动触发卸载），该扩展仍可在后台维持系统级常驻运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：接管全局 DNS 流量实现隐私窃听、阻断或解析劫持

* **行为序列与强迫交互**：
  1. 激活后的扩展实例化 `NEDNSProxyProvider` 子类，macOS 框架自动通过 `handleNewFlow:` 回调将整机所有进程发出的本地 DNS 请求与远端响应流量路由至该代理。
  2. 扩展不仅可解析 DNS 请求域名与应答 IP、通过流元数据中的审计令牌（`sourceAppAuditToken`）精确识别发起进程，还可拦截阻断特定域名解析、伪造 `NXDOMAIN` 响应或改写转发目标，进而形成全局流量监控或域名解析投毒风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **扩展声明与权限配置特征**：宿主应用与扩展需配置双份描述文件，核心声明包括 `com.apple.developer.networking.networkextension`（数组值须为 `dns-proxy-systemextension` 以适配 Developer ID 分发）及宿主侧 `com.apple.developer.system-extension.install`；扩展的 `Info.plist` 通过 `CFBundlePackageType`、`NEMachServiceName`（XPC 通信标识）及 `NEProviderClasses`（将 `com.apple.networkextension.dns-proxy` 映射至代理实现类）完成注册。
* **高权限执行与代理回调机理**：宿主需从 `/Applications/` 启动以通过 `OSSystemExtensionErrorDomain` 路径约束；激活后系统将扩展迁入 `/Library/SystemExtensions/<UUID>/` 并以 `root` 身份运行，借助 `NEProvider.startSystemExtensionMode` 与 `handleNewFlow:` 实现对全机 DNS 报文的透明代理，并通过 `libresolve` 解析报文及 `SecCodeCopyGuestWithAttributes` 完成发起进程归因。
* **系统边界与防御检测要点**：Objective-See 指出苹果早期网络扩展存在 `ContentFilterExclusionList` 豁免列表等监控盲区，而纯 DNS 代理也无法覆盖直连 IP 的通信；在端侧防御层面，应对新增 `/Library/SystemExtensions/` 扩展与外联进程核验苹果签名与公证状态（`SecCodeCheckValidity`），并结合后台任务管理数据库（BTM）与进程父子链审计识别异常持久化与非预期流量劫持。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Leveraging macOS's Networking Frameworks: SystemExtensions & NEDNSProxyProvider Flow Interception - Objective-See](https://objective-see.org/downloads/oftw/v1/OFTW_v1_pWardle.pdf)
  * [The Art of Mac Malware Vol.2 Ch.13: Root Execution of Activated Network SystemExtensions - TAOMM](https://taomm.org/vol2/pdfs/CH%2013%20DNS%20Monitor.pdf)
  * [Goodbye Kexts, Hello SystemExtensions: Security Implications on macOS - SentinelOne](https://www.sentinelone.com/blog/7-big-security-surprises-coming-to-macos-10-15-catalina)
