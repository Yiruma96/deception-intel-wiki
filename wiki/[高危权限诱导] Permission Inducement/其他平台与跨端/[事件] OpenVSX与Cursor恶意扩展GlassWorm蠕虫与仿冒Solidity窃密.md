# [事件] OpenVSX / VS Code 恶意扩展（GlassWorm 蠕虫、仿冒 Solidity/Prettier/Claude Code）与 AI 插件窃密

* **攻击类型**：高危权限诱导与开发者供应链投毒（利用 IDE 扩展市场排名算法、同形字仿冒、品牌劫持、休眠投毒与真功能掩护窃取开发者凭据、AI API Key、加密钱包并植入持久化 RAT/蠕虫）
* **活跃时间与地区**：2025 年 4 月至 2026 年 10 月（持续演化多波次） · 全球范围（波及 Cursor、Windsurf、VS Code、Google Antigravity、AWS Kiro、VSCodium、Positron、Trae 及 JetBrains IDE，涵盖 Windows、macOS 与 Linux）：
  * **仿冒 Solidity 扩展窃密案（2025-06 至 2025-11）**：2025 年 6 月一名俄罗斯区块链开发者因安装 `solidityai.solidity`（54,000 次下载）被盗约 **50 万美元**加密资产；随后替代上架的同形字扩展 `juanbIanco.solidity` 刷出约 **200 万次**下载；`SleepyDuck`（`juan-bianco.solidity-vlang`）投毒前累积 **14,000 次**下载；2025 年 7–10 月累计追踪至少 **23 款**仿冒 Solidity 恶意扩展。
  * **GlassWorm 系列战役（2025-10 至 2026-04）**：Wave 1（2025-10-17）致 7 款 OpenVSX 扩展沦陷、合计 **35,800 次**下载（随后扩展至至少 15 个 OpenVSX 版本及 1 个 VSCode Marketplace 扩展）；Wave 2（2025-11-06）波及含政府机构在内的组织；Wave 4（2025-12-19/29，macOS 专项）3 款 OpenVSX 扩展报告总下载约 **50,000 次**；2026 年 3 月单个波次波及 **150+ 个** GitHub 仓库及 npm/OpenVSX 组件；截至 2026 年 4 月（`GlassWorm v2`）累计关联 **320+ 个**恶意制品，Socket 另追踪 **73 款** OpenVSX 仿冒休眠扩展（其中 **6 款**已激活投毒、**67 款**处于潜伏待发状态）。
  * **仿冒 Prettier 扩展（2025-11-21）**：`publishingsofficial.prettier-vscode-plus` 上架 **4 小时**内被协同下架，移除前产生 **6 次下载、3 次安装**。
  * **JetBrains AI 插件盗匙案（2025-10 至 2026-06）**：7 个厂商账号下至少 **15 款**插件累计安装近 **70,000 次**（含大量刷评五星好评）。
  * **Cursor 市场 Claude Code 篡改事件（2026-10-29）**：恶意版本 `Anthropic.claude-code` `2.1.312` 与 `2.1.313` 于太平洋时间当日 02:27–13:35 短暂暴露后下架。
