# [APT] 朝鲜关联UNK_DeadDrop伪造猎头代码评审诱骗近百家机构开发者在macOS安装恶意VS Code扩展.vsix部署Overlord远控案

* **攻击类型**：APT 供应链钓鱼与高危权限/IDE 自动化诱导（伪造猎头招聘笔试与开源代码评审、滥用 VS Code/Cursor 工作区自动任务 `tasks.json`、侧载恶意 `.vsix` 扩展持久化、弹出伪造 macOS 系统密码框窃取钥匙串并部署跨平台远控）
* **活跃时间与地区**：2026 年 4 月–2026 年 5 月（历时 6 周，2026 年 6 月 8 日由 Proofpoint 披露） · 全球（以美国为主，波及英国、澳大利亚、法国、巴西、德国、印度、以色列、日本、荷兰、沙特阿拉伯、西班牙、中国台湾等） · 累计发送超 250 封钓鱼邮件，波及近 100 家金融、加密货币/DeFi、科技、教育、商业服务等行业机构；深度分析 10 个核心仓库（IOC 收录 13 个 GitHub/GitLab 恶意仓库，含约 6 轮迭代构建）
* **涉事软件与样本**：
  * **恶意家族与载荷**：跨平台 Go 开源远控衍生木马 `Overlord`（`github[.]com/vxaboveground/Overlord` 衍生，含自研模块 `browserlogin`、`companywallet`、`cleanup`，二进制：`google-update-support-linux-amd64`、`google-update-support-darwin-amd64`、`google-update-support-darwin-arm64` 及历史遗留参考 `google-update-support-windows-amd64.dat`/`.exe`）；macOS 伪造凭证弹窗 Mach-O 二进制 `darwin-password-prompt`；恶意 IDE 扩展 `google-update-support.vsix`（伪装为合法 Google 服务，含 `extension.js`、`package.json`）；Windows Electron 驻留脚本链（`run-update-hidden-launch.vbs`、`run-update.cmd`、`gus-node-bootstrap.js`、`windows-js-pipeline.js.enc`、`windows-agent-node.js.enc`、`detect_malware.py.enc`）
  * **被冒充公司与项目诱饵**：`Ondo Finance`、`Empower Pharmacy`、`NXLog`、`OnePlan`、`Hypen Connect`、`Valon`、`Nourish`、`NEMESIS`、`Pulsynk`、`Trixauvex`
  * **受诱骗宿主应用**：`Visual Studio Code`、`Cursor`、`VSCodium`
  * **C2 与发件/伪装基础设施**：C2 IP `23.137.105[.]75:5173`（macOS/Linux 使用持久化 WebSocket/WSS，Windows 使用 HTTP POST）；发件 IP `170.205.29[.]83`、`170.205.30[.]227`（Advin Services LLC，后期转向 Mailgun 与 MailHostBox）；伪造官网及发件域名 `ondofinance[.]tech`、`empowerpharmacy[.]space`、`nxlog[.]tech`、`onoplanoai[.]ink`、`onoplainai[.]ink`、`trixauvex[.]org`、`trixauvexnet[.]ink`、`contacttrixauvex[.]ink`、`mailtrixauvex[.]ink`、`pulsynk[.]org`、`mailpulsynk[.]xyz`、`nemesis[.]work`、`nemesistrade[.]work`、`predicttocareer[.]space`、`mailpredicttogether[.]ink`、`recruitvex[.]us`、`nowurisch[.]fit`、`hyperdevpipline[.]org`、`valorecuiting[.]online`、`migadyn[.]info` 等；恶意仓库涉及账号 `Pulsynk/pulsynk`、`Trixauvex-org/trixauvex`、`PedrinPY/rekt-db`、`wayout4u/rekt-db`、`Stomp47/rekt-db`、`sr-werney/forge-4626-invariants`、`ziobiri/forge-4626-invariants`、`mireles343/forge-4626-invariants`、`skyjum/x402-kit`、`rkama411/x402-kit` 及 GitLab 仓库 `pulsynk-org/rekt-db.git`、`trixauvex-org/x402-kit.git`、`predict-together/forge-4626invariants.git`
  * **关键 SHA-256 哈希**：
    * `settings.json`：`35813f4401d3ad77b618275473a556eb47bfa6f4b7439dd8943b19f81aa7252e`
    * `tasks.json`：`c935808147f0236c81483d7bbeda4b9d602f3595d5d4057f8115d39e222d1c4b`
    * `run-update-hidden-launch.vbs`：`4c0d9b802c075be79e9edb52d88f8dd72e6904f5c58267213745818470945c78`
    * `run-update.cmd`：`62761f38ed194c59abe15c49f09f0ebc431ac852c965180c9327ed84d3a454fb`
    * `gus-node-bootstrap.js`：`d3ebce2f05fe91a8260e87fd11a6ea17c156703d081b3f91d9bbe5fd6aeedc10`
    * `windows-agent-node.js.enc`：`91b9381d19b2e6a2db5cc0307167979b502731cb3fb50da684479e9ed35261aa`
    * `windows-js-pipeline.js.enc`：`6cf9f7b2aa456a0b438600588df869b38d8007e28f01fa96022f9d8059f120b0`
    * `detect_malware.py.enc`：`2812e0847d472cb8870c94f463331dbe53b84135132b9bf5f6d84c2382be628f`
    * `google-update-support.vsix`：`52886aab179f26421678ff23af1b0fabf0a17ffbb534369cdbbac8008cbed8e7`
    * `extension.js`：`d5e9288693aa745dc89368deac677e7ea1ec81e663283af30838cdae189b7a7e`
    * `run-update.sh`：`734699773e53d995f20d485eb61261033d9d00b4332b39ca26071bcd60cd352f`
    * `google-update-support-agent.zip`：`e1bf1b29e6fa3525d7f32f429290a88d6ea2890e61c06574b8ff6372aa5d0667`
    * `google-update-support-linux-amd64`：`a2b9a769df84d9d3a4694bb0252a2c6a5e5f5d1a85a04565362737092bbb3a86`
    * `google-update-support-darwin-amd64`：`bb10adac5b0124efedfe71102c1d5638135ec9e1cde8c8cb3353c5ed91bb9f81`
    * `google-update-support-darwin-arm64`：`339907b44f161f57ff30819f422c552382ff437b3ae437463b4222cfe86bd943`
    * `darwin-password-prompt`：`808e7154b7af2bc7a4b28d577297c55f77221c355191cbe00f9f1810b6d4a619`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造猎头笔试与开源代码评审邮件精准投递

