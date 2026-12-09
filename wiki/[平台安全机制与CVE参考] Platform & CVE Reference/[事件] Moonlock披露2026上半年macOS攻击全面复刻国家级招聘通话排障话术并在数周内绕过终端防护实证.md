# [事件] Moonlock披露2026上半年macOS攻击全面复刻国家级招聘通话排障话术并在数周内绕过终端防护实证

* **攻击类型**：高危权限诱导（macOS 完全磁盘访问 FDA 与用户自触发执行诱导） · 跨平台 ClickFix 社工排障与开发者供应链凭据收割
* **活跃时间与地区**：2026 年上半年（报告于 2026 年 7 月 16 日发布，延续 2025 年波及全球 80 余国态势：2025 年 macOS 后门变体增 67%、窃密变体增 17%）；Moonlock Engine 终端遥测显示广告软件（65.2%）与 PUA（25.1%）占检出总量大宗，窃密（1.7%）、后门（1.9%）与木马（1.2%）占比不足 5% 但危害集中；VirusTotal 同期 macOS 独立恶意样本增约 40%，新家族近翻倍；`Odyssey`（62.7%）与 `AtomicStealer (AMOS)`（29.8%）合占窃密检出超 90%；`SHub.Loader` 占加载器检出 90.7%；超半数恶意 Mach-O 携带数字签名，约 20% 滥用有效或近期吊销的 Apple Developer 证书
* **涉事软件与样本**：恶意家族包括 `Odyssey`、`AtomicStealer (AMOS)`、`Banshee`、`DigitStealer`、`NovaStealer`、`SHub.Loader`、`TinivDownloader`、`notnullOSX`、`ZoomStealer`、`MacSync`、`GhostClaw`/`GhostLoader`、国家级行动关联家族（`UNC1069`、`BlueNoroff`/`Lazarus` 战术复刻）及 `TeamPCP`（`Shai-Hulud` 供应链波次）；伪装诱饵与样本名涵盖 `Homebrew`、`TradingView`、`LogMeIn`、`Claude_Code_Desktop.dmg`、`OpenClaw_Installer.pkg`、`ChatGPT_Plus_v2.dmg`、假冒企业会议软件（Zoom/Teams/Webex）、`WallSpace` 壁纸应用、OpenAI `Codex` macOS 假构建版、Apple 磁盘清理弹窗及 `claude.ai` 公共 Artifact；高危权限为 `Full Disk Access (FDA)`；供应链波及 `Trivy`、`LiteLLM`（1.82.7/1.82.8）、Checkmarx 系列插件与镜像、`Bitwarden CLI`（2026.4.0）、`Axios`、`TanStack` 及 marimo notebook（`CVE-2026-39987`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台同源引流与国家级话术平民化

* **行为序列与强迫交互**：
  1. 普通犯罪团伙全面复刻朝鲜关联团伙（BlueNoroff/Lazarus/UNC1069）剧本，借助共享 C2、域名与投递链对 Windows 与 macOS 双端同步发起攻击（如 3 月假冒 VC 行动按 URL 参数区分双端构建，2 月 UNC1069 单次协同部署 7 款 macOS 家族）。
  2. 诱饵入口从通用 CAPTCHA 加速转向高信任开发/AI 工具赞助广告与高社交信任渠道：包括 LinkedIn 高薪招聘、日历邀请、冒充 Cloudflare/Zoom/Google 验证页、假冒 `Codex` 搜索结果（5 月中旬 3 个样本上传一周仍 0/72 检出）、被劫持 YouTube 频道（如沉寂十年后借单条 `WallSpace` 视频两周获 5 万播放），以及滥用受信任域名 `claude.ai` 发布公共 Artifact（检出前累计超 16,000 次浏览）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼指南标题原话】**
> * `"macOS Secure Command Execution"`（“macOS 安全命令执行”——攻击者通过 Google 赞助广告引流至托管在 `claude.ai` 公共 Artifact 上的虚假安全指南）
>
> **【原文转述话术】**
> * 借助 LinkedIn 职业引流、虚假 VC 投资洽谈与日历邀约建立社交信任，并在页面中制造紧迫倒计时。

#### 阶段 2：ClickFix 故障诱导与数周内绕过系统粘贴防护

* **行为序列与强迫交互**：
  1. 经典 ClickFix 链向受害者展示“CAPTCHA 验证”“视频通话音频故障”或“文档无法渲染”等人工障碍，指示其亲自复制修复命令并在终端（Terminal）粘贴运行，从而绕过传统下载文件隔离与 Gatekeeper 拦截（2025 年 ClickFix 占初始入侵入口 47%）。
  2. Apple 在 macOS Tahoe 26.4 推出针对浏览器复制内容粘贴进终端的拦截警告对话框后，攻击者在短短数周内即切换协议载体完成绕过：改为通过 `applescript://` URL Scheme 直接从浏览器唤起系统 `Script Editor`（脚本编辑器）执行内嵌脚本，完全避开 Terminal 粘贴检测；伪装苹果官方“清理磁盘空间”的诱饵同步上阵。
