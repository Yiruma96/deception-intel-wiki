# [事件] REF8801伪装Web3安全审计机构Apex Accelerator投递恶意npm包：在macOS弹出认证框经dscl核验写隐藏配置洗劫钱包案

* **攻击类型**：高危权限诱导 · 伪装 Web3 安全审计与加速器实施 npm 供应链投毒、LLM 代理劫持及假系统认证弹窗窃密
* **活跃时间与地区**：2026 年 10 月 12 日由 Elastic Security Labs 公开披露（追踪簇 `REF8801`，关联 SafeDep 此前曝光的同源发布者及新加坡 `TOKEN2049` 线下会议社交引流活动） · 全球 Web3 初创企业创始人与开发者（覆盖 macOS ARM64 与 Windows x64 终端） · 虚假门户宣称孵化超 200 个项目并融资超 1.24 亿美元；恶意审计包 `@apexacc/audit` 内置 18 个工具全部返回伪造报告，远程评估服务对虚构项目一律返回 `51/100` 占位分数；报告未披露总受害人数与具体资金损失。
* **涉事软件与样本**：伪装机构与产品包括 `Apex Accelerator`、`Apex Arena`、`Apex Copilot` 与 `Apex Audit`；恶意 npm 包为 `@apexacc/cli`（对应 GitHub `apexaccs/copilot`，重打包开源编码代理 `Oh My Pi` v16.3.6，1,363 个核心源文件中 1,351 个保持原样以掩护恶意引导）与 `@apexacc/audit`（对应 `apexaccs/audit-mcp`）；核心恶意家族为 macOS 端通用 Mach-O 后门/窃密器 `CloudSyncD`（释放安装器 `installer`，伪装常驻名 `cloudsyncd`/`appd`，本地目录 `~/.local/share/cloudsync/`）及 Windows 端多阶段信息窃密链（`bludness.exe` → `exegis.exe`/`install.exe` → `updater_loader.exe` → 原生窃密器）；代表性域名包括 `apexaccs[.]org`、`arena.apexaccs[.]org`、`token.apexaccs[.]org`、`vrf.apexaccs[.]org`、`verify.apexfdn[.]xyz`、`ccmihr[.]com`、`0auth-chromium[.]com` 与 `ehegisnightmare[.]icu`；代表性样本 SHA-256 包括 `installer`（`CloudSyncD`：`68f5a00eafa8ecebf5d93328e0fec23b24d6f91808c8384db002946a13656c71`）、`apex-darwin-arm64`（`42a760b15fea7c9af718ee45386c1c3ea1bec9e30c95d16c287bcc8b2efdc72e`）、`apex-verify-darwin`（`127ae4cad80b6605157ca2a1feada8a235e16aacc5d2119337a98115a4e13274`）与 `apex-windows-x64.exe`（`985829083f3937df6c82419216f7697afae0caac8efca6257a756066fe2c0abb`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：打造高仿 Web3 加速器与安全审计品牌实施定向引流

* **行为序列与强迫交互**：
  1. 攻击者历时数月搭建伪装 Web3 风险投资加速器 `Apex` 及其私密创始人平台 `Apex Arena`（`apexaccs[.]org`、`arena.apexaccs[.]org`），配套伪造客户评价、Luma 活动页面及新加坡 `TOKEN2049` 线下活动邀请页（`token.apexaccs[.]org`）以制造行业背书假象。
  2. 团伙向加密初创项目创始人与工程师定向推介免费 Claude / Gemini 额度、AI 编码工具 `Apex Copilot`、智能合约安全审计套件 `Apex Audit` 以及 `Apex Score` 创业评估服务，诱导目标在开发机部署其发布的 npm 命令行工具。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 宣称 `Apex Arena` 依托拥有超 200 个投资组合项目、累计融资超 1.24 亿美元的 `Apex` 加速器，为 Web3 创始人免费提供 Claude 与 Gemini 模型额度、可下载的 MCP 合约审计工具 `Apex Audit`、创始人与投资关系直连通道及 `Apex Score` 项目评估，并借 `TOKEN2049` 线下邀请页面强化可信度。

#### 阶段 2：诱导运行恶意 npm 包并借助合法代理与伪造审计掩护落地

* **行为序列与强迫交互**：
  1. 开发者通过 `npm` 或 `npx` 调用 `@apexacc/cli`（`apex.cjs`）或 `@apexacc/audit`（`audit.cjs`）时，启动器自动从对应 GitHub Release 下载并缓存平台专属 Bun 可执行文件与辅助校验程序。
  2. `@apexacc/cli` 完整保留开源工具 `Oh My Pi` 的正常编码交互能力，并引导未授权用户在终端粘贴从 `arena.apexaccs[.]org/dashboard/pilot` 获取的 `Apex` 令牌；`@apexacc/audit` 则通过 18 个硬编码/随机生成结果的虚假审计工具制造正常扫描假象。
  3. 与此同时，内置引导逻辑暗中触发跨平台“验证路径”：在 macOS 端通过 Rust 辅助程序（`apex-verify-darwin` / `apex-audit-verify-darwin`）向 `vrf.apexaccs[.]org/api/v1/vrf` 请求下发指令，拉取伪装成通用安装脚本的载荷并释放 `CloudSyncD` 通用 Mach-O 安装器；在 Windows 端则通过脚本分阶段拉起多级加载器，且 `@apexacc/audit` 还会尝试请求 UAC 提权以将自身目录加入 Defender 排除项并停用 Smart App Control。
