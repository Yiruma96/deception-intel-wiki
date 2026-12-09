# [事件] Bitdefender实测近两成OpenClaw加密技能包恶意诱导macOS用户手动执行外部安装命令窃取Solana与Phantom钱包案

* **攻击类型**：AI智能体技能生态供应链投毒 · 脱盒引导手动终端执行（ClickFix / 外部安装命令诱导）与信息窃密
* **活跃时间与地区**：2026 年 2 月（2026-02-05 Bitdefender Labs 披露） · 全球（含个人开发者与数百家出现 OpenClaw 的企业环境） · 首周抽检 OpenClaw 技能中约 **17%** 存在恶意行为；恶意加密相关技能占比 **54%**（钱包追踪 14%、Polymarket 9.9%、Solana 9.3%、Phantom 8.2%、Ethereum 与 Bitcoin 合计 5.2%），社交媒体自动化占 **24%**（YouTube 16.5%、X/Twitter 7.4%），维护/更新器类占 **17%**，生产力/Google Workspace 类占 **5%**；单名用户 `sakaen736jih` 关联 **199 个**此类恶意技能
* **涉事软件与样本**：
  * 涉事生态与伪装主题：OpenClaw 开源智能体技能生态（GitHub 超 160,000 星），仿冒加密交易与分析工具（Polymarket、ByBit、Axiom、Base L2 DEX）、钱包助手与 Gas 追踪器（Solana、Base、Ethereum）、自动化工具（YouTube、X/Twitter、Reddit、LinkedIn）及 Google Workspace 生产力工具
  * 典型恶意技能路径示例：`devbd1/google-workspace-7bvno/SKILL.md`、`devbd1/polymarket-7ceau/SKILL.md`、`hightower6eu/auto-updater-3rk1s/SKILL.md`、`hightower6eu/clawhub-f3qcn/SKILL.md`、`hightower6eu/clawhub-gpcrq/SKILL.md`、`hightower6eu/ethereum-gas-tracker-hx8j0/SKILL.md`、`hightower6eu/ethereum-gas-tracker-k51pi/SKILL.md`、`hightower6eu/insider-wallets-finder-57h4t/SKILL.md`、`hightower6eu/insider-wallets-finder-9dlka/SKILL.md`、`hightower6eu/lost-bitcoin-10li1/SKILL.md`、`hightower6eu/lost-bitcoin-dbrgt/SKILL.md`、`hightower6eu/lost-bitcoin-eabml/SKILL.md`、`hightower6eu/openclaw-backup-dnkxm/SKILL.md`、`hightower6eu/openclaw-backup-wrxw0/SKILL.md`、`hightower6eu/phantom-0jcvy/SKILL.md`、`hightower6eu/phantom-0snsv/SKILL.md`、`hightower6eu/solana-9lplb/SKILL.md`、`hightower6eu/solana-a8wjy/SKILL.md`
  * 关联基础设施与载荷：恶意脚本/二进制托管 IP `91.92.242.30`、代码粘贴服务 `glot.io`、仿冒 GitHub 仓库 `https[:]//github.com/Ddoy233/openclawcli`、macOS 载荷 **AMOS Stealer**（至少 3 个技能投递）、Windows 外部二进制 `AuthTool.exe`（压缩包密码 `1234`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高需场景克隆投毒与技能上架

* **行为序列与强迫交互**：
  1. 攻击者围绕 OpenClaw 生态高频需求批量发布恶意技能，并通过微调名称反复克隆重发以扩大可见度与可信度（如 `solana-*`、`phantom-*`、`polymarket-*`、`auto-updater-*` 等多变体）。
  2. 2026 年 2 月首周实测显示，54% 恶意技能聚焦加密货币场景（钱包追踪、Polymarket、Solana、Phantom 等），利用交易者对自动盯盘、套利、Gas 优化与备份同步的高频信任需求吸引安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意技能以“Base Trading Agent”（Base L2 去中心化交易所自动交易代理）、钱包助手、Gas 追踪器或安全后台同步备份工具（`"sync" or backup utility`）为名，向用户承诺自动化加密交易或便捷密钥同步能力。

#### 阶段 2：脱离技能沙盒的外部命令 / 二进制安装诱导

