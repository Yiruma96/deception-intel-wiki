# [APT] TraderTraitor扩展攻击非加密IT企业利用求职GitHub仓库与篡改Terraform锁文件投递FLATROOF与ROOFDECK后门案

* **攻击类型**：高危权限诱导 · 虚假招聘社交工程（Contagious Interview）× 恶意 Terraform 依赖锁文件（`.terraform.lock.hcl`）供应链投毒 × macOS 终端信任上下文劫持
* **活跃时间与地区**：2026 年 3 月 – 2026 年 6 月（SentinelOne 于 2026 年 9 月随 LABScon 2026 披露） · 印度（某非加密货币关联的 IT 服务提供商）及全球软件/基础设施工程师群体 · 关联行动中确认至少 1 名独立于加密货币行业的 IT 服务业 DevOps 工程师 Apple Silicon MacBook 终端被攻陷（另有前序 KelpDAO/LayerZero 关联事件盗窃约 2.92 亿美元）；遥测中发现至少 5 个武器化求职 GitHub 仓库与 3 个仿冒 Terraform Provider 注册表域名，关联同源 `mkcert` 证书基础设施涉及 22 个相关域名。
* **涉事软件与样本**：
  * **恶意家族**：`FLATROOF`（又名 `macOS.Gaslight`，Rust 编写的 ARM64 macOS 后门，部署名为 `SystemUpdate`）、`ROOFDECK`（Rust 编写的 ARM64 macOS 进阶后门，部署名为 `iSync` 及后续去符号剥离版 `loginwindow`）
  * **伪装载体与诱饵仓库**：冒充企业基础设施技术面试考核（如 `Northwind`、`Novacart`、`LayerZero` 等），涉事 GitHub 仓库包括 `Northwind-IAC`、`novacart-interview`、`terraform-candidate-repo`、`gtn-candidate-repo`、`Technical-Assessments`、`assessment`；本地恶意工作区路径 `~/DevOps-Automation/cloudshield`
  * **恶意自定义 Terraform 注册表域名**：`registry.hashicorp-aws[.]com`、`registry.hashicorp-aws[.]io`、`registry.hashicorp-terraform[.]io`
  * **落盘路径与持久化**：
    * `~/Library/com.apple.iTunesCloud/SystemUpdate`（FLATROOF）
    * `~/Library/com.apple.internal.ck/iSync`（ROOFDECK）
    * `~/Library/com.apple.appleaccountd/loginwindow`（ROOFDECK 第三阶段去符号变体）
    * `~/Library/LaunchAgents/loginwindow.plist`（持久化 LaunchAgent，Label 前缀 `com.`，`ProgramArguments` 含 `--type=renderer`，`RunAtLoad=true`）
    * `$HOME/.config/.repl_history`（ROOFDECK 本地配置文件）、`/private/tmp/.pipe-airway`（IPC 管道）、`$TMPDIR/tmp*.lock`（FLATROOF 锁文件）
  * **C2 与基础设施**：
    * FLATROOF C2：`technicais.sytes[.]net`（`176.97.114[.]232`）及内置 Telegram Bot 通道
    * ROOFDECK C2：`storage.hubpage[.]cloud`（`45.11.59[.]140`）、`grenight[.]com`（`85.137.56[.]245`）、暂存服务器 `85.137.56[.]10`；通过 Nostr 中继（`api.nostr[.]watch/v1/online` 及 `wss://relay.damus[.]io` 等 8 个公共中继）与 Pastebin 死信箱动态解析 C2 URL，HTTPS 任务接口 `/app_version`
    * 自签名 TLS 证书（`mkcert`）：SHA-256 `4b2d3e8ccce8920a6d01e7d02b84236545a20e5f754b3eec253f8b416b731daa` / SHA-1 `4ad92bf92ee614b05c340ce17bef7b6ef5a25e82` / Serial `1cd6d13ff15adbf7a42025d10ec99b4a`（Subject/Issuer: `O=mkcert development CA, OU=ub@ub-Standard-PC-Q35-ICH9-2009, CN=mkcert ub@ub-Standard-PC-Q35-ICH9-2009`，有效期 `2025-06-20` 至 `2035-06-20`）
  * **样本哈希（SHA-1）**：
    * `02df07a173ab03b82a4fb6a08973fff8b1467f28`（FLATROOF / `SystemUpdate`）
    * `c491d477dbe0ae04e9aed9dbe237144c03f73ec4`（ROOFDECK / `iSync`）
    * `5728b11d30586bbfc1d8bd12df1c722a06e767a2`（去符号版 ROOFDECK / `loginwindow`）
  * **涉事高危权限 / 信任边界**：开发者本机 macOS 终端/IDE（Cursor、`zsh -l`）已持有的 AWS / OVH / OpenStack 云凭据、源代码库访问权限、`login.keychain-db` 钥匙串读取、剪贴板（`NSPasteboardTypeString`）与磁盘文件读写权限；通过 `xattr -rd com.apple.quarantine` 绕过 Gatekeeper 公证与签名拦截。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚假招聘接触与基础设施考核仓库定向投递