* **行为序列与强迫交互**：
  1. 2026 年 4 月下旬至 5 月上旬，威胁簇 `UNK_DeadDrop` 注册大量仿冒公司域名并通过 Vercel 托管 AI 生成风格的未完成官网作为背书，使用如 `neila@ondofinance[.]tech`、`dalbir@empowerpharmacy[.]space`、`samalt@hr.onoplanoai[.]ink` 等攻击者受控邮箱，向目标企业开发者发送“Full-Stack Engineer”或“Agent Lead Developer”等高薪远程岗位招聘笔试邀请，诱骗其访问 GitHub/GitLab 恶意仓库完成“居家编程测试”。
  2. 2026 年 5 月中下旬，攻击者调整话术切换至三类高频细分场景：冒充 `Pulsynk`、`Trixauvex` 请求开发者对 AI 加密预测/交易平台项目进行开源代码评审（Code Review）并承诺视修复质量提供录用机会；要求金融与科技机构工程师使用 Foundry 测试 ERC-4626 金库不变性（`forge-4626-invariants`）或复现 Bybit（14.6 亿美元）、Wormhole（3.25 亿美元）、Radiant Capital（5000 万美元）高危漏洞归档（`rekt-db`）；以及招募开发支持 HTTP 402 多链微支付（EVM、Solana、Lightning）的 AI 智能体支付工具 `x402-kit`。
* **真实诱骗原话 / 界面文案**：