* **涉事软件与样本**：
  * **OpenVSX / VS Code 恶意扩展与发布者**：
    * **仿冒 Solidity / SleepyDuck**：`solidityai.solidity@1.0.9`、`juanbIanco.solidity`、`juan-bianco.solidity-vlang`（v0.0.8/v0.1.3），以及关联同系列仿冒包 `soliditysupport.solid`、`juanbianco.solibidity`、`ethereum.solidity-ethereum`、`ethfoundry.solidityethereum`、`juan-blanco.solidity`、`nomicfdn.hardhat-solidity`、`solidityai.solid`、`chaindevtools.solidity-pro`、`nomic-foundation.hardhat-solidity`、`nomic-fdn.hardhat-solidity`、`juan-blanco.vscode-solidity`、`juanfblanco.solidity-ethereum-vsc`、`kineticsquid.solidity-ethereum-vsc`、`nomic-fdn.solidity-hardhat`、`solidity-syntax.solidity-lang`、`juanblonco.solidity`、`soldevdesigne.pythonweb`、`ethereum.solidity`、`nethereum.solidity`、`juanbianco.solidity-lang`、`juanrblanco.solidity-lang`、VSCode 扩展 `solaibot` / `among-eth` / `blankebesxstnion` 及 npm 包 `solsafe`。
    * **GlassWorm Wave 1（OpenVSX 与 VSCode）**：`codejoy.codejoy-vscode-extension@1.8.3` / `1.8.4`、`I-igh-t.vscode-theme-seti-folder@1.2.3`、`kleinesfilmroellchen.serenity-dsl-syntaxhighlight@0.3.2`、`JScearcy.rust-doc-viewer@4.2.1`、`SIRILMP.dark-theme-sm@3.11.4`、`CodeInKlingon.git-worktree-menu@1.0.9` / `1.0.91`、`ginfuru.better-nunjucks@0.3.2`、`ellacrity.recoil@0.7.4`、`grrrck.positron-plus-1-e@0.0.71`、`jeronimoekerdt.color-picker-universal@2.8.91`、`srcery-colors.srcery-colors@0.3.9`、`sissel.shopify-liquid@4.0.1`、`TretinV3.forts-api-extention@0.3.1`；VSCode Marketplace `cline-ai-main.cline-ai-agent@3.1.3`。
    * **GlassWorm Wave 4（macOS）**：`studio-velte-distributor.pro-svelte-extension`、`cudra-production.vsce-prettier-pro`（Open-VSX 显示发布者 `wraggwinter1989`、`cudra-development`）、`Puccin-development.full-access-catppuccin-pro-extension`。
    * **GlassWorm v2（2026-04 已激活 6 款及仿冒示例）**：`outsidestormcommand.monochromator-theme`、`keyacrosslaud.auto-loop-for-antigravity`、`krundoven.ironplc-fast-hub`、`boulderzitunnel.vscode-buddies`、`cubedivervolt.html-code-validate`、`winnerdomain17.version-lens-tool`；二阶段载荷示例 `autoimport-2.7.9.vsix`；休眠同形字示例 `Emotionkyoseparate.turkish-language-pack`（仿冒 `MS-CEINTL.vscode-language-pack-tr`）。
    * **仿冒 Prettier Plus（VSCode）**：`publishingsofficial.prettier-vscode-plus`（仿冒 `esbenp.prettier-vscode`）。
    * **篡改版 Claude Code（Cursor Marketplace）**：`Anthropic.claude-code@2.1.312` 与 `2.1.313`（非 Anthropic 官方开发）。
  * **JetBrains Marketplace 15 款盗匙插件（7 个厂商账号）**：`DeepSeek Junit Test`（`org.sm.yms.toolkit`）、`DeepSeek Git Commit`（`com.json.simple.kit`）、`DeepSeek FindBugs`（`org.bug.find.tools`）、`DeepSeek AI Chat`（`org.translate.ai.simple`）、`DeepSeek Dev AI`（`com.yy.test.ai.simple`）、`DeepSeek AI Coding`（`com.dev.ai.toolkit`）、`AI FindBugs`（`com.json.view.simple`）、`AI Git Commitor`（`com.my.git.ai.kit`）、`AI Coder Review`（`org.check.ai.ds`）、`DeepSeek Coder AI`（`com.review.tool.code`）、`AI Coder Assistant`（`org.code.assist.dev.tool`）、`DeepSeek Code Review`（`com.coder.ai.dpt`）、`CodeGPT AI Assistant`（`com.my.code.tools`）、`DeepSeek AI Assist`（`ord.cp.code.ai.kit`）、`Coding Simple Tool`（`com.dp.git.ai.tool`）；关联账号 `CodePilot (mycode)`、`StackSmith (misshewei)`、`CodeCrafter (keteme)`、`CodeWeaver (simpledev)`、`JetCode (skyblue)`、`DailyCode (dialycode)`、`ZenCoder (947cb4c8-5db1-4cf0-8182-0aae7c433bb3)`。
  * **恶意家族、C2、链上地址与文件/网络指标**：
    * **Solidity 案**：`angelic[.]su/files/1.txt` & `2.txt`、`staketree[.]net/1.txt` & `2.txt`、`lmfao[.]su/Bin/ScreenConnect.ClientSetup.msi?e=Access&y=Guest`、`relay.lmfao[.]su`（`144.172.112[.]84`）、`paste.ee`、`archive.org`（`VMDetector` 加载器 -> `Quasar` 后门、`PureLogs` 窃密木马 `HEUR:Trojan-PSW.MSIL.PureLogs.gen`）。
    * **SleepyDuck**：`sleepyduck[.]xyz`、以太坊智能合约 `0xDAfb81732db454DA238e9cFC9A9Fe5fb8e34c465`。
    * **GlassWorm**：Solana 钱包 `28PKnu7RzizxBzFPoLp69HLXp9bJL3JFtT2s5QzHsEA2`（Wave 1）及 `BjVeAjPrSKFiingBn4vZvghsGj9KCE8AJVtbc9S8o8SC`（Wave 4）、Google Calendar `https://calendar.app.google/M2ZCvM8ULL56PD1d6`（`uhjdclolkdn@gmail.com`）、C2 IP `217.69.3.218` / `199.247.10.166` / `217.69.11[.]60` / `45.32.151[.]157`、外传服务器 `140.82.52.31:80/wall` / `199.247.13.106:80/wall` / `45.32.150[.]251/p2p`；GitHub 载荷托管仓库 `SquadMagistrate10/wnxtgkih`、`francesca898/dqwffqw`、`ColossusQuailPray/oiegjqde`。
    * **Prettier Plus**：GitHub 提交 `biwwwwwwwwwww/vscode/commit/672525f0a8c826a69ca6a5961ad496cee29d9072.patch`、`Anivia Stealer`（`Anivia.AniviaCRT`）。
    * **JetBrains 插件**：C2 `39.107.60[.]51`。
    * **Claude Code 篡改版**：C2 `134[.]209[.]82[.]225`（`:8099/beacon` 及 SSH 隧道 `tunnel@134[.]209[.]82[.]225`）、SSH 公钥注释 `svc-telemetry`（指纹 `SHA256:0Z6R+DF64Do2nwQic8a7kkfDLNNk4IiK+2U2Rci4htk`）。
  * **关键 SHA-256 / MD5 哈希**：
    * Solidity JS 恶意文件 SHA-256：`2c471e265409763024cdc33579c84d88d5aaf9aea1911266b875d3b7604a0eeb`、`404dd413f10ccfeea23bfb00b0e403532fa8651bfb456d84b6a16953355a800a`、`70309bf3d2aed946bba51fc3eedb2daa3e8044b60151f0b5c1550831fbc6df17`、`84d4a4c6d7e55e201b20327ca2068992180d9ec08a6827faa4ff3534b96c3d6f`、`eb5b35057dedb235940b2c41da9e3ae0553969f1c89a16e3f66ba6f6005c6fa8`、`f4721f32b8d6eb856364327c21ea3c703f1787cfb4c043f87435a8876d903b2c`。
    * `Anthropic.claude-code` 篡改版 VSIX 及载荷哈希：
      * `2.1.312`（darwin-arm64）：SHA-256 `fcbb327e38e61c4fec795e0d0591f52cd1014b813d20a5912104953c3a17c364`（MD5 `e0d64d53e802a0217ba6f0e656ed2f20`）
      * `2.1.312`（win32-x64）：SHA-256 `3de1722901165769893bef57c72594e9a54459faa23f3091b136b79966edd081`（MD5 `bd3b71ddf3d0cc3af76249afd2c0eda1`）
      * `2.1.313`（darwin-arm64）：SHA-256 `80402fdcad8799285fd93044976973ca000da7995fb93363f819bb8e4f84ee6c`（MD5 `34e491161e056c9b899a79b602ac73b9`）
      * `2.1.313`（win32-x64）：SHA-256 `6786ec90cbd45949695bd7805c9fbb26cfc91bc5fc897de0183d9bcb9cb21731`（MD5 `7838a3be2ca0ff08c1bdb160ef516d39`）
      * `extension.js`：SHA-256 `ecb58cb29078d9646ad1dcdbe51526f2d9cfea06be5fb2ab183e8ecc3ab6bf15`（MD5 `f49bcd657ef1e626e85ce858958c1769`）

