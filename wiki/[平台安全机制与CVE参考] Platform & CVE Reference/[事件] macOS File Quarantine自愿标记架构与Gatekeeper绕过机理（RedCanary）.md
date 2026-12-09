# [事件] macOS File Quarantine自愿标记架构与Gatekeeper绕过机理（RedCanary）

* **攻击类型**：防御规避与安全策略绕过（macOS File Quarantine 隔离标记缺失与 Gatekeeper 评估机制绕过）
* **活跃时间与地区**：2023-03-08（Red Canary 资深威胁研究员 Brandon Dalton 发布架构解析，实测环境涵盖 macOS 13.2 Ventura / Apple Silicon，并梳理 Mac OS X 10.4 Tiger 至 macOS 13 演进脉络） · 全球 macOS 桌面生态 · 系统安全机制与绕过面研究，原文未披露具体实网发案量或涉案金额
* **涉事软件与样本**：macOS 核心安全组件 `File Quarantine`（扩展属性 `com.apple.quarantine`、`LSFileQuarantineEnabled` 配置项及系统强制列表 `Exceptions.plist`）、`Gatekeeper`（守护进程 `/usr/libexec/syspolicyd.launchd`、策略管理工具 `/usr/bin/spctl` 及反篡改例外列表 `TamperExceptions.plist`）、`XProtect` 与 `TCC`（`kTCCServiceDeveloperTool`）；原文披露早期未启用隔离标记的联网应用代表为 `Arc` 浏览器（The Browser Company 已在报告发布前快速补齐启用）与 `Notion`（已提交安全特性请求），并举出 `Microsoft Visual Studio Code` 为兼容性放宽部分 Hardened Runtime 例外授权、Google Chrome Keystone 安装器 `ksinstall` 合法清除隔离属性作为对照案例；无恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借非隔离感知应用规避文件隔离标记

* **行为序列与强迫交互**：
  1. macOS 的 File Quarantine 机制在很大程度上依赖应用开发者主动接入（opt-in）：联网应用需在 `Info.plist` 中声明 `LSFileQuarantineEnabled`，或被列入系统内置强制清单（如 Mozilla Firefox、Transmission），系统才会为下载文件写入 `com.apple.quarantine` 扩展属性以触发后续 Gatekeeper 检查。
  2. Red Canary 调研发现，并非所有高频下载外部文件的联网桌面软件都开启了隔离感知（如早期版本的 Arc 浏览器与 Notion）；若未公证载荷经由未接入隔离机制的应用落地，或隔离属性在文件解包与传播环节未能正确继承，即可规避首次启动时的 Gatekeeper 核验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：隔离属性清除与核心评估层绕过

* **行为序列与强迫交互**：
  1. macOS 原生允许在终端清除文件扩展属性，攻击者可借移除 `com.apple.quarantine` 将落地载荷排除在 Gatekeeper 常规检查之外；但原文强调，该行为在良性软件自更新（如 Chrome 的 Keystone `ksinstall`）中亦十分常见，单独移除隔离属性并不等同于典型的 Gatekeeper 绕过攻击。
  2. 更具隐蔽性的 Gatekeeper 绕过聚焦于三类系统机制缺陷：一是 Gatekeeper 自身协议栈的逻辑漏洞（涵盖文件类型判定、XPC 跨进程通信、公证票据查询及 SQLite 处理）；二是其所依赖系统框架（如 `Security.framework`、`PackageKit.framework`、`XprotectFramework.framework` 等）的评估结果混淆；三是隔离扩展属性在受控场景下的传播失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：策略豁免滥用与运行时保护降级执行

* **行为序列与强迫交互**：
  1. 即使面对已公证的受信任开发者软件，若应用为兼顾插件加载或动态代码特性在 Hardened Runtime 中开启多项例外授权（如允许动态库环境变量、JIT、禁用库校验等，原文以 Visual Studio Code 为例），其运行时防注入边界会被显著削弱。
  2. 此外，若终端被诱导通过 `/usr/bin/spctl` 放宽或关闭 Gatekeeper 策略、写入自定义放行规则，或利用 `TCC` 的开发者工具豁免项（`kTCCServiceDeveloperTool`）允许终端等宿主免受默认应用安全策略约束，未公证恶意程序即可在无阻断情况下执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **File Quarantine 配置与强制白名单**：系统在 `/System/Library/CoreServices/CoreTypes.bundle/Contents/Resources/Exceptions.plist` 维护硬编码签名标识清单，强制特定高风险下载类应用启用 `LSFileQuarantineEnabled: true`；写入文件的 `com.apple.quarantine` 扩展属性以分号分隔记录启动标志、时间戳、来源应用名称与唯一标识，并同步至用户级隔离事件库（`~/Library/Preferences/com.apple.LaunchServices.QuarantineEventsV2`）。
* **Gatekeeper 守护架构与验证链路**：Gatekeeper 作为 `root` 级系统守护进程 `/usr/libexec/syspolicyd.launchd` 运行（对应 `com.apple.security.syspolicy` 等 XPC 服务与内核通信通道），在首次启动受检应用、安装包或磁盘镜像时，综合核验签名链（App Store 或 Developer ID 证书链）、`timestamp.apple.com` 安全时间戳、Hardened Runtime、本地或云端（`com.apple.gk.ticket-delivery`）公证票据，并在 macOS 13 引入公证应用包防篡改校验（例外见 `/var/db/SystemPolicyConfiguration/TamperExceptions.plist`）。
* **策略存储边界与加固建议**：Gatekeeper 运行时依托多组 SQLite 数据库（如受 SIP 保护的 `TCC.db`、`ExecPolicy`、`KextPolicy`、`Tickets`，以及未受 SIP 保护的 `QuarantineEventsV2` 与 `/var/db/SystemPolicy`）。企业端侧应推动联网下载应用默认启用 File Quarantine，并通过 MDM 配置 `SystemPolicyControl` / `SystemPolicyRule` 集中锁定应用准入与策略变更权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Red Canary (2023-03-08) — Gatekeeping in macOS: Keeping Adversaries Off Our Apples](https://redcanary.com/blog/threat-detection/gatekeeper)
