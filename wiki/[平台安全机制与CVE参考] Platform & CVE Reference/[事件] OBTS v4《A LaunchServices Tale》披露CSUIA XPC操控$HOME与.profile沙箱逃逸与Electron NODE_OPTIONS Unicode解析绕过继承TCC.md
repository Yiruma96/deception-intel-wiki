# [事件] OBTS v4《A LaunchServices Tale》披露CSUIA XPC操控$HOME与.profile沙箱逃逸与Electron NODE_OPTIONS Unicode解析绕过继承TCC

* **攻击类型**：macOS App Sandbox 环境变量逃逸与受信任宿主 TCC 权限继承（跨进程启动边界绕过与运行时劫持）
* **活跃时间与地区**：2021 年 9 月 30 日（Objective by the Sea v4 公开披露，涉及 macOS Big Sur 11.4 / 11.5 / 11.6 修复周期及 CVE-2021-30677、CVE-2021-30783） · 全球 macOS 桌面环境 · 演讲测试的 11 款主流 Electron 桌面应用中，3 款（Slack、Teams、Spotify）已禁用 `RunAsNode` 开关，8 款（Signal、VS Code、WhatsApp、Keybase、Docker、Discord、Code42、VMware Fusion）未配置对应禁用保护
* **涉事软件与样本**：系统组件涉及 App Sandbox（`/System/Library/Sandbox/Profiles/application.sb`）、LaunchServices、CoreServicesUIAgent（CSUIA / `CSUILSOpenHandler` XPC 服务 `com.apple.coreservices.quarantine-resolver`）、`runningboardd`、`launchd`、`Terminal.app`、`Music.app`（`VisualizerService.xpc`）、`Cocoa-AppleScript Applet.app` 与 `/usr/bin/perl`；涉事桌面框架为 Electron（含上述 11 款测试应用）；关联防御监测工具包括 Objective-See `ProcessMonitor`、`Shield` 与 `TrueTree`；原文未披露在野恶意样本哈希或本地样本归档。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：沙箱受限环境落地与 LaunchServices 跨边界代理

* **行为序列与强迫交互**：
  1. 恶意程序在 macOS App Sandbox 隔离下运行（文件系统访问受限于 `~/Library/Containers`，且通过 `posix_spawn`/`fork`/`NSTask` 派生的子进程均会继承沙箱限制），借此避免正面触发高危 TCC 隐私授权弹窗。
  2. 利用 `application.sb` 默认授予沙箱应用对 `lsopen` 权限及 `com.apple.coreservices.quarantine-resolver` XPC 服务的访问能力，经由 LaunchServices 与 CoreServicesUIAgent（CSUIA）代理向 `runningboardd` 与 `launchd` 提交非沙箱化应用启动请求（`_LSRemoteOpenCall`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（攻击全程静默复用系统跨进程启动代理，无前端诱导弹窗）。

#### 阶段 2：客户端环境变量校验绕过与 `$HOME`/`.profile` 沙箱逃逸

* **行为序列与强迫交互**：
  1. macOS Big Sur 虽然新增了沙箱应用启动外部应用时的环境变量过滤（检查 `HOME`、`TMPDIR` 与 `CFFIXED_USER_HOME`），但校验逻辑仅位于 LaunchServices 客户端侧；直接向 CSUIA 发送序列化 XPC 消息即可绕过该客户端检查。
  2. 借助跨边界传递自定义环境变量（如篡改 `$HOME` 拉起 `Terminal.app` 登录 Shell 自动加载受控 `.profile`、利用 `libxpc` 剥离 `__XPC_` 前缀的特性影响 `Music.app` 插件查找路径，或利用已弃用启动接口绕过非打包 Unix 可执行文件校验），恶意逻辑得以脱离沙箱约束执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用 Electron 环境变量缺陷静默继承宿主 TCC 权限

* **行为序列与强迫交互**：
  1. 攻击视角转向终端中已获用户授予摄像头、麦克风与目录访问等 TCC 权限的 Electron 打包桌面应用，结合 `ELECTRON_RUN_AS_NODE` 机制可使目标应用以 Node.js 运行时模式启动。
  2. 受 Electron 针对打包应用过滤 `NODE_OPTIONS` 时的 Unicode 解析缺陷及部分应用未禁用 `RunAsNode` Fuse 开关影响，攻击者可在不触发任何新 TCC 授权框的前提下注入加载自定义脚本并直接继承宿主应用的全部 TCC 权限与 Entitlements。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：多轮补丁修补与跨进程环境变量遗留面

* **行为序列与强迫交互**：
  1. Apple 依次在 Big Sur 11.4（CVE-2021-30677）、11.5（CVE-2021-30783）与 11.6 中收紧服务端参数过滤、拦截非打包可执行文件启动并覆写 `HOME` 变量；Electron 上游亦在未发布正式安全公告的情况下修复了相关 Unicode 过滤缺陷。
  2. 尽管上述单点路径得到缓解，只要沙箱应用仍能跨边界启动非沙箱程序并传递非受限环境变量，依赖环境变量初始化的路径解析 API（如 `NSHomeDirectory`、`NSUserDomainMask`）及沙箱参数仍存在潜在联动风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **XPC 启动结构与客户端校验盲区**：LaunchServices 通过序列化对象 `_LSRemoteOpenCall`（包含 `_LSRemoteOpenCallApplicationParameters` 中的 `_environment` 字典与 `_applicationURL`）向 CSUIA 的 `CSUILSOpenHandler` 传递启动上下文；Big Sur 初期仅在客户端 `initWithApplicationParameters_V1()` 中结合 `_LSIsCurrentProcessSandboxed()` 执行过滤，未能约束直连 XPC 服务的请求。
* **服务端加固与 ESF 启发式检测**：Apple 后续在服务端 `_LSOpenStuffCallLocal()` 忽略 `DYLD_`、`Malloc`、`__XPC_` 前缀及 `CFFIXED_USER_HOME` 并以服务端 `getenv("HOME")` 覆盖 `HOME`；在防御观测侧，可借助 Endpoint Security（扩展 `es_exec_env()`）审计携带 `ELECTRON_RUN_AS_NODE`、`NODE_OPTIONS`、`CFFIXED_USER_HOME`、`__XPC_` 或异常 `HOME` 的进程启动，并依据 `sandbox_check(parent_pid) == 1 && sandbox_check(child_pid) == 0` 识别跨沙箱逃逸链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [A LaunchServices Tale - OBTS v4](https://objectivebythesea.org/v4/talks/OBTS_v4_rWaisberg.pdf)
