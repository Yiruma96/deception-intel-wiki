# [事件] Apple官方Security框架与Authorization Services与Authorization Plug-ins规范：正规系统提权鉴权vs假密码窗与恶意AuthPlugin持久化

* **攻击类型**：高危权限诱导 · 伪造系统提权密码弹窗（`osascript` / 自绘仿系统鉴权框）与恶意 `Authorization Plug-in` 登录截密持久化
* **活跃时间与地区**：2026-06（归档披露时间，Apple `Security` 框架支持 `macOS 10.0+` / `iOS 2.0+` 等全平台） · 全球 · 权威来源为 Apple 官方安全框架规范文档，未披露具体涉案发案数、感染量或涉案金额
* **涉事软件与样本**：涉事系统框架与机制包括 Apple `Security` 框架、`Authorization Services`、`Authorization Plug-ins`、`Sessions`、`Code Signing Services`、`App Sandbox`、`Hardened Runtime`、系统提权鉴权守护进程 `SecurityAgent` 及插件目录 `/Library/Security/SecurityAgentPlugins`；未披露具体在野恶意家族、包名、签名证书/TeamID、域名、C2 或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：正规系统提权鉴权与 Security 框架信任边界基线

* **行为序列与强迫交互**：
  1. 依据 Apple Developer 官方 `Security` 框架规范，应用应使用满足需求的最上层安全接口，通过该框架实现三大核心目标：建立用户身份（authentication）并选择性授予资源访问权限（authorization）、保护磁盘静态数据与网络传输中数据安全、验证待执行代码的有效性。
  2. 当正规非沙盒 macOS 应用或安装器需要访问操作系统受限区域或控制应用特定高权功能时，必须调用 `Authorization Services` 接口，由系统级 `SecurityAgent` 进程独立绘制管理员密码认证窗口并完成凭证校验，调用方应用进程全程无法读取用户输入的明文开机密码。
  3. 与此同时，系统通过 `Code Signing Services`、`Notarizing macOS software before distribution`（公证）、`App Sandbox`、`Hardened Runtime` 以及 Launch Environment Constraints 校验运行代码的签名完整性与运行上下文边界，并通过 `Authorization Plug-ins` 允许企业在授权决策流程中扩展自定义认证逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Apple Security 框架位于应用之下提供授权认证、安全数据、代码签名与密码学四大能力的官方架构图](../assets/report_screenshots/p1_perm/developer-apple-com-c96727daae_270b765d.png)

#### 阶段 2：绕过 Authorization Services 伪造系统密码窗诱骗输密

* **行为序列与强迫交互**：
  1. 在在野窃密木马对抗场景中，由于恶意程序无法通过正规 `Authorization Services` 与 `SecurityAgent` 机制直接获取用户输入的明文系统密码，攻击者刻意绕开官方鉴权接口。
  2. 攻击者转而使用 `osascript` 脚本或自行绘制高仿 macOS 系统风格的密码输入弹窗（常冒充 macOS 系统服务、守护进程维护或软件崩溃/组件修复提示），诱导受害者直接向恶意进程控制的输入框键入明文管理员开机密码，以便解锁钥匙串或执行 `sudo` 提权操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高权持久化植入恶意 Authorization Plug-in 挂钩登录流程

* **行为序列与强迫交互**：
  1. 当高阶攻击者或窃密木马通过前述社工诱骗或其他提权手段取得 `root` 权限后，可利用 `Authorization Plug-ins` 参与系统认证与授权决策的官方扩展机制实施持久化驻留。
  2. 攻击者向系统 `/Library/Security/SecurityAgentPlugins` 目录植入并注册恶意 `Authorization Plug-in`，使其合法挂钩 macOS 系统的登录、认证与安全会话（`Sessions`）处理流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：登录瞬间静默截获明文口令与跨改密持续收割

* **行为序列与强迫交互**：
  1. 每当受害者在 macOS 登录界面输入开机密码或触发系统级授权验证时，挂钩在认证决策链上的恶意 `Authorization Plug-in` 即可在认证瞬间静默截获用户输入的明文开机口令。
  2. 即使受害者事后察觉异常并修改系统登录密码，驻留于系统认证链中的恶意插件仍会在后续登录或解锁过程中持续捕获更新后的明文口令，并长期维持高权限窃密与后门控制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple `Security` 框架核心主题与接口面（源自官方技术文档）**：
  * **身份认证与授权模块（`Authorization and authentication`）**：`Password AutoFill`、`Shared Web Credentials`、`Authorization Services`、`Authorization Plug-ins`、`Sessions`、`One-time codes`。
  * **代码签名与运行约束模块（`Secure code` & `Launch environment constraints`）**：`Code Signing Services`、`Notarizing macOS software before distribution`、`App Sandbox`、`Hardened Runtime`、`Disabling and Enabling System Integrity Protection`、`Applying launch environment and library constraints`。
  * **公开参考函数与错误码常量示例**：
    * `func SecIdentityCreate(CFAllocator?, SecCertificate, SecKey) -> SecIdentity?`
    * `func sec_protocol_metadata_copy_negotiated_protocol(sec_protocol_metadata_t) -> UnsafePointer<CChar>?`
    * `func sec_protocol_metadata_copy_server_name(sec_protocol_metadata_t) -> UnsafePointer<CChar>?`
    * `errSecCSDetachedCertificates`、`errSecCSMultipleSelfSigning`、`errSecCSUnsupportedAlgorithm`、`kSecCSMaxSignatures`、`kSecCodeInfoChosenSignature`
* **对抗关键分界点**：
  * 正规提权鉴权由 `Authorization Services` 交由独立系统进程 `SecurityAgent` 完成收密与校验；任何非 `SecurityAgent` 进程调用 `osascript` 或自绘窗口索要开机密码的行为均属绕过官方隔离边界的高危窃密特征。
  * `/Library/Security/SecurityAgentPlugins` 目录下的非系统原生或未签名/异常来源插件，可在系统登录与授权会话阶段直接接触凭据流，构成隐蔽的口令截获持久化落脚点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Security | Apple Developer Documentation](https://developer.apple.com/documentation/security)