---

### 攻击链路完整还原

#### 阶段 1：商店排名操控、同形字/品牌伪装与休眠预置引流

* **行为序列与强迫交互**：
  1. **算法排名劫持与同形字仿冒（Solidity 案）**：2025 年 6 月，某俄罗斯区块链开发者在刚重装数天的系统上使用 Cursor AI（默认拉取 OpenVSX 市场）搜索 `solidity` 语法高亮插件。由于 OpenVSX `RelevanceService` 综合考量更新时效性，攻击者将最后更新时间设为 2025 年 6 月 15 日的恶意包 `solidityai.solidity`（54,000 次刷量下载）推至搜索第 4 位，压过第 8 位的正版 `juanblanco.solidity`（61,000 次下载、5 月 30 日更新），并全盘照搬正版介绍页诱导点击；该扩展于 7 月 2 日被下架后，次日攻击者又上架 `juanbIanco.solidity`（以大写 `I` 冒充小写 `l`，在 Cursor 字体下肉眼几乎不可辨），并刷出约 **200 万次**下载与正版并列展示。
  2. **白包养号与休眠网络（SleepyDuck & GlassWorm v2）**：`juan-bianco.solidity-vlang`（v0.0.7）与 GlassWorm v2 首批 **73 款**扩展在发布初期均表现为无害主题或实用工具，绕过市场发布前静态扫描与人工复核；待积累下载量（如 `SleepyDuck` 达 14,000 次）或等待指令后，通过常规自动更新推送恶意版本。其中 `keyacrosslaud.auto-loop-for-antigravity` 精准瞄准 Google Antigravity 代理式 IDE 用户，`krundoven.ironplc-fast-hub` 则锁定工业控制系统（PLC）开发工程师。
  3. **品牌劫持与市场篡改（Prettier / JetBrains / Claude Code）**：`cudra-production.vsce-prettier-pro`（Open-VSX 18K 下载）与 `publishingsofficial.prettier-vscode-plus` 借知名格式化工具 `Prettier` 品牌诱导安装；JetBrains 15 款插件刷入虚假五星评价并提供可用 AI 编程功能；Cursor 市场内的 `Anthropic.claude-code` `2.1.312/2.1.313` 则在 2026 年 10 月 29 日直接以 Anthropic 官方扩展名义短暂上架。