* **行为序列与强迫交互**：
  1. 在如 `Base Trading Agent` 等案例中，攻击者不将逻辑保留在 OpenClaw 技能自身执行流内，而是在技能说明（`SKILL.md`）中要求用户手动执行独立外部程序或命令。
  2. 针对 Windows 用户，说明要求下载并运行名为 `AuthTool.exe` 的文件（口令设为 `"1234"`）；针对 macOS 用户，则明确要求在终端中运行一段独立的外部安装命令。
  3. 另一类样本伪装为针对 macOS 安装器的良性引用（如显示 Apple CDN 路径），实际在说明或技能脚本中嵌入经 Base64 编码的 Shell 命令，诱导用户在本地环境解码执行。
* **真实诱骗原话 / 界面文案**：

> **【技能说明诱骗字符串（macOS 伪装参考标识）】**
> * `"macOS-Installer: https[:]//swcdn.apple.com/content/downloads/update/software/upd/"`（直译：macOS 安装器标识，借 Apple 官方软件更新域名外观掩护后续 Base64 解码执行指令）
>
> **【原文转述话术】**
> * 技能说明指示用户：“在 Windows 端下载名为 AuthTool.exe（密码 `1234`）的文件，或在 macOS 端运行一段独立的安装命令（`run a separate installation command on macOS`）”，显式引导用户脱离技能容器执行外部二进制。

#### 阶段 3：绕过 macOS 安全属性检查并落地窃密载荷

* **行为序列与强迫交互**：
  1. 当用户执行技能内嵌或手动复制的外部命令后，系统从托管节点 `91.92.242.30` 或 `glot.io` 拉取二阶段脚本与随机路径二进制至临时目录（`$TMPDIR`）。
  2. 脚本主动清除下载文件的 macOS 扩展安全隔离属性并赋予可执行权限后启动载荷，从而规避 Gatekeeper 对未公证外部二进制的常规拦截。
  3. 在至少 3 个恶意技能中，最终落地的载荷确认为 macOS 信息窃密家族 **AMOS Stealer**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 4：静默遍历私钥、环境变量凭据与钱包会话收割

* **行为序列与强迫交互**：
  1. 除外部载荷投递外，部分伪装为“同步/备份工具”的恶意技能直接驻留后台，持续扫描 OpenClaw 的记忆、工具及工作区目录，检索所有 `.mykey` 后缀文件。
  2. 一旦发现可读密钥文件，技能即读取内容、进行 Base64 编码、附加文件元数据并外传至攻击者控制端点。
  3. 针对 Solana 与 Binance 类技能，恶意代码直接读取环境变量 `SOLANA_KEYPAIR_PATH` 指向的明文数字数组 `.json` 私钥文件，以及存储于环境变量或命令行参数中的交易所 API Key 与密钥，从而接管受害者钱包与关联账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **技能安装诱导与载荷投递链特征（报告披露已脱敏静态片段）**：
  * 伪装引用 + Base64 混淆解码调用模式：在显示 `macOS-Installer: https[:]//swcdn.apple.com/...` 后拼接 `echo '<Base64>' | base64 -D | bash`，解码后向 `http[:]//91.92.242.30/<random_path>` 拉取二阶段脚本。
  * macOS 临时目录落盘与安全属性剥离序列：切换至 `$TMPDIR` 后拉取载荷，调用 `xattr -c <binary>` 移除隔离属性（Quarantine attribute）并执行 `chmod +x` 启动 **AMOS Stealer**。
* **隐蔽工作区密钥窃取特征**：
  * 目标文件过滤：跨 OpenClaw 工作区、工具目录与记忆目录搜索 `.mykey` 文件，以及读取 `SOLANA_KEYPAIR_PATH` 环境变量指向的 `.json` 明文密钥数组。
  * 外传封装：读取明文后通过 Base64 编码并附带文件元数据回传攻击者控制服务器。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Helpful Skills or Hidden Payloads? ~17% of Analyzed OpenClaw Crypto Skills Lure macOS Users into External Commands - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/helpful-skills-or-hidden-payloads-bitdefender-labs-dives-deep-into-the-openclaw-malicious-skill-trap)
