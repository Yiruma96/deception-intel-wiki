# [事件] Iru 2026年5月macOS季度威胁报告：Tahoe 26.4终端粘贴警告与脚本编辑器绕过、DPRK假面试三路投放及伪装Apple组件LaunchAgent

* **攻击类型**：macOS 季度端侧高危诱骗与投毒态势综述 · ClickFix 社工指令绕过（借助 Script Editor URL Scheme 绕过 macOS Tahoe 26.4 终端粘贴警示）、DPRK `"Contagious Interview"` 多渠道假技术面试诱骗（假修摄像头 ClickFix + 恶意 npm 包 + 恶意 VS Code 工作区任务），以及伪装 `com.apple.*` 系统组件的供应链远控持久化
* **活跃时间与地区**：2026 年 5 月（Iru 季度威胁报告，覆盖 2026 年第二季度 macOS 生态态势，含 3 月 `TeamPCP` 事件、3 月 31 日 `axios` 投毒事件及 4 月 `Bitwarden CLI` npm 仿冒事件） · 全球 macOS 与开发者终端（重点针对加密货币、AI 与 Web3 开发者） · 定量指标：被劫持维护者账户的 `axios` 周下载量超 **1 亿次**（涉及 `1.14.1` 与 `0.30.4` 两个后门版本）；AI 辅助窃密木马 `MonetaStealer` 在分析时 VirusTotal 检出率为 **0**；本季度 Iru 新增部署 **115 条**检测规则，为 **25%** 的 macOS 适用 CVE 与 **18.6%** 的 Windows 适用 CVE 补充情报，并向苹果贡献 **6 项** CVE 及 **3 项**无 CVE 编号致谢（另获 Carbon Copy Cloner `7.1.5` 隐私绕过致谢 `1` 项）
* **涉事软件与样本**：
  * **ClickFix 与木马化安装包家族**：`Atomic Stealer (AMOS)`、`MonetaStealer`（早期 AI 辅助窃密木马，初始 0 检出）、伪装音乐插件的 macOS DMG 加载器；仿冒诱饵涵盖假验证码、苹果主题假“释放磁盘空间”页面、恶意广告投毒的 `ChatGPT` 与 `Atlas` 浏览器下载页、误植域名（typosquatted）加密钱包安装流程及木马化加密应用
  * **DPRK `"Contagious Interview"` 家族**：`BeaverTail`（含 Qt 编译变种）、`InvisibleFerret`、`OtterCookie`、`FlexibleFerret`（含一度绕过 XProtect 的合法 Apple Developer 签名样本）、`MonetaStealer`
  * **供应链投毒与 RAT 家族**：`axios`（`1.14.1`、`0.30.4`）拉取幽灵依赖 `plain-crypto-js@4.2.1` 投递跨平台 RAT `WAVESHAPER.V2`（关联 DPRK 阵营）；恶意 npm 包 `velora-dex-sdk` 投递 Go 编写的 macOS RAT `MiniRAT`；`Shai-Hulud` npm 蠕虫（2026 年“Third Coming”活动针对 `Bitwarden CLI` 与 `Checkmarx` 工具链）；3 月 `TeamPCP` 攻陷 `Trivy`、`KICS`、`LiteLLM` 与 `Telnyx`；4 月 `Bitwarden CLI` npm 仿冒包
  * **持久化与关联漏洞**：以 `com.apple.*` 命名的伪装 `LaunchAgent` 与落地文件；核心服务 root 提权 `CVE-2026-20617`、`CVE-2026-20615`，沙箱逃逸 `CVE-2026-28827`，受保护 iCloud 文档窃取隐私漏洞 `CVE-2026-28881`（以及常见 macOS 破解工具本地提权、`OpenClaw` 自主 AI 智能体命令执行面与 Homebrew Cellar 遗留旧版可执行文件盲区）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（ClickFix 多主题诱饵、LinkedIn 假面试与开发生态投毒）

* **行为序列与强迫交互**：
  1. **ClickFix 与恶意广告通道**：攻击者在 macOS 生态大面积投放伪装为假验证码（fake CAPTCHAs）、苹果视觉风格的假“释放磁盘空间（reclaim disk space）”页面、通过恶意广告推广的假 `ChatGPT` 与 `Atlas` 浏览器下载站、针对加密钱包的拼写仿冒安装流、木马化加密应用，以及伪装为音乐插件的 DMG 加载器，诱导用户按指引复制执行命令或运行安装。
  2. **DPRK `"Contagious Interview"` 三路诱骗通道**：朝鲜关联假招聘人员在 LinkedIn 接触加密货币、AI 与 Web3 开发者，以参加“技术评估（technical assessments）”或居家编程测试为由，同时经由三条渠道展开投递——假视频面试期间弹出的“修复摄像头驱动”式 ClickFix 提示、作为编程挑战下发的恶意 npm 软件包，以及内含恶意任务配置（task configurations）的木马化 Visual Studio Code 工作区。
  3. **上游供应链投毒通道**：3 月 31 日攻击者劫持 `axios` 维护者账户发布后门版本 `1.14.1` 与 `0.30.4`，并借助 `velora-dex-sdk` 等恶意 npm 包直接触达开发者主机。
* **真实诱骗原话 / 界面文案**：

