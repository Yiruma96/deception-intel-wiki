# [事件] OBTS v4（Cody Ross）《Plug-n-Play》剖析macOS假PKG安装器内嵌Installer Plugins（RemotePlugin.bundle）借XPC执行原生Objective-C恶意代码

* **攻击类型**：macOS 安装包插件机制滥用与 XPC/运行时进程注入（初始访问载荷执行与进程溯源绕过）
* **活跃时间与地区**：2021 年 10 月（Objective by the Sea v4 公开披露，报告内嵌 ESF 观测时间戳为 `2021-10-01` / Unix 时间 `1632285800`） · 全球 macOS 桌面环境 · 研究聚焦 macOS 10.16+ 移除内核访问能力后的 Endpoint Security Framework（ESF）检测覆盖，原文未披露真实感染量或涉案金额
* **涉事软件与样本**：系统组件包括 `Installer.app`、`com.apple.InstallerRemotePluginService.x86_64`（XPC 服务）、`com.apple.package-script-service`、`launchd`、`/usr/libexec/xpcproxy` 与 `runningboardd`；PKG 载体为 XAR 压缩产品归档（包含 Payload、Scripts、Plugins、Distribution XML 及 Objective-C `RemotePlugin.bundle`，示例路径 `/private/var/folders/.../xpc.bundle`）；演示宿主应用涉及 Electron 应用 `Twitch.app`（TeamID：`K6AZ33YM5B`，SigningID：`com.twitch.desktop`）；关联检测工具为 `Appmon`、`Crescendo`、`FileMonitor`/`ProcessMonitor` 与 `TrueTree`；原文未披露真实恶意样本哈希或本地样本归档。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造内嵌原生插件的伪装 PKG 产品安装包

* **行为序列与强迫交互**：
  1. 研究人员（Cody Ross）对比了 macOS PKG 常见的 `preinstall`/`postinstall` Shell 脚本（由 `com.apple.package-script-service` 运行）与 `Distribution XML` 内联脚本（`InstallerJS`），指出两者均已成为安全产品重点扫描对象。
  2. 通过在 PKG 产品归档的 `Plugins` 目录嵌入由 Objective-C 编写的 Cocoa 插件包（Installer Plugins / `RemotePlugin.bundle`），安装包可在不附带可疑安装脚本的情况下具备直接调用原生 macOS API 的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（攻击依赖合法 `Installer.app` 安装向导界面期间加载自定义插件面板掩护执行）。

#### 阶段 2：安装向导浏览阶段经 XPC 静默加载原生插件

* **行为序列与强迫交互**：
  1. 当用户打开伪装 PKG 进入看似正常的 `Installer.app` 图形化安装向导时，安装器通过 XPC 服务 `com.apple.InstallerRemotePluginService.x86_64` 载入包内解压至临时目录的恶意 `.bundle`。
  2. 在插件包被初始化瞬间，其原生构造逻辑与核心视图控制类即在 XPC 服务上下文中执行，无须等待用户走完全部安装流程或依赖传统脚本解释器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：脱离短暂宿主生命周期的进程派生与宿主注入

* **行为序列与强迫交互**：
  1. 由于安装插件宿主进程生命周期短暂，执行逻辑需进一步派生独立驻留进程以维持访问。
  2. 研究演示了两条规避传统命令行审计的派生路径：其一是经底层 XPC 管道向 `launchd` 直接提交作业请求，借 `xpcproxy` 启动独立二进制并隐匿 `launchctl` 命令行痕迹；其二是利用 LaunchServices 启动带有 JIT、可执行内存及允许环境变量等 Hardened Runtime 授权的第三方 Electron 应用，隐藏 Dock 图标后在受信任应用上下文中载入载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：基于 ESF 遥测与 TrueTree 的进程归因还原

* **行为序列与强迫交互**：
  1. 在 macOS 10.16+ 脱离内核级 Hook 后，安全分析依托用户态 Endpoint Security Framework（ESF）结合 `Appmon`、`Crescendo`、`ProcessMonitor` 与 `TrueTree` 采集跨进程、文件与模块映射事件。
  2. 针对 `launchd` 提交作业导致的 `responsible pid` 自指伪装问题，通过交叉关联内存映射加载日志、`launchctl procinfo` 与 `TrueTree` 父进程溯源，将驻留载荷重新归因至已终止的 `InstallerRemote` 触发源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **XPC 远程插件加载接口**：`InstallerRemotePluginServiceViewController` 通过 `installerSectionInitWithBundlePath:reply:` 将初始化块派发至主线程，调用 `[NSBundle bundleWithPath:]` 与 `[bundle load]` 加载插件束（触发插件构造函数），并实例化 `principalClass`（`__initWithBundle:hostViewController:`）接管交互面板与远程视图代理。
* **ESF 核心检测与归因边界（两大观测维度）**：
  1. **内存映射插件加载监测**：利用 `ES_EVENT_TYPE_NOTIFY_MMAP` 捕获系统签名进程 `com.apple.InstallerRemotePluginService.x86_64` 从 `/private/var/folders/` 临时安装路径加载未预期的第三方 `.bundle` Mach-O 二进制。
  2. **跨 XPC 进程派生与归因纠偏**：依托 `process::exec` 记录 `xpcproxy` 拉起 `com.launchd.submit.job` 或第三方签名应用（如 `com.twitch.desktop`）的行为特征，并通过 `TrueTree` 弥补 `launchd` 作业中 `responsible pid` 仅指向载荷自身而非原始 `InstallerRemote` 触发者的溯源断链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Plug-n-Play (macOS Installer Plugins & ESF Analysis) - OBTS v4](https://objectivebythesea.org/v4/talks/OBTS_v4_cRoss.pdf)
