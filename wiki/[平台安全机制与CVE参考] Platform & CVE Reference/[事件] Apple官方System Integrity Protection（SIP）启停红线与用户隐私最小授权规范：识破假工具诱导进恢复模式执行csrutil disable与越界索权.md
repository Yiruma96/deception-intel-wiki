# [事件] Apple官方System Integrity Protection（SIP）启停红线与用户隐私最小授权规范：识破假工具诱导进恢复模式执行csrutil disable与越界索权

* **攻击类型**：高危权限诱导 · 假破解软件 / 假美化插件诱导进恢复模式执行 `csrutil disable` 关闭 SIP，以及启动瞬间连环越界索取隐私权限
* **活跃时间与地区**：2026-12（档案收录时间）；适用 Apple 跨平台及 macOS 桌面端体系 · 全球；原文未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉及 Apple 官方 `System Integrity Protection`（SIP，`csrutil disable` / `csrutil enable`）机制及 `Protecting the User's Privacy` 隐私授权规范（`Info.plist` Usage Description / Purpose String）；恶意载体为非官方站点分发的 macOS 破解软件、系统美化插件、假插件与窃密木马（请求麦克风、录屏、通讯录与磁盘全权等高危权限）；原文未披露具体在野恶意样本哈希、签名证书/Team ID 或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非官方渠道投放破解包与说明文档

* **行为序列与强迫交互**：
  1. 受害者从非官方站点搜索并下载号称“永久免费激活”的 macOS 破解软件包或系统美化插件。
  2. 打开下载包后，攻击者附带了一套图文并茂的“安装说明文档”，将恶意操作前置包装为正常运行前的常规环境配置步骤。
* **真实诱骗原话 / 界面文案**：

> **【下载包宣传文案】**
> * 「永久免费激活」

#### 阶段 2：以兼容或破解补丁为名诱导关闭 SIP

* **行为序列与强迫交互**：
  1. 依据 Apple 官方《Disabling and Enabling System Integrity Protection》规范，关闭 SIP 必须重启进入 Recovery 恢复模式并手动在终端执行 `csrutil disable`，且仅限开发者在开发底层驱动或内核级代码时临时使用，完成后必须立即通过 `csrutil enable` 恢复保护。
  2. 恶意软件的图文安装说明刻意违背该红线，将关闭系统完整性保护包装为“破解补丁/旧插件兼容必需”，教唆普通用户重启进入恢复模式打开终端输入 `csrutil disable`，并要求在启动软件后放行全部隐私权限提示。
* **真实诱骗原话 / 界面文案**：

> **【图文安装说明诱导文案】**
> * 「若安装报错或功能受限，请重启进恢复模式打开终端输入`csrutil disable`关闭系统限制，并在启动后允许所有隐私权限提示」
>
> **【原文转述话术】**
> * 以「破解补丁/旧插件兼容必需」为由诱导用户重启进入恢复模式关闭系统保护。

#### 阶段 3：启动即连环越界索权与无降级锁死逼权

* **行为序列与强迫交互**：
  1. 依据 Apple 官方《Protecting the User's Privacy》规范，正规应用必须在真正用到某项敏感数据时才按需请求权限，必须在 `Info.plist` 中提供真实透明的用途说明（Usage Description / Purpose String），并为用户拒绝授权提供合理的降级使用路径，绝不得在刚启动时即无故配置录音或索要与当前功能无关的高危权限。
  2. 恶意软件在启动瞬间完全背离最小授权原则，连续拉起麦克风、录屏、通讯录与磁盘全权等多项高危敏感权限弹窗，并使用空泛或误导性的用途说明掩盖窃密意图。
  3. 若受害者拒绝其中某项越界授权，恶意软件不提供任何降级路径，而是锁死界面、拒绝退出或进入死循环反复弹窗，强迫受害者放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗文字原话（在野样本以空泛、误导性用途说明掩盖窃密意图）。

#### 阶段 4：系统路径篡改、遥测关闭与整机敏感数据窃取

* **行为序列与强迫交互**：
  1. 一旦受害者按教程执行 `csrutil disable` 关闭 SIP，或在连环弹窗逼迫下批量放行高危隐私权限，攻击者即可突破受保护系统路径限制，篡改系统文件、关闭防护遥测。
  2. 恶意软件借由获取到的麦克风、录屏、通讯录及磁盘全权等越界权限，对整机敏感数据实施持久化窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Disabling and Enabling System Integrity Protection | Apple Developer Documentation](https://developer.apple.com/documentation/security/disabling-and-enabling-system-integrity-protection)
  * [Protecting the User's Privacy | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/protecting-the-user-s-privacy)