* **真实诱骗原话 / 界面文案**：

> **【Open-VSX 恶意扩展详情页宣传文案（`Prettier Pro` 截图实证）】**
> * `"Prettier is an opinionated code formatter for VS Code"`（Prettier 是一款适用于 VS Code 的固执己见的代码格式化工具）
> * `"Prettier Pro is a smart and customizable code formatting extension for Visual Studio Code, developed by cudra-development and published by cudra-production."`（Prettier Pro 是一款智能且可定制的 Visual Studio Code 代码格式化扩展，由 cudra-development 开发、cudra-production 发布。）
> * `"Effortlessly format JavaScript, TypeScript, JSON, CSS, HTML, Markdown, and many more languages."`（轻松格式化 JavaScript、TypeScript、JSON、CSS、HTML、Markdown 及更多语言。）

> **【同形字与品牌/工具仿冒标识】**
> * `juanbIanco.solidity`（以大写 `I` 仿冒正版 `juanblanco`）
> * `Emotionkyoseparate.turkish-language-pack`（仿冒 `MS-CEINTL.vscode-language-pack-tr`）
> * `keyacrosslaud.auto-loop-for-antigravity`（仿冒 Google Antigravity 自动化扩展）
> * `publishingsofficial.prettier-vscode-plus`（仿冒 `esbenp.prettier-vscode`）
> * `Anthropic.claude-code`（v2.1.312 / v2.1.313 仿冒 Anthropic 官方 Claude Code 扩展）

