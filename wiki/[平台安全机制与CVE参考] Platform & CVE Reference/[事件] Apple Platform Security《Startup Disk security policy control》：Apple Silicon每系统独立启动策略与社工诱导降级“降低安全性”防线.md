# [事件] Apple Platform Security《Startup Disk security policy control》：Apple Silicon每系统独立启动策略与社工诱导降级“降低安全性”防线

* **攻击类型**：高危权限诱导 / 社工诱导启动安全策略降级（引导进入 recoveryOS 解除完整安全性以加载第三方内核扩展）
* **活跃时间与地区**：2024-12（档案基线时间） · 全球 · 原文未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：涉及系统机制为搭载 Apple 芯片的 Mac 中的「启动安全性实用工具」（Startup Security Utility）、recoveryOS 恢复环境及每操作系统实例独立的本地策略（LocalPolicy）；攻击伪装载体包括盗版外设驱动（专业音频/显卡加速驱动）、盗版破解软件/插件及部分高阶底层监控工具制作的图文引导卡片（本篇依托 Apple 官方安全架构文档，未关联具体样本包名、开发者、TeamID、域名、C2 或文件哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装驱动或破解软件投放，触发「完整安全性」拦截

* **行为序列与强迫交互**：
  1. 与采用全局单一设置的 Intel Mac 不同，搭载 Apple 芯片（Apple Silicon）的 Mac 为同一台设备上安装的每一个 macOS 实例独立维护启动安全策略（Per-OS Security Policy），并提供「完整安全性」（Full Security，默认）、「降低安全性」（Reduced Security）与「宽松安全性」（Permissive Security）三个层级；同时因安全降级强依赖物理按键与本地人工确认，Apple Silicon Mac 不再支持或使用固件密码。
  2. 在默认的「完整安全性」策略下，安装与启动过程会向 Apple 签名服务器请求绑定当前设备芯片唯一标识符（ECID）的个性化签名，防止回滚至旧版脆弱系统，并彻底禁止加载第三方内核扩展（Kext）。
  3. 攻击者将需要加载未受现代完整模式信任的 Kext 或未签名底层组件的恶意软件，伪装成专业音频/显卡加速驱动、盗版破解插件或底层监控工具进行分发；用户安装运行后，在默认「完整安全性」下加载直接失败。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪安装向导弹出图文步骤卡，诱导关机进入 recoveryOS

* **行为序列与强迫交互**：
  1. 由于远程恶意软件无法在用户不知情的情况下通过软件接口自动降级启动安全策略，伪安装向导或配套破解说明随即弹出分步图文引导卡片，谎称系统环境限制导致驱动或插件无法正常工作。
  2. 教程诱导受害者彻底关闭 Mac，随后持续按住电源按钮直至屏幕出现 `“Loading startup options”`（正在载入启动选项），点击「选项」（Options）并点击「继续」（Continue）以进入本地 recoveryOS 环境。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪装安装器与配套图文步骤卡以安装专业音频/显卡加速驱动、破解插件或修复系统底层组件兼容性为名，诱导受害者关机并长按电源键进入启动选项以修改系统安全设置（原文为综述转述，未提供逐字原话）。

#### 阶段 3：诱导在 Startup Security Utility 中输入管理员密码并降级策略

* **行为序列与强迫交互**：
  1. 进入 recoveryOS 后，界面提示受害者选择并输入本地管理员账户名称与密码完成授权，随后指引其从顶部菜单栏依次打开「实用工具」（Utilities）>「启动安全性实用工具」（Startup Security Utility）。
  2. 由于启动安全性实用工具内包含操作系统选择器，教程指示受害者在列表中选中目标启动盘（如 `Macintosh HD`），点击「安全策略」（Security Policy）。
  3. 受害者按指引将默认「完整安全性」（Full Security）切换为「降低安全性」（Reduced Security），并勾选「允许用户管理来自被认可开发者的内核扩展」（`Allow user management of kernel extensions from identified developers`）。（注：第三档「宽松安全性」`Permissive Security` 无法在图形界面直接选取，仅在用户在 recoveryOS 命令行执行 `csrutil` 等底层修改时自动触发。）
* **真实诱骗原话 / 界面文案**：

> **【引导指向的系统选项原文】**
> * `"Reduced Security"`（降低安全性）
> * `"Allow user management of kernel extensions from identified developers"`（允许用户管理来自被认可开发者的内核扩展）
>
> **【原文转述话术】**
> * 安装图文指引明确指示用户输入管理员密码后将目标启动磁盘安全策略切换为降低安全性，并勾选允许管理内核扩展（原文为综述转述，未提供逐字界面对话）。

#### 阶段 4：重启系统放行恶意 Kext 与底层组件驻留

* **行为序列与强迫交互**：
  1. 完成策略降级并重启进入 macOS 后，系统允许运行带有全局签名的旧版系统或用户核准的第三方内核扩展。
  2. 攻击者伪装的恶意驱动、破解组件或底层监控程序借此绕过原本的完整安全性约束成功加载，获得底层持久驻留与高权限执行能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Startup Disk security policy control for a Mac with Apple silicon - Apple Support](https://support.apple.com/guide/security-pdf/startup-disk-security-policy-control-sec7d92dc49f/web)