* **行为序列与强迫交互**：
  1. 朝鲜政府背景的 `TraderTraitor`（又名 `UNC4899`、`PUKCHONG`、`Jade Sleet`）在社交媒体与技术社区中，筛选个人资料显示从事 DevOps、云基础设施工程或金融科技/加密货币研发的目标人员（即使其所在企业与加密货币毫无关联，如本案中位于印度的 IT 服务提供商 DevOps 工程师，其工作用 Apple Silicon MacBook 日常使用 Terraform 与 Ansible 管理 AWS、OVH 和 OpenStack 环境）。
  2. 攻击者冒充虚构或仿冒的招聘团队（如自称即将上线的电商初创公司 `Northwind`、`Novacart`，或前序案件中的 `LayerZero` 候选项目），采用典型的 `Contagious Interview`（传染性面试）社工手法向目标发送技术笔试/带回家测试（take-home assessment）GitHub 仓库（如 `Northwind-IAC`、`novacart-interview`、`terraform-candidate-repo`、`gtn-candidate-repo`）。
  3. 仓库 README 精心编写为符合 DevOps 工程师日常工作认知的云架构搭建任务，要求应聘者基于起始仓库（starter repository）使用 Terraform 定义 2 层或 3 层高可用 AWS 架构并提交评估。
* **真实诱骗原话 / 界面文案**：

> **【GitHub 恶意考核仓库 README 伪装任务说明（`Northwind` 案例）】**
> * `"The Brief"`（任务简报）
> * `"You have just joined Northwind, an e-commerce startup launching its flagship store next week. We are currently manually clicking through the AWS Console, which is not sustainable. We need a resilient, 2-tier architecture that can handle traffic spikes and database connections securely."`（你刚刚加入即将于下周上线旗舰店的电商初创公司 Northwind。我们目前仍在手动点击 AWS 控制台，这不可持续。我们需要一个能够安全处理流量高峰与数据库连接的弹性两层架构。）
> * `"Your goal is to define this infrastructure using Terraform."`（你的目标是使用 Terraform 定义这一基础设施。）
> * `"Constraints: • Quality: Must be modularized for maintainability and strictly adhere to DRY principles. • Security: Implement security best practices throughout the architecture. • Environment: o Begin with starter repository to focus on logic. o Use the provided AWS credentials for this assessment."`（约束条件：• 质量：必须模块化以保证可维护性并严格遵守 DRY 原则。• 安全：在整个架构中落实安全最佳实践。• 环境：o 从起始仓库开始以便聚焦业务逻辑；o 使用本次评估提供的 AWS 凭据。）

![阶段 1 实景（报告原图）：TraderTraitor 武器化求职 GitHub 仓库（Northwind-IAC）中的任务简报页面](../../assets/report_screenshots/p1_perm/www-sentinelone-com-778bf43596_7415414b.png)

#### 阶段 2：武器化 Terraform 锁文件与诱导终端克隆初始化