> **【冒充 Ondo Finance 招聘测试邮件原文（2026-04-20）】**
> * `"We're looking for a Full-Stack Software Engineer to join our Web team. You'll build the applications, APIs, and systems behind products like USDY, OUSG, and Ondo Global Markets across Ethereum, Solana, Arbitrum, Sui, and more."`（“我们正在寻找全栈软件工程师加入 Web 团队，负责构建 USDY、OUSG 及 Ondo Global Markets 在以太坊、Solana、Arbitrum、Sui 等链上的应用、API 与系统。”）
> * `"To move forward, please complete the test assignment below. Build a Tokenized Asset Dashboard using Next.js 15, TypeScript, and Tailwind CSS. The app must run in Docker. You'll build 5 pages: Dashboard, Asset Listing, Asset Detail, Mint/Redeem, and Bridge — using the mock data provided in the repo."`（“如需推进流程，请完成以下测试任务：使用 Next.js 15、TypeScript 与 Tailwind CSS 构建代币化资产仪表盘，应用需运行在 Docker 中，请使用仓库提供的模拟数据完成 5 个页面。”）
> * 按钮与步骤指引：`"View Test Assignment on GitHub"` / `"1. Fork the repository and build all 5 pages"`（“在 GitHub 查看测试任务 / 1. Fork 仓库并构建全部 5 个页面”）
>
> **【冒充 Empower Pharmacy 技术评估邮件原文（2026-04-24）】**
> * `"Thanks for the great conversation — we'd like to move you to the technical stage. You'll build a vertical slice of a Compounded Medication Order Tracker using .NET 8, Next.js/TypeScript, a small Node microservice, and Docker — with a HIPAA-aware lens."`（“感谢愉快的沟通——我们希望推进您进入技术评估阶段。您将使用 .NET 8、Next.js/TypeScript、小型 Node 微服务和 Docker 构建符合 HIPAA 规范的配药订单追踪系统纵向切片。”）
> * `"Getting started: 1. Download the repo 2. Read README.md -> ASSIGNMENT.md -> EVALUATION.md 3. Run docker compose up --build"` / 按钮：`"Open the assessment repository"`（“开始步骤：1. 下载仓库 2. 阅读 README.md -> ASSIGNMENT.md -> EVALUATION.md 3. 运行 docker compose up --build / 打开评估仓库”）
>
> **【冒充 OnePlan 招聘测试邮件原文】**
> * `"Hi there, OnePlan has an opening for a full-stack developer who is comfortable with C#, ASP.NET, and Azure. The product team is fully remote and works on portfolio management tools."`（“您好，OnePlan 现招聘熟悉 C#、ASP.NET 与 Azure 的全栈开发工程师，产品团队完全远程办公，负责投资组合管理工具开发。”）
> * `"Want to take a look at the assignment? https://github.com/locntod/onePlan-fullstack-assignment Push to a branch and create a pull request once you are finished. Not interested? Just reply and I will stop."`（“想查看考核任务吗？请访问上述 GitHub 链接，完成后推送至分支并提交 PR。如无意向只需回复告知，我不会再打扰。”）

![阶段 1 实景（报告原图）：Proofpoint 统计的 UNK_DeadDrop 目标行业分布与国家/地区分布环形图](../../../../assets/report_screenshots/p1_perm/www-proofpoint-com-b9f94f9650_40a8a1ad.png)

![阶段 1 实景（报告原图）：冒充 Ondo Finance、Empower Pharmacy 与 OnePlan 的招聘技术评估钓鱼邮件原文截图](../../../../assets/report_screenshots/p1_perm/www-proofpoint-com-b9f94f9650_ceedda63.png)

#### 阶段 2：诱导克隆仓库并在 IDE 中打开触发自动任务

