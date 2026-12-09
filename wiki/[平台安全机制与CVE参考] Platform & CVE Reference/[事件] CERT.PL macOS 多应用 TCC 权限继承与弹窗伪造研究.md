# [事件] CERT.PL macOS 多应用 TCC 权限继承与弹窗伪造研究

* **攻击类型**：macOS TCC（Transparency, Consent, and Control）权限继承绕过与授权弹窗伪造（Prompt Spoofing）（覆盖捆绑脚本解释器滥用、Electron `"RunAsNode"` fuse 未禁用及 Hardened Runtime 下残留 `"com.apple.security.get-task-allow"` 调试授权引发的进程代码注入，涉及 CWE-276 与 CWE-497）
* **活跃时间与地区**：2025 年 8 月 11 日首次公开披露 `CVE-2025-8672`（GIMP），2025 年 8 月 26 日披露其余 5 项 CVE；由 AFINE Team 研究员 Karol Mazurek 提交并经 CERT Polska 协调漏洞披露（CVD）发布 · 全球 macOS 桌面端用户 · 共涉及 6 款主流 macOS 应用与 6 个独立 CVE（原文未披露野外攻击事件数量或损失金额）
* **涉事软件与样本**：
  * **GIMP**（`CVE-2025-8672`，CWE-276）：macOS 版 `3.1.4.2` 之前所有版本受影响，已在 `3.1.4.2` 修复；原因：捆绑内置 Python 解释器继承主应用包 TCC 权限。
  * **Mosh-Pro**（`CVE-2025-53811`，CWE-276）：macOS 版 `1.3.6` 及之前所有版本受影响，已在 `1.3.7` 修复；原因：Electron `"RunAsNode"` fuse 保持开启。
  * **Cursor**（`CVE-2025-9190`，CWE-276）：macOS 版 `15.4.1` 及之前所有版本受影响；项目维护者认定“包含本地攻击者的场景”超出其既定威胁模型，决定不予修复；原因：Electron `"RunAsNode"` fuse 保持开启。
  * **Nozbe**（`CVE-2025-53813`，CWE-276）：macOS 版 `2025.11` 之前所有版本受影响，已在 `2025.11` 修复；原因：Electron `"RunAsNode"` fuse 保持开启。
  * **MacVim**（`CVE-2025-8597`，CWE-497）：macOS 版 `r181.2` 之前所有版本受影响，已在 `build r181.2` 修复；原因：虽经 Hardened Runtime 签名，但残留 `"com.apple.security.get-task-allow"` entitlement。
  * **Invoice Ninja**（`CVE-2025-8700`，CWE-497）：macOS 版 `5.0.175` 之前所有版本受影响，已在 `5.0.175` 修复；原因：虽经 Hardened Runtime 签名，但残留 `"com.apple.security.get-task-allow"` entitlement。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非特权本地载荷或恶意应用落地

* **行为序列与强迫交互**：
  1. 攻击者在受害者 macOS 系统上获得非特权本地用户执行上下文（例如通过诱导运行的低权限恶意应用程序），扫描本地已安装的高信任度第三方桌面应用（如 GIMP、Mosh-Pro、Cursor、Nozbe、MacVim、Invoice Ninja 等存在配置缺陷的特定版本）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借壳受信任宿主应用上下文执行恶意代码

* **行为序列与强迫交互**：
  1. **捆绑解释器滥用（GIMP）**：本地恶意代码直接调用 GIMP 应用包内置的 Python 解释器传入任意命令或脚本，使其以 GIMP 主应用的签名身份运行。
  2. **Electron `RunAsNode` 启用（Mosh-Pro、Cursor、Nozbe）**：借助目标应用未关闭的 `"RunAsNode"` fuse 配置，在无管理员权限情况下直接在受信任 Electron 应用上下文中执行任意代码。
  3. **调试授权残留注入（MacVim、Invoice Ninja）**：常规情况下，根据苹果官方文档，非 root 用户运行带调试权限的工具时会触发要求输入系统管理员凭据的授权对话框；但由于 MacVim 与 Invoice Ninja 错误保留了 `"com.apple.security.get-task-allow"` entitlement，系统不会弹出任何管理员认证提示，恶意应用可直接向带有 Hardened Runtime 签名的目标进程附加调试器、读写进程内存并注入代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默继承既有 TCC 权限或伪造可信应用名义的原生授权弹窗

* **行为序列与强迫交互**：
  1. **零弹窗静默继承**：若受信任宿主应用此前已获用户授予特定 TCC（Transparency, Consent, and Control）权限，恶意代码将直接继承该宿主权限，在**不触发任何用户确认弹窗**的情况下访问用户隐私受保护目录中的敏感文件。
  2. **授权弹窗身份伪造（Prompt Spoofing）**：若恶意代码试图访问宿主尚未获批的其他 TCC 隐私资源，macOS 系统会向用户弹出原生 TCC 权限审批框——但弹窗上显示的请求主体并非恶意应用，而是用户高度信任的漏洞应用名称（如 GIMP、Cursor、MacVim 等），从而掩盖攻击者的真实恶意意图并大幅提升用户点击批准的概率。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当攻击载荷尝试访问宿主应用既有授权范围之外的隐私资源时，macOS 会以该受信任漏洞应用的名义向用户弹窗请求批准，从而伪装攻击者的恶意企图（"prompt the user for approval in the name of the vulnerable application, potentially disguising attacker's malicious intent"）。

#### 阶段 4：长期持有隐私访问权限并窃取受保护数据

* **行为序列与强迫交互**：
  1. 借助既有权限静默继承或用户被伪造弹窗误导点击批准后的新授权限，攻击者持续在受信任宿主上下文中读取隐私受保护文件夹及关联受限系统资源，完成越权数据访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CERT.PL — macOS TCC Bypass Research (Bundled Interpreters, RunAsNode & Prompt Spoofing)](https://cert.pl/en/posts/2025/08/tcc-bypass)
