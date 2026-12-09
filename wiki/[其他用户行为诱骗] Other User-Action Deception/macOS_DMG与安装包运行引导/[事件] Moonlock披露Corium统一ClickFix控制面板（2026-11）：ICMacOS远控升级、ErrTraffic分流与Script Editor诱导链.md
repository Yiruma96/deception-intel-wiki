# [事件] Moonlock披露Corium统一ClickFix控制面板（2026-11）：ICMacOS远控升级、ErrTraffic分流与Script Editor诱导链

* **攻击类型**：高危权限诱导（用户自触发 Terminal / Script Editor 执行绕过 Gatekeeper） · 商业化 ClickFix 控制面板编排、合法站点劫持覆盖与远控窃密投递
* **活跃时间与地区**：2025 年 12 月（`ErrTraffic` 曝光，售价约 `$800`）至 2026 年 11 月（`PasteSwitch` 自 2026 年 5 月起活跃；2026 年 11 月 9 日 Hudson Rock 披露 `Corium` 在暗网论坛 `Exploit[.]in` 售卖；2026 年 11 月 13 日 Moonlock 发布专题报告；至少 3 起独立 macOS 窃密活动已实战采用 `Script Editor` 点击诱导）；面向全球分发（控制面板支持 `RU`、`EN`、`PT`、`ES` 四语种）
* **涉事软件与样本**：ClickFix 控制面板与分流工具 `Corium`（推广者 `Cassiopedia`，在 `Exploit[.]in` 售卖，同品牌另售 Tron 加密货币抽干器与自动提现助记词检查器）、`Icarus` ClickFix 面板（`GlowComa` 出售）、`ErrTraffic`（约 `$800`）；活动与载荷 `ICMacOS`（由窃密木马升级为远程访问木马 RAT）、`Atomic Stealer (AMOS)`、`PasteSwitch`（劫持正版 HBO Max Reddit 账号，仿冒 `Claude Code` 与 `ChatGPT`）、`Security.exe`（控制面板展示的 Windows 载荷）；诱饵与机制涵盖 `Windows Update`、`Cloudflare`、`Windows Defender`、正版 Apple 开发者签名恶意 DMG 及 macOS `Terminal` / `Script Editor`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：黑产面板自动化编排与推广/劫持站点引流

* **行为序列与强迫交互**：
  1. 攻击者通过商业化 ClickFix 控制面板（如 `Corium`、`Icarus`）上传载荷、选定诱饵模板并配置监控面板（统计访客 OS/浏览器、页面浏览、CAPTCHA 点击、执行数与转化率），结合暗网广告（如 Google 赞助广告）及 SEO 投毒引流，或借 `ErrTraffic` 按访客操作系统定向分流（面向 macOS 访客下发 `AMOS`）。
  2. `Corium` 另提供单行 JavaScript 嵌入模块，可直接植入已被攻陷的合法网站 `</body>` 标签之前，在受信任原网页上叠加模糊背景并强行弹出虚假验证框，省去伪造钓鱼域名的环节；尽管卖家 `Cassiopedia` 宣称支持 macOS，Hudson Rock 与安全研究员核验其公开控制面板截图目前仅实证包含 Windows 投递选项，但页面架构具备跨端拓展潜力。

![阶段 1 实景（报告原图）：Corium 控制面板界面，展示 Windows 投递选项、转化漏斗统计及多类伪装落地页模板](../../assets/report_screenshots/p1_perm/moonlock-com-c395b0d882_c6c00068.png)

* **真实诱骗原话 / 界面文案**：

> **【控制面板截图实景模板文案】**
> * `"Windows KB5035238 update animation with captcha"`（“带人机验证的 Windows KB5035238 更新动画”）
> * `"Dark Cloudflare verification screen"`（“暗色 Cloudflare 验证界面”）
> * `"Windows Security alert screen"`（“Windows 安全告警界面”）

#### 阶段 2：规避系统粘贴警告的多元引导与 `Script Editor` 触发

* **行为序列与强迫交互**：
  1. 针对 macOS 访客，攻击链除在虚假站点提示复制命令粘贴进 `Terminal`（或依托 `Icarus` 面板配合复制粘贴命令）外，还衍生出右键/拖拽安装包至 `Terminal` 运行的变体，以及借 `PasteSwitch` 引导直接下载带正版被盗/伪造 Apple Developer 签名的仿冒 `Claude Code`/`ChatGPT` 恶意 DMG。
  2. 为对抗终端粘贴告警，至少 3 起独立 macOS 窃密活动演进为利用网页自动化 `"Download"` 按钮直接唤起系统原生 `Script Editor`（脚本编辑器），界面预填充包含隐藏恶意脚本的代码，进而引导用户直接点击 `"Play"` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 引导用户“复制修复/安装命令粘贴至终端”，或将下载文件“右键点击/拖拽至 Terminal 安装”，以及在网页点击 `"Download"` 按钮自动唤起预填代码的 `Script Editor` 并提示点击 `"Play"` 按钮完成操作。

#### 阶段 3：用户自触发运行绕过 Gatekeeper 隔离机制

* **行为序列与强迫交互**：
  1. 当受害者主动在 `Terminal` 回车执行、在 `Script Editor` 点击 `"Play"`，或安装带有窃取/伪造合法 Apple 签名的恶意 DMG 时，相关操作均归因于用户主动发起或已具签名背书，直接绕过 macOS 内置 Gatekeeper 与下载隔离检查。
  2. Windows 侧在 Corium 中则对应诱骗用户使用 `Win + R`、`Win + X`、`Ctrl + L`（资源管理器地址栏）或 `search-ms:` 等系统原生入口自触发载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密收割与向全功能远控（RAT）演进

* **行为序列与强迫交互**：
  1. 载荷落地后收割浏览器凭据、macOS 钥匙串（Keychain）内容及加密资产（Corium 同品牌生态亦配套 Tron 抽干器与助记词自动转出工具）。
  2. 以 `ICMacOS` 为代表的新一代 macOS 窃密载荷已进一步集成了远程访问功能，从一次性窃密木马升级为可对受感染 Mac 维持持续操控的远程访问木马（RAT）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **网页劫持与跨端投递架构**：`Corium` 支持向受控或被黑网页的 `</body>` 前植入单行 JavaScript，利用全屏半透明/模糊遮罩劫持受信任站点的前端交互上下文，并通过面板实时遥测访客 OS/浏览器与转化率；Windows 面板内置无窗闪烁绕过检测选项，而 macOS 侧则利用 `Script Editor` 预填脚本与 Apple 签名伪装 DMG 规避静态与下载闸门检测。
* **载荷持久化演进**：`ICMacOS` 由基础钥匙串/浏览器窃密向具备交互式远控通道的 RAT 形态升级；针对该类风险的端侧防护需聚焦非预期浏览器唤起 `Script Editor`/`osascript`、异常 `curl`/shell 派生链及伪装签名应用校验。
* **关联战术归纳**：覆盖社会工程诱导自执行（Initial Access/Execution）、安全校验规避（Defense Evasion）及远控与凭据窃取（Credential Access / Command and Control）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hackers came up with a new platform to manage ClickFix attacks - Moonlock](https://moonlock.com/new-platform-corium-clickfix-attacks)