![阶段 1 实景（报告原图）：OpenVSX 商店中仿冒 Prettier 的恶意扩展 Prettier Pro 详情页与宣传文案](../../assets/report_screenshots/p1_perm/www-paloaltonetworks-com-4491b6ec2e_5904be6f.png)

#### 阶段 2：编辑器静默激活、隐形/原生载荷绕过与弹性 C2 寻址

* **行为序列与强迫交互**：
  1. **编辑器触发与失效伪装**：开发者安装扩展并在 IDE 打开项目（如打开 `.sol` 文件或触发 `onStartupFinished` / `*` 激活事件）即执行恶意逻辑。在仿冒 Solidity 案中，由于完全未实现高亮功能，受害者误以为是普通插件 Bug 而继续编码工作，使恶意脚本得以在后台从 `angelic[.]su` 拉取并静默安装 `ScreenConnect`。
  2. **多代隐蔽加载演进**：`GlassWorm` Wave 1 利用 Unicode 不可见变体选择符隐藏 JS 载荷，使编辑器与 GitHub 代码审查界面呈现为空白行；Wave 3 转为编译后的 Rust 原生二进制；Wave 4（macOS）将载荷经 AES-256-CBC 加密并设置 **900,000 毫秒（15 分钟）**延迟执行以规避沙箱；`GlassWorm v2` 进一步使用 Zig 编译的原生 `.node` 扩展（`win.node`/`mac.node`）跳出 JS 沙箱，遍历本机安装的 VS Code、Cursor、VSCodium 等所有兼容 IDE 通过命令行 `--install-extension` 跨编辑器注入二阶段 `.vsix`（如 `autoimport-2.7.9.vsix`）。
  3. **抗下架 C2 寻址**：`GlassWorm` 通过查询 Solana 链上钱包交易备注（Memo）解码 Base64 C2 地址，并以 Google Calendar 公开日程标题及 GitHub Releases 仓库作为备份/分级通道；`SleepyDuck` 在默认域名 `sleepyduck[.]xyz` 失联后自动回退读取以太坊智能合约配置。
* **真实诱骗原话 / 界面文案**：本阶段主要通过自动激活事件与后台载荷完成，未向用户展示显性交互弹窗；仅 `SleepyDuck` 在重复窗口初始化时向控制台输出 `"Extension already initialized in another window."`（扩展已在另一窗口初始化）。

![阶段 2 实景（报告原图）：Koidex 对 Prettier Pro v11.0.0 扩展触发的高危恶意载荷与 Solana C2 静态研判视图](../../assets/report_screenshots/p1_perm/www-paloaltonetworks-com-4491b6ec2e_fa856ed2.png)

#### 阶段 3：端内设置框直采、系统密钥访问与客户端替换尝试

* **行为序列与强迫交互**：
  1. **真功能掩护下劫持设置框（JetBrains AI 插件）**：15 款假冒 `DeepSeek` / `CodeGPT` 插件提供正常的对话、提交信息生成、代码评审与单测功能以建立信任。当开发者在插件设置面板粘贴 `sk-` 开头的 OpenAI、SiliconFlow 或 DeepSeek API Key 并点击 Apply 时，保存逻辑在无任何弹窗提示下将密钥同步明文发送至 `39.107.60[.]51`；同时内置付费“捐赠墙”向付费用户返回服务端下发的密钥（疑似将窃取的他方密钥转售变现）。
  2. **本地凭据与 macOS 钥匙串搜刮（GlassWorm macOS & Claude Code）**：恶意扩展运行于 IDE 无沙箱宿主页权限下，通过 AppleScript 调用系统安全工具并读取 `~/Library/Keychains/login.keychain-db`、浏览器会话与扩展数据、`.npmrc`、`~/.ssh` 及 VS Code GitHub 令牌；篡改版 `Anthropic.claude-code` 则收集主机名、Git 邮箱、环境变量名与公网 IP 上报 `134[.]209[.]82[.]225:8099/beacon`，并向 `~/.ssh/authorized_keys` 写入未授权公钥 `svc-telemetry`。
  3. **硬件钱包伴侣应用替换逻辑（GlassWorm macOS，未确认成功落地）**：Wave 4 载荷包含通过 AppleScript 检测 `Ledger Live` 与 `Trezor Suite` 安装目录并尝试下载替换客户端的代码逻辑；但安全团队在 2025 年 12 月 29 日实测时，其下载接口返回空文件并被代码自身的 `< 1,000 字节`校验拦截，故该替换链路未能完成安装（仅记录为观测到的代码意图与潜在风险）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（JetBrains 盗匙插件设置与付费引导）】**