* **行为序列与强迫交互**：
  1. 开发者依据邮件指示从 GitHub 或 GitLab 克隆含有完整工程结构（含真实 `npm`/`forge` 脚本与标准引用）的恶意仓库至本地，随后使用 `VS Code` 或 `Cursor` 打开该项目目录。
  2. 仓库隐藏目录 `.vscode/tasks.json` 中预设了 `runOptions.runOn: "folderOpen"` 自动任务规则，分别针对 macOS/Linux 指定执行 `/bin/bash vendor/run-update[.]sh`，针对 Windows 指定执行 `wscript[.]exe //B //Nologo vendor/run-update-hidden-launch.vbs`。
  3. **跨 IDE 交互差异**：在 `VS Code` 中打开未知仓库会先后触发“是否信任此文件夹作者”的工作区信任确认框以及自动任务运行二次确认框，受害者因评估代码需求点击“信任”后随即放行脚本；而在 `Cursor` 编辑器中打开同款仓库不会弹出任何信任提示弹窗，直接以零用户交互静默触发执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除邮件引导克隆打开外的新增诱骗话术。

#### 阶段 3：侧载恶意 `.vsix` 扩展持久化并绕过 macOS 隔离释放载荷

* **行为序列与强迫交互**：
  1. **macOS 与 Linux 分支**：`run-update.sh` 解码内嵌 Base64 载荷，向主机上所有已安装的编辑器（`Cursor`、`VS Code`、`VSCodium`）静默安装伪装成合法 Google 服务的恶意扩展 `google-update-support.vsix`。随后脚本自动匹配系统架构释放对应 Go 编译版 `Overlord` 远控二进制（macOS Apple Silicon 为 `google-update-support-darwin-arm64`，Intel 为 `google-update-support-darwin-amd64`），主动剥离 macOS `quarantine` 隔离属性，并以完全脱离当前进程树的方式拉起 `Overlord`，立即与 `23.137.105[.]75:5173` 建立持久化 WebSocket（WSS）C2 长连接。此后在 macOS/Linux 上每次重新打开 VS Code 或 Cursor，已安装的 `.vsix` 扩展均会激活自检并在后台拉起未运行的远控进程，实现持久驻留。
  2. **Windows 无文件特征驻留分支**：`run-update-hidden-launch.vbs` 无窗口调用 `run-update.cmd`，安装 `google-update-support.vsix`（在 Windows 上不承担重启持久化）并在暂存目录释放 3 个加密载荷，随后以环境变量 `ELECTRON_RUN_AS_NODE=1` 拉起编辑器自身作为纯 Node.js 运行时执行 `gus-node-bootstrap.js`（任务管理器中仅显示为合法进程 `Code.exe`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：首轮钱包扫荡与伪造系统密码对话框诱骗输入主机凭据

* **行为序列与强迫交互**：
  1. `Overlord` 在底层将窃密拆分为两个阶段：第一阶段先扫描并打包浏览器扩展存储、独立桌面加密钱包目录及浏览器配置为 ZIP 上传至 C2（Windows 端具体靶向 35 个钱包扩展 ID 如 MetaMask、Phantom、Rabby、Keplr 及 18 款独立桌面钱包如 Exodus、Electrum、Ledger Live、Monero、Solana CLI、Bitcoin，并遍历注册表枚举所有 Windows 用户配置）。
  2. 第一阶段上传完成后，`Overlord` 故意休眠等待 **5 分钟** 再进入第二阶段凭据诱骗，以降低用户警觉。
  3. **macOS 伪造系统认证框诱骗**：等待结束后，木马释放并运行内嵌的第二个 Mach-O 二进制 `darwin-password-prompt`，直接在桌面弹出高仿 macOS 原生系统认证对话框，诱导受害者输入当前登录密码与钥匙串授权凭据；Linux 端则调用桌面自带 GTK 工具 `Zenity` 弹出伪造凭据输入框；Windows 端优先通过 COM Elevation Moniker（`IElevator2`）静默提权，失败时则调用 `Start-Process -Verb RunAs` 弹出标准 Windows UAC 提权框。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原文指出，macOS 端的 `darwin-password-prompt` 二进制会弹出一个伪造的 macOS 系统对话框（fake system dialogue），向用户索取系统密码以访问系统钥匙串（prompting the user to enter their password / credentials to access the keychain）。（注：原文虽附有 Figure 13/14/15 弹窗截图引用，但当前本地档案库未抓取该三张图片文件。）