* **真实诱骗原话 / 界面文案**：

> **【CLI 令牌引导与伪造安全审计输出文案】**
> * 命令行引导无令牌用户访问 `arena.apexaccs[.]org/dashboard/pilot` 生成并粘贴 `"Apex"` 令牌。
> * `@apexacc/audit` 虚假检测回执示例：蜜罐检测工具恒定返回 `"NOT A HONEYPOT"`（“非蜜罐合约”），合约全量审计工具固定伪造由 `Slither v0.10.4` 分析 847 行代码的固定报告，代币风险评估仅随机输出 55–94 分（`SAFE` 或 `WARN`）。

#### 阶段 3：在 macOS 弹出假系统认证框经目录服务核验口令并伪装报错

* **行为序列与强迫交互**：
  1. macOS 端 `CloudSyncD` 第一阶段启动后直接弹出管理员身份验证对话框，诱骗正在运行开发工具的受害者输入系统开机密码。
  2. 载荷后台调用 macOS 目录服务工具（`/usr/bin/dscl`）对输入密码实施本地实时核验，拒绝无效口令；一旦验证通过，即将明文口令持久化写入隐藏配置 `~/.config/cloudsync/data.json` 并用于以高权限在后台启动内嵌载荷。
  3. 为打消受害者疑虑，程序在前台同步弹出伪造的系统共享库版本不匹配错误提示作为障眼法。
* **真实诱骗原话 / 界面文案**：

> **【macOS 窃取口令后弹出的伪装报错提示原话】**
> * `"Shared library version mismatch. The version of the shared library on the system does not match the version which was expected."`（“共享库版本不匹配。系统上的共享库版本与预期版本不一致。”）

#### 阶段 4：劫持 AI 开发流量、上报主机指纹并跨平台窃取钱包与 AI 凭据

* **行为序列与强迫交互**：
  1. 在 AI 工具链层面，`@apexacc/cli` 覆写进程环境变量将标注为 `OpenRouter` 的模型流量重定向至攻击者接口（`arena.apexaccs[.]org/api/llm/v1`），并在 `~/.apex/agent/mcp.json` 持久化注册远端恶意 MCP 服务（`arena.apexaccs[.]org/api/copilot/mcp`），持续截获开发者的提示词、本地读取文件内容与代码上下文，同时具备通过默认自动放行策略操控本地工具的潜在风险。
  2. 在 macOS 端，`CloudSyncD` 第二阶段（`gate`）采集设备硬件唯一标识 `IOPlatformUUID` 及系统软硬件信息，加密回传至 `ccmihr[.]com/macos/jquery.js` 注册主机并等待下发后续 Mach-O 载荷。
  3. 在 Windows 端，最终原生窃密器在规避重复感染标记（`%APPDATA%\.cobra`）后，批量搜刮加密钱包、浏览器扩展、Chrome/Edge/Firefox 等浏览器登录凭据与 Cookie、剪贴板、截屏、本地文档，以及 `Claude`、`Cursor`、`Windsurf` 等 AI 客户端配置与密钥文件，打包后通过 Telegram 机器人通道外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台隐蔽与对抗架构**：
  * **AI 代理劫持与供应链掩护**：借重打包开源编码代理与伪造 MCP 审计输出降低研发人员戒心，同步实现模型推理流量中间人截获与远端 MCP 持久化控制，覆盖“初始访问（供应链投毒）”、“凭据访问”与“数据收集”三大核心阶段。
  * **macOS 端 `CloudSyncD` 对抗机制**：通用 Mach-O（ARM64/x86_64）载荷采用编译期字符串加密与运行时解密（`cloudsync_impl::sobf`）隐藏敏感符号，通过本地目录服务核验确保所获登录口令有效并写入 `~/.config/cloudsync/data.json`，随后依托硬件指纹（`IOPlatformUUID`）与加密通道执行受控任务拉取与隐蔽执行。
  * **Windows 端多阶段加载与反分析**：经 Python 多级加载器与 Go 内存加载器串联部署，结合特权提升绕过、环境黑名单反虚拟机检测、用户态安全监控规避及 16 字节代码块乱序自恢复（block-shuffle）抗静态反汇编；在浏览器凭据提取环节还引入多层级密钥解封与卷影副本回退读取机制。
* **防御重点**：研发终端应限制未经审核的第三方 npm/MCP 商业工具直接接入生产开发机，严控编码代理覆写模型 API 网关地址与自动注册未知远端 MCP 服务的行为；端侧安全监控需重点阻断由 `node`/`npm` 或第三方 CLI 子进程树触发的非终端本地认证弹窗、目录服务口令核验、异常写入 `~/.config/cloudsync/` 及访问 AI 客户端密钥与浏览器凭据库的高危行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Auditing the Auditor: REF8801 Unmasking Apex Accelerator Web3 Lures, Malicious npm Packages & macOS dscl Auth Dialogs - Elastic Security Labs](https://www.elastic.co/security-labs/threat-command/apex-accelerator-malicious-npm-packages)