* **真实诱骗原话 / 界面文案**：

> **【假冒苹果弹窗界面原话】**
> * `"Reclaim disk space on your Mac"`（“回收 Mac 磁盘空间”——仿冒 Apple 系统界面诱导通过 `applescript://` 唤起 `Script Editor` 执行脚本）
>
> **【原文转述话术】**
> * 向受害者展示人机验证未通过、视频通话音视频故障或文档无法渲染等异常，提示其“复制修复命令、打开终端粘贴并回车执行”（`"Copy this command, open Terminal, paste it, and press Enter"`）。

#### 阶段 3：常规安装伪装诱授完全磁盘访问（FDA）

* **行为序列与强迫交互**：
  1. 除无文件命令行外，针对高净值目标（如要求加密资产超 `$10,000` 才放行下发载荷的 `notnullOSX`）同时保留伪装应用安装路径（如 `WallSpace` 壁纸及带正规签名/近期吊销证书的 DMG/PKG）。
  2. 在看似正常的安装引导步骤中，诱导受害者主动在系统设置中授予 `Full Disk Access (FDA)` 权限，从而无需突破权限边界即可一次性敞开 iMessage 历史、Apple Notes、Safari Cookie 与系统敏感目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持久化窃密远控与开发者供应链级联投毒

* **行为序列与强迫交互**：
  1. 窃密木马不再止步于“即偷即走”，而是演进为持久化远控植入体（如 `notnullOSX` 分阶段拉取模块搜集加密钱包、Telegram 会话、SSH 密钥、云凭据与包管理令牌，静默替换钱包客户端并借正常 Firebase 流量维持 C2，首发仅 10/64 引擎检出）；`GhostLoader` 进一步针对性收割 AI 编程助手账户凭据并向配置植入恶意 MCP 服务。
  2. 攻陷开发者单机或 CI/CD 后，攻击者（如 `TeamPCP` 发起的 `Shai-Hulud` 行动）利用盗取的发布令牌实施级联投毒：3 月攻陷 `Trivy` 后 5 天内即在月下载 9,500 万次的 `LiteLLM`（1.82.7/1.82.8）植入利用 Python `.pth` 自动执行的后门（存活约 5 小时），随后波及 Checkmarx 插件、Bitwarden CLI、Axios（存活 3 小时）与 TanStack（6 分钟产出 84 个产物，借 Claude Code 会话钩子持久化）；5 月 10 日更出现由 LLM 代理实时编排的攻击链，1 小时内经多跳 IP 并发转储内部数据库。

![阶段 4 实景（报告原图）：2026 上半年 Moonlock 终端恶意软件检出类型分布（Adware 65.2%、PUA 25.1%，窃密与后门合计不足 5%）](../assets/report_screenshots/p1_perm/moonlock-com-8f2de875ba_5190ee04.png)

![阶段 4 实景（报告原图）：2026 上半年 macOS 窃密木马家族检出占比（Odyssey 62.7%、AtomicStealer 29.8%）](../assets/report_screenshots/p1_perm/moonlock-com-8f2de875ba_104c5b0f.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **签名滥用与无文件/跨进程执行架构**：VirusTotal 恶意 Mach-O 上传样本中超半数经过数字签名（约 20% 使用有效或近期吊销的 Apple Developer 证书）以削弱 Gatekeeper 初筛拦截；ClickFix 变体通过 `applescript://` URL 协议唤起 `Script Editor` 的 `do shell script` 与内存无文件 `JXA` 执行链，规避 macOS Tahoe 26.4 的 Terminal 粘贴告警。
* **高隐蔽模块化设计与供应链持久机制**：`notnullOSX` 采用 Go 语言编写并经 `garble` 混淆，内置资产净值门槛过滤逻辑、Electron `app.asar` 替换劫持与伪装 Firebase 通道 C2；供应链载荷则依托 Python `.pth` 解释器启动自动执行机制及 AI 编程助手（MCP 配置与 Claude Code 会话钩子）实现隐蔽驻留。
* **关联战术归纳**：核心涵盖社会工程诱导用户自执行（Initial Access/Execution）、凭据与开发者令牌窃取（Credential Access）以及供应链级联扩散。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Moonlock's Mid-2026 macOS Threat Report: Criminal Adoption of In-Call Fix Lures & Rapid Countermeasure Bypass - Moonlock Lab](https://moonlock.com/mid-2026-macos-threat-report)