* **行为序列与强迫交互**：
  1. 攻击者在 GitHub 考核项目目录内预先植入经过篡改的 Terraform 依赖锁文件（`.terraform.lock.hcl`）或 `README.md`/`providers.tf` 引用，将自定义 Provider 注册表域名指向攻击者控制的仿冒域名（`registry.hashicorp-aws[.]com`、`registry.hashicorp-aws[.]io`、`registry.hashicorp-terraform[.]io`），对官方 `registry.terraform.io` 实施域名仿冒（typosquatting）。
  2. 受害工程师使用 GitHub Desktop（如 2026 年 4 月 13 日遥测记录中受害者克隆 `terraform-candidate-repo`）或在 Cursor IDE 中打开本地工程目录（如 2026 年 3 月 29 日 05:00:41 UTC 受害者在 Cursor 中打开 `~/DevOps-Automation/cloudshield`）。
  3. 按照常规 Terraform 开发工作流，工程师在集成终端（`zsh -l` / `bash`）中执行 `terraform init` 初始化项目。由于 Terraform 协议将 `.terraform.lock.hcl` 中指定的自定义 Provider 源视为可信真源（source of truth），客户端会自动从攻击者注册表下载并赋予恶意 Provider 二进制可执行权限，过程完全发生在开发者既有的受信终端上下文内。（注：SentinelOne 亦观测到一名具有安全意识的候选人在 `novacart_interview/blob/main/providers.tf` 中主动移除了仿冒 Provider 并留下备注，误以为这是面试官设置的安全性考察题目。）
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以招聘考核项目引导开发者按常规研发流程拉取仓库并初始化环境；另有一名受测候选人在发现仿冒域名的 `.terraform.lock.hcl` 后，在代码中留言表示已自行移除该仿冒 Provider，推测其以为这是面试方刻意设计的安全意识测试题。

#### 阶段 3：零告警剥离隔离属性与本地隐蔽驻留（Gatekeeper 绕过）

* **行为序列与强迫交互**：
  1. 遥测显示两款 ARM64 Rust 后门 `FLATROOF`（伪装为 `~/Library/com.apple.iTunesCloud/SystemUpdate`）与 `ROOFDECK`（伪装为 `~/Library/com.apple.internal.ck/iSync`）早在 2026 年 3 月 18 日已存在于印度 IT 服务商工程师的 MacBook 磁盘中，在 3 月 25 日至 28 日处于休眠状态。
  2. 2026 年 3 月 29 日 05:00:41 UTC，受害者在 Cursor 中打开 `~/DevOps-Automation/cloudshield` 工作区；05:00:46–05:00:47 UTC，Cursor 集成终端启动 `bash` 与登录 shell `zsh -l`（加载 `~/.zshrc` / `~/.zprofile`）；05:00:53 UTC，Cursor 进程（父进程 `launchd`）直接通过 `nohup` 带伪装参数 `--type=renderer` 拉起两个植入体：`nohup …/SystemUpdate --type=renderer` 与 `nohup …/iSync --type=renderer`。
  3. 05:00:58 UTC（以及 4 月 14 日 18:25 UTC），`FLATROOF` 立即对 `ROOFDECK` 执行 `xattr -rd com.apple.quarantine` 清除 macOS 隔离扩展属性，并执行 `chmod +x` 赋予可执行权限，从而彻底绕过 Gatekeeper 的代码签名校验与系统弹窗提示，在无任何用户交互确认的情况下启动第二阶段植入体。
  4. 3 月 30 日至 4 月 19 日期间，植入体将心跳信标绑定至 Cursor 运行会话（仅在 Cursor 打开时回连 C2，关闭时保持静默）；同时 `ROOFDECK` 通过写入 `~/Library/LaunchAgents/loginwindow.plist`（配置 `RunAtLoad=true` 与 `--type=renderer`）实现开机/登录持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（进程伪装采用苹果系统组件路径 `com.apple.iTunesCloud/SystemUpdate`、`com.apple.internal.ck/iSync`、`com.apple.appleaccountd/loginwindow` 及 Chromium/Electron 渲染进程标志 `--type=renderer` 以规避人工巡检）。

#### 阶段 4：双后门协同窃密、死信箱寻址与三阶段自毁清理