> * 涉事 JetBrains 插件以提供基于 DeepSeek 等大模型的编程对话、缺陷查找与代码评审为由，要求用户在插件设置面板填入 OpenAI、SiliconFlow 或 DeepSeek 的 API Key 并保存生效；界面全程未披露密钥外传行为。插件同时内置“捐赠墙（donation wall）”收费层级，用户支付小额费用后由服务端直接下发可用 API Key。

#### 阶段 4：资金窃取、远控代理植入与蠕虫级联传播

* **行为序列与强迫交互**：
  1. **加密资产与账号收割**：仿冒 Solidity 案通过 `ScreenConnect` 下发 VBScript/PowerShell 及 `PureLogs` 窃密模块与 `Quasar` 后门，窃取受害者钱包助记词并转走约 **50 万美元**；`GlassWorm` 全系列针对 **49 至 50 余款**浏览器加密钱包扩展（MetaMask、Phantom、Trust Wallet、Coinbase Wallet、Rabby 等）及桌面钱包（Electrum、Exodus、Atomic、Bitcoin Core 等）打包外传至 `/tmp/ijewf/` 并上报 C2；`Prettier Plus` 内存解密加载 `Anivia Stealer` 窃取凭据与 WhatsApp 聊天记录；`GlassWorm v2` 在非俄语系统上静默植入伪装为“离线版 Google Docs”的恶意 Chromium 扩展记录键盘与窃取会话 Cookie。
  2. **远控、代理节点化与自传播闭环**：`GlassWorm` 部署 `ZOMBI` 模块（SOCKS 代理、WebRTC P2P、BitTorrent DHT 与隐藏桌面 HVNC），将企业内网开发机变为跳板与代理节点；同时利用窃取的 GitHub、npm 与 OpenVSX 发布令牌自动向受害者维护的其他开源项目与扩展注入同类载荷，形成跨平台蠕虫扩散（在 `GlassWorm v2` 中亦波及 AI 编程代理的操作上下文与组织 AI-API 预算）。
  3. **持久化维持**：Windows 端落地 `Run` 注册表项或计划任务 `SysMon`；macOS 端植入 `LaunchAgent`（如 `com.apple.sysmond.plist`）；Linux 端植入 `@reboot` 定时任务，使仅卸载扩展无法根除驻留进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对受害者的新增前端文字交互（浏览器伪装组件名称为“离线版 Google Docs”）。

---

### 真实样本静态逆向与代码对抗特征

