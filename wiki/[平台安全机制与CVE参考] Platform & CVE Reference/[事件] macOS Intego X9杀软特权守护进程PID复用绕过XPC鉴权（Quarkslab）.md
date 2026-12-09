# [事件] macOS Intego X9杀软特权守护进程PID复用绕过XPC鉴权（Quarkslab）

* **攻击类型**：本地权限提升 / XPC 身份校验绕过（PID 复用竞态）
* **活跃时间与地区**：2025-11-06（首次联系厂商） → 2025-12-16（提交 CERT-FR 协调披露） → 2026-02-26（Quarkslab 公开技术报告） · 面向全球 macOS 终端用户 · 由 Quarkslab 研究员 Mathieu Farrell 披露，系 Intego X9 macOS 安全分析系列第二篇
* **涉事软件与样本**：Intego X9 安全套件多款以 Root 运行的特权守护进程（核心剖析目标为 `virusbarriers`，路径 `/Library/Intego/virusbarrier.bundle/Contents/MacOS/VirusBarrier.app/Contents/MacOS/virusbarriers`，MachService `com.intego.virusbarrier.daemon.scanner.trusted-files`；同套通用验证器亦波及 `com.intego.netupdated`、`Personal Backup Script Scheduler`、`ContentBarrier Daemon`、`netbarrierd` 等共用 XPC 鉴权组件的守护进程），开发商签名 TeamID：`TCG22P5KE4`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：特权守护进程枚举与攻击面定位

* **行为序列与强迫交互**：
  1. 用户安装 Intego X9 安全套件时已为其系统级守护进程授予 Root 持久化运行权限，组件在 `/Library/LaunchDaemons/` 下注册多个特权后台服务与 MachService。
  2. 本地低权限攻击者可通过比对 LaunchDaemons 配置与当前以 Root 运行的进程，快速识别暴露 XPC 远程调用接口的高权限守护进程（如 `virusbarriers`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：枚举 /Library/LaunchDaemons 下 Intego 以 Root 权限运行的守护进程二进制路径](../assets/report_screenshots/p1_perm/blog-quarkslab-com-298742a766_a1d9d8b3.png)

#### 阶段 2：XPC 签名鉴权链路与 PID 依赖缺陷识别

* **行为序列与强迫交互**：
  1. `virusbarriers` 在 `VBSTrustedFilesController::listener:shouldAcceptNewConnection:` 中拦截新接入的 XPC 连接，并统一转交 `NTGCodeSigningVerifier::verifyXPCConnection:error:` 执行客户端身份核验。
  2. 静态逆向表明，验证器底层在识别调用方代码签名对象时存在回退至进程标识（PID）进行校验的实现路径，未强制依赖不可伪造、不可复用的内核审计令牌。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Ghidra 反编译视图中 VBSTrustedFilesController::listener:shouldAcceptNewConnection: 的连接鉴权流程](../assets/report_screenshots/p1_perm/blog-quarkslab-com-298742a766_e8568550.png)

#### 阶段 3：PID 复用竞态绕过与特权接口未授权调用

* **行为序列与强迫交互**：
  1. 由于 macOS 进程号（PID）属于可被快速回收复用的临时属性，非特权进程可在建立 XPC 连接的竞态窗口内借助进程身份切换使服务端将连接误判为合法签名的 Intego 官方客户端。
  2. 鉴权绕过后，低权限进程在零管理员密码弹窗的静默状态下即可调用特权守护进程暴露的敏感 XPC 接口（如 `SLScannerServerTrustedFileInterface`），且该通用验证缺陷可横向影响所有共用 `NTGCodeSigningVerifier` 的 Intego Root 服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **统一鉴权类与签名规则**：各特权组件共用 `NTGCodeSigningVerifier`（`verifyXPCConnection:error:` → `verifyXPCConnection:againstRequirements:error:`），由 `_minimumRequirements:` 调用 `SecRequirementCreateWithString` 校验证书链与开发商 `subject.OU = "TCG22P5KE4"`。
* **PID 回退校验日志证据**：在 `NTGCodeSigningVerifier::copySecCodeForXPCConnection:` 反编译逻辑中存在以下明确暴露 PID 校验回退的诊断日志字符串：
  * `Warning - Code Signing Verification - Use process identifier to check XPC connection : %d`
  * `Code Signing Verification - Unable to identify guest for pid (%d) using audit token, try pid: %d`
* **XPC 协议暴露与架构加固要点**：服务端通过 `NSXPCInterface` 的 `interfaceWithProtocol:` 读取 Mach-O `__objc_const` 段内的 `protocol_t` 元数据（如 `SLScannerServerTrustedFileInterface`）构建跨进程调用契约。可靠防护必须将 XPC 访问控制严格绑定至不可复用的 `audit_token_t` 与经核验的代码签名身份，并彻底消除 PID 鉴权回退分支。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Quarkslab (2026-02-26) — Intego X9: Why Your macOS Antivirus Should Not Trust PIDs](https://blog.quarkslab.com/intego_lpe_macos_2.html)
