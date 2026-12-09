# [事件] Black Hat Europe Knockout Win Against TCC系统披露20余种绕过macOS隐私防线向量（含非SIP保护DAL摄像头插件无XPC直载）

* **攻击类型**：高危权限诱导与系统隐私边界绕过 · macOS TCC（Transparency, Consent, and Control）绕过与上下文权限继承（插件直载、Launch Services、`SQLITE_AUTO_TRACE`、iCloud XPC、系统管理工具、挂载覆盖及硬链接混淆）
* **活跃时间与地区**：2022 年 12 月公开披露（Black Hat Europe 2022，研究人员 Csaba Fitzl & Wojciech Reguła） · 全球 macOS 终端生态（涵盖 macOS Monterey 及 Ventura 演进机制对比） · 披露 20+ 种跨越 7 大类别的新型 TCC 隐私绕过向量
* **涉事软件与样本**：受影响或被研究的系统机制与宿主组件包括 Apple Core Media I/O（`/Library/CoreMediaIO/Plug-Ins/DAL`）、Photo Booth（含 `kTCCServiceCamera` 等私有 TCC entitlement）、Contacts、Mail、Notes、iMessage、`libsqlite3.dylib`、GarageBand（存在 disable-library-validation 风险）、iMovie（未启用 Hardened Runtime）、`com.apple.iCloudHelper` XPC 服务、`asr`（Apple Software Restore）、Time Machine、Finder、`AppleMobileBackup`（`DeviceLink.framework`）、Apple Remote Desktop（ARD）、`/var/db/locationd/clients.plist`；涉及 `com.apple.macl` 扩展属性、`com.apple.private.icloud-account-access`、`kTCCServiceSystemPolicyAppBundles`、`kTCCServiceEndpointSecurityClient` 及历史降级案例 `CVE-2020-27937`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：规避常规权限弹窗与恶意组件投递

* **行为序列与强迫交互**：
  1. 攻击者落地 macOS 终端后，刻意避免直接调用需要用户显式审批的摄像头、麦克风或全盘访问（FDA）接口，防止触发系统级 TCC 授权弹窗引起警觉。
  2. 根据目标数据类型选择免授权或借权渗透路径，包括准备伪装为媒体驱动/扩展的 Bundle 插件、注册通配文件处理程序，或针对具备隐私豁免的系统管理工具构造特定输入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借非 SIP 保护插件目录与可信进程注入上下文

* **行为序列与强迫交互**：
  1. **DAL 摄像头插件无 XPC 直载**：由于系统应用通过 Core Media I/O 开启摄像头视频流时会自动加载 `/Library/CoreMediaIO/Plug-Ins/DAL` 目录下的设备抽象层（DAL）插件，且该目录不受 SIP（System Integrity Protection）保护，Core Media I/O 与插件之间亦无 XPC 隔离层，攻击者将恶意 Bundle 写入该目录。
  2. **iCloud 私有权限进程注入**：攻击者针对持有 `com.apple.private.icloud-account-access` entitlement 的原生应用实施进程代码执行——利用 GarageBand 禁用库验证缺陷实施 dylib proxying，或利用 iMovie 未启用 Hardened Runtime 的特性通过 `DYLD_INSERT_LIBRARIES` 注入恶意动态库。
  3. **SQL 查询追踪注入**：针对依赖 `libsqlite3.dylib` 存储数据的 Mail、Contacts、Notes、iMessage 等受 TCC 保护应用，为进程设置 `SQLITE_AUTO_TRACE` 环境变量以开启全量 SQL 查询记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发加载与系统机制滥用（Launch Services / Sysadmin / 挂载）

* **行为序列与强迫交互**：
  1. **宿主被动载入 DAL 插件**：攻击者直接拉起或等待用户启动具备 `kTCCServiceCamera` 等私有 TCC entitlement 的系统应用（如 Photo Booth、Contacts），恶意 DAL 插件随即被无隔离直接加载至可信宿主进程上下文。
  2. **Launch Services 滥用 MACL**：恶意应用注册接管所有文件扩展名后调用 Launch Services 打开目标敏感文件，利用沙箱在用户拖放或双击默认应用打开时赋予 `com.apple.macl` 扩展属性的机制绕过常规 TCC 校验。
  3. **系统管理工具与挂载点穿透**：调用 `asr` 在特定 APFS 布局下克隆磁盘、通过 Finder 浏览 Time Machine APFS 快照、利用 `AppleMobileBackup --root`（或其依赖的 `DeviceLink.framework` 及旧版本二进制）将受 TCC 保护的 `~/Library/Application Support/MobileSync/Backup` 备份至外部目录，或在 root 权限下通过 Apple Remote Desktop（ARD）创建新用户并投递伪造 `TCC.db`；此外，将包含自定义 `clients.plist` 的 DMG 挂载覆盖至未受挂载保护的 `/var/db/locationd` 以获取定位服务权限，或利用 Documents、Addressbook 等目录“允许写而不允许读”的差异构造硬链接混淆。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：零弹窗权限继承与跨边界隐私数据收割

* **行为序列与强迫交互**：
  1. 恶意 DAL 插件在 Photo Booth 或 Contacts 等宿主进程上下文中免弹窗获取摄像头及通讯录等受 TCC 保护的隐私访问权限。
  2. 注入 GarageBand/iMovie 的代码通过旧版 C XPC API 连接 `com.apple.iCloudHelper` 获取 iCloud 访问令牌，从云端直接提取默认同步的 TCC 隐私数据；同时从 `SQLITE_AUTO_TRACE` 日志、异常挂载卷或硬链接路径中完成本地敏感数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DAL 插件与构造函数加载机制**：利用 Xcode 创建空 Bundle 项目并配置 `Info.plist`，在 Objective-C `.mm` 源码中采用 `constructor` 属性函数，在被 `/Library/CoreMediaIO/Plug-Ins/DAL` 宿主（具备 `kTCCServiceCamera` 私有 entitlement）加载时自动执行。
* **环境变量与私密库路径**：
  * `SQLITE_AUTO_TRACE`：由 `libsqlite3.dylib` 读取，触发对 Mail、Contacts、Notes、iMessage 等系统数据库操作 SQL 的日志输出。
  * `DYLD_INSERT_LIBRARIES`：针对未开启 Hardened Runtime 的 iMovie 实施动态库注入；`com.apple.private.icloud-account-access` 用于向 `com.apple.iCloudHelper` 发起 C XPC 调用。
  * `/Library/Apple/System/Library/PrivateFrameworks/DeviceLink.framework/Versions/A/DeviceLink`：在 macOS Ventura Beta 5 移除 `AppleMobileBackup --root` 选项后，仍可用于复现自定义路径备份逻辑。
* **macOS Ventura 对抗加固机制**：报告同时梳理了 Apple 在 Ventura 中引入的缓解边界，包括限制不同开发者签名修改应用的 App Protection（`kTCCServiceSystemPolicyAppBundles`）、防止 `tccutil` 清除 ES 客户端授权的 `kTCCServiceEndpointSecurityClient`、基于 CDHash 校验防止旧版 Apple 二进制降级攻击（如 `CVE-2020-27937`）的 Apple Silicon Trustcache，以及约束 Apple 签名二进制启动源与信任路径的 Launch Constraints。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Knockout win against TCC: 20+ NEW ways to bypass your macOS privacy mechanisms - Black Hat Europe](https://i.blackhat.com/EU-22/Thursday-Briefings/EU-22-Fitzl-Knockout-Win-Against-TCC.pdf)