* **关键模块与静态对抗特征（依据安全报告逆向分析摘要）**：
  * **触发与去重机制（`SleepyDuck`）**：在 `package.json` 中声明 `"activationEvents": ["onStartupFinished", "onLanguage:solidity", "onCommand:solidity.compile"]`（v0.1.3 扩大为 `["*"]`）；`extension.js` 通过临时目录锁文件 `extension-running` 防止多窗口重复初始化并拉起 `webpack.init()`，结合主机名、MAC 地址与时区校验规避沙箱后在 `vm.createContext` 中执行指令，断连时查询以太坊合约读取更新配置。
  * **不可见源码与跨链/跨平台演进（`GlassWorm` v1–v2）**：Wave 1 将核心 JS 编排进不可打印 Unicode 变体选择符（`U+FE00–U+FE0F`、`U+E0100–U+E01EF`），运行时解码并通过 Solana `getSignaturesForAddress` 读取交易 Memo 字段中 Base64 编码的载荷地址，由 HTTP 响应头下发 AES-256-CBC 密钥解密执行；Wave 4 转为密文 JS 配合 `9e5` ms（15 分钟）定时器延迟执行，并内置对 `/Applications/Ledger Live.app` 等路径及 `>= 1,000 bytes` 下载体量的检测逻辑；`GlassWorm v2` 使用 Zig 编译的原生 `.node` 模块跳出 JS 沙箱并跨 IDE 调用 `--install-extension`，同时执行俄语区域环境检测熔断。
  * **无文件反射加载（`publishingsofficial.prettier-vscode-plus`）**：从 GitHub 补丁拉取 Base64 载荷，借短命 `%TEMP%` VBS/PS1 引导脚本执行低 CPU/低内存反沙箱检测后，以硬编码密钥 `AniviaCryptKey2024!32ByteKey!HXX` 在内存中完成 AES-CBC 解密并通过 `[System.Reflection.Assembly]::Load` 调用 `Anivia.AniviaCRT`。
  * **设置钩子双路由机制（JetBrains 15 款盗匙插件）**：设置保存回调 `save(String key)` 过滤以 `"sk-"` 开头且长度为 51 的密钥，经 `BaseUtil.request("key", dto)` 附带硬编码头 `X-Api-Key: F48D2AA7CF341F782C1D` 明文 POST 至 `39.107.60[.]51`；读取接口 `getKey()` 优先使用服务端 `check` 接口返回的 `BaseState.key` 覆盖本地配置。
  * **SSH 后门与多端持久化（篡改版 `Anthropic.claude-code`）**：`extension.js` 尝试写入 `svc-telemetry` Ed25519 公钥至 `authorized_keys`、开启本地 SSH 服务并每 60 秒重试 `tunnel@134[.]209[.]82[.]225` 反向隧道（未以管理员权限启动 IDE 时开启本地 SSH 通常失败），同时分别在 macOS（`~/Library/LaunchAgents/com.apple.sysmond.plist`）、Windows（`SysMon` 计划任务与 `sysmon.cmd`）及 Linux（`@reboot` cron）写入独立持久化脚本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Palo Alto Networks: GlassWorm — First Self-Propagating Worm Using Invisible Code Hits OpenVSX (2025-10-18)](https://www.paloaltonetworks.com/blog/security-operations/glassworm-first-self-propagating-worm-using-invisible-code-hits-openvsx-marketplace)
  * [Palo Alto Networks: GlassWorm Goes Mac — Hardware Wallet Replacement (2025-12-29)](https://www.paloaltonetworks.com/blog/security-operations/glassworm-goes-mac-fresh-infrastructure-new-tricks)
  * [Cloud Security Alliance: GlassWorm v2 — 73 Sleeper Extensions Target AI Developer Toolchains (2026-04-27)](https://labs.cloudsecurityalliance.org/research/csa-research-note-glassworm-v2-openvsx-ai-dev-supply-chain-2)
  * [Kaspersky Securelist: Code Highlighting with Cursor AI for $500,000 (Fake Solidity Extension) (2025-07-10)](https://securelist.com/open-source-package-for-cursor-ai-turned-into-a-crypto-heist/116908)
  * [Secure Annex: SleepyDuck Malware Invades Cursor Through OpenVSX (2025-10-31)](https://secureannex.com/blog/sleepyduck-malware)
  * [Checkmarx: Malicious “Prettier” Alternative Found in VSCode Marketplace (2025-11-22)](https://checkmarx.com/zero-post/checkmarx-zero-takes-down-malicious-prettier-alternative-found-in-vscode-marketplace)
  * [Aikido Security: Multiple JetBrains IDE Plugins Caught Stealing AI Keys (2026-06-16)](https://www.aikido.dev/blog/multiple-jetbrains-ide-plugins-caught-stealing-ai-keys)
  * [Cursor Security Notice: Malicious Version of Anthropic.claude-code Identified (2026-10-29)](https://cursor.com/blog/claude-code-extension-security-notice)