> **【原文引号词组与转述诱骗话术】**
> * `"reclaim disk space"`（“释放磁盘空间”——苹果风格虚假页面诱导清理磁盘）
> * `"technical assessments"`（“技术评估”——LinkedIn 假猎头诱骗开发者参与编码测试）
> * `"fix your camera driver"`（“修复你的摄像头驱动”——假视频面试中伪造的 ClickFix 排障提示）
> * 其余途径依托假 CAPTCHA 验证框、恶意广告投递的假 `ChatGPT`/`Atlas` 下载页及假音乐插件 DMG 界面诱导操作（报告未转录完整逐字长句）。

#### 阶段 2：绕过终端粘贴防线（从 Terminal 切换 Script Editor URL Scheme 与 IDE 自动执行）

* **行为序列与强迫交互**：
  1. 苹果在 **macOS Tahoe 26.4** 中为系统终端（Terminal）上线了粘贴警告提示（paste-warning prompt），以阻断用户盲目粘贴执行 ClickFix 命令。
  2. 攻击者随即调整链路，在 ClickFix 诱导中改用 **URL scheme** 自动拉起 **Script Editor（脚本编辑器）**，完全绕过 Tahoe 26.4 新增的终端粘贴防线。
  3. 在面向开发者的面试与供应链支线中，攻击者利用木马化 VS Code 工作区内的恶意任务配置以及恶意 npm 依赖安装流程，绕开人工终端粘贴交互直接触发载荷执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增话术（主要通过 URL scheme 协议跳转拉起 Script Editor 或借助 IDE 任务配置实现防线绕过）。

#### 阶段 3：多宿主载荷落地与免杀规避（`curl`/`osascript`/`bash` 链、签名绕过与 AI 载荷）

* **行为序列与强迫交互**：
  1. 经由 Terminal 或 Script Editor 拉起的执行链进一步派生 `curl`，或通过 `osascript` 串联 `bash` 与 `AppleScript` 从远端拉取第二阶段恶意载荷（覆盖 `AMOS`、0 检出的 AI 辅助窃密木马 `MonetaStealer` 等）。
  2. `"Contagious Interview"` 与供应链通道在终端落地 Qt 编译的 `BeaverTail`、`InvisibleFerret`、`OtterCookie`、`FlexibleFerret`（其中部分样本带有合法 Apple Developer 签名，上线初期成功绕过 XProtect 拦截）、跨平台 RAT `WAVESHAPER.V2`（经由 `axios` 的幽灵依赖 `plain-crypto-js@4.2.1` 下发）以及包含反虚拟机检测的 Go 远控 `MiniRAT`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：仿冒 Apple 系统组件持久化驻留与加密通信控制

* **行为序列与强迫交互**：
  1. 报告特别指出本季度多条链路（包括 `AMOS` 新发现的未公开持久化机制、Axios RAT `WAVESHAPER.V2` 与 `MiniRAT`）普遍采用将落地文件与 `LaunchAgent` 持久化项命名为 `com.apple.*` 前缀的伪装手法，使其混迹于 macOS 原生系统服务中实现开机驻留。
  2. `MiniRAT` 完成驻留后通过 `AES` 加密通道与 C2 通信；与此同时，开发者生态还面临 `Shai-Hulud` 蠕虫针对 `Bitwarden CLI` 与 `Checkmarx` 工具链的横向渗透，以及软件破解工具本地提权与 Homebrew Cellar 遗留可运行旧版二进制带来的暴露风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ClickFix 执行链演进与行为骨架**：在 macOS Tahoe 26.4 引入 Terminal 粘贴警告后，攻击者立即通过 URL scheme 唤起 Script Editor 绕过交互拦截；典型执行链表现为 Terminal 或 Script Editor 派生 `curl`、`osascript` 串联 `bash` 以及 `AppleScript` 拉取远端载荷，或通过 VS Code 恶意任务配置及 `npm` 依赖链（`axios` `1.14.1`/`0.30.4` → `plain-crypto-js@4.2.1` → `WAVESHAPER.V2`；`velora-dex-sdk` → `MiniRAT`）在开发者上下文触发。
* **系统伪装、签名过检与抗分析特征**：
  * **系统名称混淆**：`MiniRAT` 与 `WAVESHAPER.V2` 等样本普遍使用 `com.apple.*` 命名格式创建落地文件与 `LaunchAgent` 持久化条目以伪装成苹果官方系统组件。
  * **免杀与反检测**：`FlexibleFerret` 出现使用 Apple Developer 签名初始绕过 XProtect 的样本；`MiniRAT`（Go 语言编写）集成反虚拟机检测（anti-VM checks）与 `AES` 加密 C2；`MonetaStealer` 依托 AI 辅助开发实现早期样本在 VirusTotal 上 0 检出。
* **关联系统漏洞与衍生暴露面**：报告同期记录苹果在 macOS Tahoe 26.3/26.4 及 Sonoma 14.8.4 等版本修补的 6 项研究员上报漏洞（含 CoreServices 提权 `CVE-2026-20617`、`CVE-2026-20615`，沙箱逃逸 `CVE-2026-28827`，受保护 iCloud 文档窃取 `CVE-2026-28881`），以及第三方破解器提权漏洞、自主 AI 智能体 `OpenClaw` 深层 Shell 执行权限被武器化风险及 Homebrew Cellar 遗留旧版可执行文件审计盲区。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Iru Quarterly Threat Report: May 2026 - Iru](https://www.iru.com/blog/threat-report-may-2026)