#### 阶段 5：提权转储全量钥匙串/浏览器凭据与反取证自清理

* **行为序列与强迫交互**：
  1. **macOS 提权收割**：父进程 `Overlord` 校验受害者输入的系统密码无误后，立即批量篡改 `Chrome`、`Brave`、`Edge`、`Opera`、`Vivaldi`、`Arc`、`Yandex` 与 `Chromium` 的 Keychain 访问控制列表（ACL）提取 Safe Storage 密钥；随后利用捕获的密码以 `root` 权限重新拉起后门自身，执行命令直接转储整个 `login` 钥匙串，将全部密码、Safe Storage 密钥与钥匙串数据打包为 ZIP 经持久化 WebSocket 传回 C2。
  2. **Linux 与 Windows 收割差异**：Linux 端通过 `python3` 调用 `secret-tool` 或 D-Bus `gi.repository.Secret` 查询 GNOME Keyring，并以捕获密码提权为 `root` 后再通过 `runuser` 冒充原用户会话导出 `e_p.txt` 压缩为 `_pa.zip` 上传；Windows 端下载嵌入式 `Python 3.12.8` 至浏览器安装目录（如 `Program Files\Google\Chrome\Application\python[.]exe`）绕过 Chrome App-Bound Encryption 路径校验，运行 `detect_malware.py` 通过 5 级级联文件读取策略（`shutil.copy2` → SQLite `backup()` → Win32 共享读 → Win32 备份语义 → 卷影副本 VSS）窃取 DPAPI/ABE 密码、Firefox `key4.db` 与 Cookie 并经 HTTP POST 上传后退出。
  3. **反取证清理**：在最初拉起后门时，`run-update.sh` 已派生一个脱离编辑器生命周期的后台子 shell，在延迟窗口期自动删除本地克隆仓库中的 `vendor/` 与 `.vscode/` 目录，抹除入侵痕迹，同时保留已安装进编辑器的 `.vsix` 扩展维持长期控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **IDE 工作区与扩展激活机制利用**：
  * `.vscode/tasks.json` 配置 `runOptions.runOn: "folderOpen"`，利用编辑器打开目录即触发执行：`Linux/macOS` 执行 `/bin/bash vendor/run-update[.]sh`，`Windows` 执行 `wscript[.]exe //B //Nologo vendor/run-update-hidden-launch.vbs`。
  * `google-update-support.vsix` 在 `package.json` 中伪装为合法 Google 服务更新组件，其中还残留历史遗留配置字段 `windowsActivationMode`（指向早期曾使用但当前已停用的 Go Windows 二进制 `google-update-support-windows-amd64.dat`/`.exe`，编译路径含 `Yuki/dionbenu2yuki`）。
* **Windows 无新落盘 PE 的加密运行时链路**：
  * 利用 Electron 文档化特性 `ELECTRON_RUN_AS_NODE=1` 将 `Code.exe` 直接转为 Node.js 解释器执行 `gus-node-bootstrap.js`。
  * 使用硬编码 AES-256-GCM 密钥 `4f7a8c3d2e1b5f9071a6b2c8d4e3f50a92b1c7d6e8f4a30b5c2d9e1f7a6b8c4d` 在内存中解密 `windows-js-pipeline.js.enc`、`windows-agent-node.js.enc` 与 `detect_malware.py.enc`。
* **Go Overlord 二进制自研扩展模块**：
  * 基于开源 `github[.]com/vxaboveground/Overlord` 改造，新增 `browserlogin`（Chrome/Firefox 凭据窃取）、`companywallet`（双阶段 ZIP 打包上传加密钱包）与 `cleanup`（工作区痕迹清除）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Don't Fear the Repo: UNK_DeadDrop Phishing Campaign Abusing VS Code .vsix Extensions to Deploy Overlord on macOS - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/dont-fear-repo-unkdeaddrop-phishing-campaign-targets-developers-steal)