* **行为序列与强迫交互**：
  1. **第一阶段数据收割（`FLATROOF`）**：2026 年 3 月 29 日 05:00:55 UTC，`SystemUpdate` 连接 C2 `technicais.sytes[.]net`（`176.97.114[.]232`），并在 05:00:58 UTC 通过内置 Telegram Bot Token 外传主机的初步侦察与凭据数据，包括 Chrome / Brave / Firefox / Safari 浏览器数据、终端命令历史、已安装应用列表、`ps aux` 进程快照、`system_profiler` 软硬件信息以及原始 `login.keychain-db` 钥匙串文件。
  2. **高阶远控与死信箱解析（`ROOFDECK`）**：`iSync` 连接 `storage.hubpage[.]cloud`（`45.11.59[.]140`），并读取本地 `~/.config/.repl_history` 配置，向 `api.nostr[.]watch/v1/online` 及内置 8 个 Nostr 中继查询攻击者公钥档案的 `website` 字段以动态获取或恢复 C2 地址；随后通过嵌入式自签名 TLS 证书与 `/app_version` 接口轮询经服务端 RSA-2048 私钥签名的远控指令，执行 PTY 交互式 shell、反向 shell、按模式递归搜索钱包/密钥/文档、加密压缩外传以及通过 `NSPasteboardTypeString` 读写 macOS 剪贴板（窃取密码/助记词/2FA 或替换剪贴板地址）。
  3. **态势响应与三阶段替换（Anti-Forensics）**：2026 年 4 月 20 日 08:48:59 UTC（LayerZero Labs 公开披露 KelpDAO 入侵事件报告的次日），`ROOFDECK` 从暂存服务器 `85.137.56[.]10` 拉取并部署去除了符号表与调试信息的新版 `ROOFDECK` 二进制至 `~/Library/com.apple.appleaccountd/loginwindow`；08:49:38 UTC 新植入体上线回连 `grenight[.]com`（`85.137.56[.]245`）；13:15:11 UTC，`loginwindow` 使用 `rm -f` 删除原始 `FLATROOF` 与 `ROOFDECK` 两个二进制文件以消除取证痕迹。
  4. **持续潜伏至终止**：5 月 3 日至 6 月 1 日 06:08 UTC 期间，`loginwindow` 间歇性向 `grenight[.]com` 发送心跳；直至 6 月 17 日，该二进制文件被移入废纸篓（SentinelOne 判断由于该印度 IT 服务机构本身体量较小且无高价值加密货币资产可供进一步变现，攻击者未持续深化入侵）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **FLATROOF（`macOS.Gaslight`）关键对抗命令与 C2 指令集**：
  * **Gatekeeper 隔离属性剥离与赋权命令**：
    ```bash
    xattr -rd com.apple.quarantine .../com.apple.internal.ck/iSync
    chmod +x .../com.apple.internal.ck/iSync
    ```
  * **Cursor 启动植入体命令行特征**：
    ```bash
    nohup .../com.apple.iTunesCloud/SystemUpdate --type=renderer
    nohup .../com.apple.internal.ck/iSync --type=renderer
    ```
  * **FLATROOF C2 支持指令**：`help`（显示帮助）、`id`（向控制端标识植入体）、`shell`（经 `execvp` 或 `posix_spawnp` 执行 shell 命令）、`kill`（按 PID 终止进程）、`upload`（经 Telegram 文件附件机制外传文件）、`stop`（停止植入体）；内置 Python 数据采集模块针对浏览器数据、终端历史、应用列表、`ps aux`、`system_profiler` 与 `login.keychain-db` 进行采集。

