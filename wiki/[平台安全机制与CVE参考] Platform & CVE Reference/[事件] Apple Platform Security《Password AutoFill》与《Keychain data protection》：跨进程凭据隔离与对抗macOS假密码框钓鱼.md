# [事件] Apple Platform Security《Password AutoFill》与《Keychain data protection》：跨进程凭据隔离与对抗macOS假密码框钓鱼

* **攻击类型**：高危权限诱导 / 凭据隔离架构与假系统密码框钓鱼对抗基准分析（对照 Apple `Password AutoFill` 进程外渲染、`apple-app-site-association` 站点强绑定与 `securityd` 钥匙串保护边界，剖析 macOS 窃密木马借 `osascript` 与自绘弹窗诱输登录密码的机理）
* **活跃时间与地区**：持续演进至 2024 年 12 月（覆盖 iOS、iPadOS、macOS 及 visionOS 平台） · 全球范围（Apple 生态通用安全规范；原文为官方平台安全文档，未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：对照基准为 Apple `Password AutoFill` 机制、`apple-app-site-association` 关联验证、Keychain 架构（SQLite 数据库存储、`securityd` 守护进程、`Keychain-access-groups` / `application-identifier` / `application-group` 授权校验、AES-256-GCM 表密钥与行密钥加密、Secure Enclave 密钥运算、macOS `/Applications/Utilities` 下的“钥匙串访问”与 `~/Library/Keychains/` 用户登录钥匙串）；对抗对象为因无法静默越权读取钥匙串和自动填充列表而转用 `osascript` 或自绘 AppKit/SwiftUI 假系统密码框钓鱼的 macOS 信息窃取木马（如 AMOS、Poseidon 等家族行为模式；原文未披露具体恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：密码自动填充与钥匙串的进程外及加密边界限制

* **行为序列与强迫交互**：
  1. 根据 Apple《Password AutoFill security》，自动填充密码机制在用户明确同意释放凭据之前，**不会向应用程序暴露任何凭据信息**；凭据选择下拉列表在宿主应用进程之外（out of the app's process）绘制与呈现，依托服务器端的 `apple-app-site-association` 文件与匹配的应用权限（entitlements）建立经过验证的强绑定关系，防止恶意应用通过内存扫描或界面劫持预读取凭据。
  2. 根据 Apple《Keychain data protection》，钥匙串项目存储在文件系统上的单一 SQLite 数据库中，使用两类独立的 AES-256-GCM 密钥加密：用于加密除 `kSecValue` 外所有元数据属性的表密钥（table key，受 Secure Enclave 保护并缓存在应用处理器中以加速检索），以及用于加密敏感密钥值 `kSecValueData` 的逐行密钥（per-row secret key，每次运算均须经过 Secure Enclave 往返计算）。
  3. 所有对 Keychain Access API 的调用均路由至 `securityd` 守护进程，由 `securityd` 核验调用方进程的 `Keychain-access-groups`、`application-identifier` 与 `application-group` 代码签名授权，并受 macOS 钥匙串访问控制列表（ACL）分区约束。恶意程序落地 macOS 后无法直接静默解密受保护的登录钥匙串和自动填充凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意程序受阻后转向 osascript 或自绘假系统密码弹窗

* **行为序列与强迫交互**：
  1. 由于无法绕过 `securityd` 的 ACL 校验和 `Password AutoFill` 的进程外隔离边界，macOS 信息窃取木马转而利用社会工程学界面弹窗直接向用户索要明文登录密码。
  2. 攻击程序通常调用系统内置的 `osascript`（如 `display dialog` 配合隐藏输入标志）或使用 AppKit / SwiftUI 自绘高仿原生系统认证样式的模态密码对话框，冒充“系统更新”“钥匙串修复”“Helper 工具权限验证”或假冒浏览器升级插件等紧迫理由反复弹出。
  3. 界面外观在图标、排版与文案上刻意贴近系统原生认证框，但发起进程归属为普通第三方程序或脚本解释器，而非 `SecurityAgent` 等系统原生认证进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导用户输入明文登录密码完成校验与钥匙串解锁

* **行为序列与强迫交互**：
  1. 在假认证弹窗的持续阻塞或重复弹出干扰下，受害者误以为当前操作属于 macOS 系统正常安全校验，在输入框中键入本机登录账户密码。
  2. 恶意程序捕获明文口令后，常在后台通过系统目录服务工具（如 `dscl` 校验）验证密码正确性；若校验失败则循环重弹伪造框直至拿到真实口令。
  3. 一旦拿到有效的登录密码，恶意程序即可借用户凭据解锁 macOS 默认登录钥匙串（`login` keychain）或进一步通过 `sudo` 提权，绕过静默读取限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：批量窃取钥匙串、浏览器及钱包敏感凭据与进程归属校验防线

* **行为序列与强迫交互**：
  1. 登录钥匙串解锁或提权成功后，攻击者即可批量提取用户保存的各类系统账户密码、数字证书、浏览器（Chrome、Safari 等）凭据及桌面端加密货币钱包敏感数据并打包外传。
  2. 对照 Apple 官方 `Password AutoFill` 进程外隔离和 `securityd` 访问控制基线可知，任何非系统核心认证组件（非 `SecurityAgent` / `CoreServices` 系统白名单进程）却向用户索要 Mac 登录密码的仿系统弹窗均属越权钓鱼信号，端侧检测应通过校验弹窗归属进程身份对此类伪造认证框实施识别与阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Password AutoFill security - Apple Support](https://support.apple.com/guide/security/password-autofill-security-sec7aefe77c3/web)
  * [Keychain data protection - Apple Support](https://support.apple.com/guide/security/keychain-data-protection-secb0694df1a/web)
