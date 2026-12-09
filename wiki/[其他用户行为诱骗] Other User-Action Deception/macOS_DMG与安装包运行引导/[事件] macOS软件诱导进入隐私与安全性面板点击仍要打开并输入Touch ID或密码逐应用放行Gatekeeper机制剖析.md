# [事件] macOS软件诱导进入隐私与安全性面板点击仍要打开并输入Touch ID或密码逐应用放行Gatekeeper机制剖析

* **攻击类型**：高危权限诱导 · Gatekeeper 门禁绕过社工诱导（分步引导用户经“隐私与安全性 → 仍要打开”并输入密码或 Touch ID 逐应用放行未公证软件）
* **活跃时间与地区**：2026 年 6 月至 10 月（Intego 针对现代 macOS 至 macOS 27 Golden Gate 的 Gatekeeper 机制与安全加固分析） · 全球 macOS 终端
* **涉事软件与样本**：面向所有通过非 App Store 渠道（第三方下载站、破解软件站或伪装磁盘映像 DMG）分发的未签名、未通过苹果公证（Notarization）或被篡改的木马与后门程序；利用 macOS 内置 Gatekeeper 首次启动校验机制与 **System Settings → Privacy & Security** 逐应用例外放行流程。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非官方渠道投放未公证应用并触发 Gatekeeper 首次阻断

* **行为序列与强迫交互**：
  1. 多数 Mac 默认允许运行来自“App Store 及受认可开发者（App Store and identified developers）”的软件；攻击者通过非官方下载站或盗版/破解软件渠道投放未经开发者有效签名、未完成苹果公证或签名后被篡改的伪装应用。
  2. 用户首次尝试启动该应用时，Gatekeeper 校验开发者身份、公证记录、已知恶意特征及证书吊销状态失败，系统弹出阻断告警阻止其运行，并在系统设置中记录拦截通知。
* **真实诱骗原话 / 界面文案**：

> **【macOS 系统设置阻断通知原文】**
> * `"[App name] was blocked to protect your Mac."`（「[应用名] 已被阻止以保护您的 Mac。」）

#### 阶段 2：借安装说明诱导用户忽略告警并前往“隐私与安全性”面板

* **行为序列与强迫交互**：
  1. 在现代 macOS 收紧直接放行未验证应用的快捷路径后，恶意软件常配套安装指引文档，诱骗用户不要因为安全提示中止安装，而是按步骤打开 **System Settings → Privacy & Security（系统设置 → 隐私与安全性）** 并向下滚动至 **Security（安全性）** 区域。
  2. Intego 进一步指出，木马与后门软件还可能向用户给出非预期指引，诱导其降低系统整体安全级别（例如要求关闭 Gatekeeper 或系统完整性保护 SIP）以绕过门禁检查。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Intego 报告指出，木马与后门程序常通过非预期安装说明诱导用户削弱 Mac 安全防护（如要求禁用 Gatekeeper 或系统完整性保护），并引导用户手动越过安全告警完成运行。

#### 阶段 3：诱导点击“仍要打开”并完成密码或 Touch ID 强认证

* **行为序列与强迫交互**：
  1. 受害者在 **Security（安全性）** 栏底部定位到刚才触发的阻断记录后，按指引点击该提示右侧的 **Open Anyway（仍要打开）** 按钮。
  2. 系统随后触发高摩擦身份核验，要求用户输入本机登录密码或按压 Touch ID 指纹以确认对该未验证应用授予例外许可。
* **真实诱骗原话 / 界面文案**：

> **【macOS 逐应用例外放行按钮文案】**
> * `"Open Anyway"`（「仍要打开」）

#### 阶段 4：确认最终警告框解除门禁限制并执行恶意载荷

* **行为序列与强迫交互**：
  1. 通过密码或 Touch ID 认证后，macOS 仍会弹出最终警告对话框，攻击者引导用户点击 **Open（打开）** 完成最后一步确认。
  2. 由于 Gatekeeper 的职责主要集中在首次启动时的来源与签名核验（且离线状态下无法联网核查苹果最新的已知恶意软件与证书吊销清单），而非持续实时扫描整机文件与行为，一旦用户亲手完成逐应用放行，木马即突破首层防线并在本机执行窃密或持久化操作。
* **真实诱骗原话 / 界面文案**：

> **【macOS 最终警告框确认按钮文案】**
> * `"Open"`（「打开」）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What Is macOS Gatekeeper & How Open Anyway / Touch ID Confirmation Works on Modern macOS - Intego](https://www.intego.com/mac-security-blog/what-is-macos-gatekeeper)
  * [How to Secure Your Mac Beyond the Basics: Defending Against Instructions to Weaken Gatekeeper - Intego](https://www.intego.com/mac-security-blog/15-mac-hardening-security-tips-to-protect-your-privacy)