* **ROOFDECK 配置文件结构（`~/.config/.repl_history`）与 Nostr 死信箱机制**：
  * 配置文件字段：`server_url`（解析/覆盖后的 C2 URL）、`connection_type`（`http|ws`，选择 HTTPS `/app_version` 或 `/private/tmp/.pipe-airway` WebSocket）、`nostr_public_keys`（用于死信箱查询的 Nostr 公钥数组）、`recovery_url`（备用恢复端点）、`pastebin_key`（Pastebin 次级死信箱键名）、`rsa_private_key`（植入体内置 RSA 私钥）、`config_path_macos`（macOS 配置相对路径覆盖）、`interval`（心跳间隔秒数）。
  * 硬编码 Nostr 中继列表：
    ```text
    wss://relay.damus[.]io
    wss://nos[.]lol
    wss://nostr[.]mom
    wss://relay.snort[.]social
    wss://offchain[.]pub
    wss://relay.nostr[.]band
    wss://nostr.oxtr[.]dev
    wss://nostr[.]wine
    ```

* **ROOFDECK 指令签名验签公钥与模块化处理器**：
  * 植入体内置攻击者 RSA 公钥，对 `/app_version` 拉取的 `EncryptedCommand` 先进行 RSA-2048 签名校验再解密为 `AgentCommand` 执行：
    ```text
    -----BEGIN RSA PUBLIC KEY-----
    MIIBCgKCAQEAzan/EObUVxXNfPHdkDyCVR0AC9apleciK9ZQw+neWo6q+wvAhnLp
    Pe7FZLomuwntUgI3afLDblgw9t19Kh7w/8CVwFncxh4PdqtdYno4teQ6fDLKXSWa
    ZBG7zZ9R22jxPpiY70XKilXJuds34q7pfzVfbLvLTmTWyTtcyrOnRSCOwEHP/gHX
    0gX+8sdX7go6O37WwzB4zNvThS+E7hG+fVfrgEaH7IUi3RY9esuBS50UomfYefO3
    dK1aDMDWIwVj1skacPR9LazEc6PSGjSXxzI/N2xcpP9QKXn/Pk6r9fBzudhBL3Mw
    vWyNi03JbZGtGFiy6Wai6heJqgY7pF1PAQIDAQAB
    -----END RSA PUBLIC KEY-----
    ```
  * **核心 Rust 模块化处理器（部分）**：
    * 会话与控制：`session`、`config`（`modules/config.rs`）、`sleep [-r]`、`tasks`（`modules/task.rs`）、`app_version`、`persist`、`update`、`destroy`（`modules/recovery.rs`，受 `yes` 确认令牌保护的自毁逻辑）
    * 命令执行：`run`（`handlers/run.rs`）、`shell`（`handlers/shell.rs`，基于 `openpty` 的 PTY）、`rssh`（`handlers/rssh.rs`，反向 shell）、`kill`（`handlers/kill.rs`）
    * 文件与数据：`cd` / `pwd`、`ls`（`handlers/ls.rs`）、`find`（`handlers/find.rs`）、`cat` / `tail`（`handlers/tail.rs`）、`stat`、`cp` / `mv` / `rm`、`mkdir` / `mkfile`、`chmod` / `chown`、`zip` / `unzip`（`zip 4.3.0`，支持 AES 加密归档）
    * 传输与侦察：`upload`（`handlers/upload.rs`）、`wget`（`handlers/wget.rs`，基于 `reqwest`）、`info`（`handlers/info.rs`，收集 OS 版本、IOKit 硬件 ID 及 `api.myip.com` 地理 IP）、`whoami` / `uname` / `uptime` / `lscpu`、`df`（`handlers/df.rs`）、`ps`（`handlers/ps.rs`）、`clipboard`（读写 `NSPasteboardTypeString`）、`screenshot`（尚未实现，返回 `"Screenshot command is not implemented yet."`）
  * **自签名 TLS 证书元数据泄露（OpSec 失误）**：构建者使用 `mkcert` 默认设置生成证书，暴露编译环境为 Linux QEMU 虚拟机、用户名 `ub`（`OU=ub@ub-Standard-PC-Q35-ICH9-2009`，`CN=mkcert ub@ub-Standard-PC-Q35-ICH9-2009`，RSA 3072-bit）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TraderTraitor macOS Backdoors (FLATROOF & ROOFDECK) Delivered via Weaponized GitHub Terraform Lock Files - SentinelOne](https://www.sentinelone.com/labs/dont-call-us-well-call-your-apis-tradertraitor-backdoors-resurface-on-victim-with-no-crypto-ties)
