# [事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密

* **攻击类型**：ClickFix 命令诱导与假破解软件投毒 · 诱导 macOS Terminal 粘贴执行绕过 Gatekeeper 窃密
* **活跃时间与地区**：2024-04（Telegram 商业化售卖起点）→ 2025-09（Trend Micro 披露 `Water Daruanak` 行动；2025-09-08 MalwareBazaar 捕获仿 GitHub 暗黑页实样）→ 2026-07-31 至 2026-08-05（Unit 42 实验环境捕获最新 `macOS toolkit` 变体，2026-09-16 披露） · 波及全球 macOS 个人、开发者与企业用户；公开报告未披露累计感染量与涉案金额
* **涉事软件与样本**：
  * **恶意家族与归属**：`Atomic macOS Stealer`（`AMOS` / `Trojan.MacOS.Amos.PFH` / `AmosStealer-ClickFix`；关联行动 `Water Daruanak`）
  * **仿冒品牌与软件诱饵**：`macOS toolkit`（仿 GitHub Octocat 徽标与 `Verified` 徽章）、`CleanMyMac` 等破解软件（仿冒站 `haxmac[.]cc`）、`GitHub` 暗黑风格下载页（`Verified Publisher`）
  * **涉诈与投递基础（已去活）**：Unit 42 观测诱导页 `getmacouscloud[.]com`、载荷与指标接口 `ferncore13[.]com`（`/curl/608e70d1338612686917ee5cd300ff7ed8e318dfd787a50257f92142e99bd688`、`/2kqYRM0DCrnyJgoS4gVLl_FHJRRdTUhGCbjyuYwpZ6c/m1/update`）、`grove-89[.]com/api/metrics/run?event=pasted`、C2 IP `161.35.146[.]120` 与 `188.166.78[.]138`；Trend Micro 观测中间跳转域 `*.cfd`（如 `im9ov070725iqu[.]cfd` 等 6 个）、着陆页轮转域 `ekochist[.]com` / `misshon[.]com` / `toutentris[.]com`、脚本域 `goatramz[.]com/get4/install.sh` / `letrucvert[.]com/get8/install.sh`、C2 `sivvino[.]com/contact` 与 `45.94.47[.]143/contact`；本地实样 `0cc15a50` 指向 `bonoud[.]com/get1/install[.]sh` 与 `eetrailer[.]com/get[.]php?call=gitzap` / `gitzap_s`
  * **落盘与持久化路径**：`/tmp/helper`、`/tmp/starter`、`/tmp/update`、`/tmp/out.zip`、`~/Library/Application Support/.com.apple.accountsd/AccountsHelper`（及 `.service`）、`~/Library/Application Support/.com.apple.metadata.mds/mdworker_shared`（及 `.mdworker`）、`/Users/{user}/.agent`、`.helper`、`.pass`、`/Library/LaunchDaemons/com.finder.helper.plist`
  * **目标敏感权限**：控制 `Finder`、访问 `Desktop`（桌面）与 `Documents`（文稿）目录、控制 `Notes`（备忘录）应用
  * **SHA-256 哈希**：初始 Zsh 脚本 `71781ad8adefb499aee9bcbe1a166e69ccc37a47066682f617d65c76d8cde88c`（`1,991` B）；解压后 Zsh 载荷 `7ea6ff8b12c59aaae1ab6f4f5a57045dad5a8127954f3ffd3d1c154d40d7ca3a`（`1,213` B）；`/tmp/helper` `a598fcdcd49247312861ff90c16cb4a5d49fede6072e30e7416dd276668fa2a9`（`330,768` B）；`AccountsHelper` `6bfcdb4920383375b7e519918df7eb4db751b974b5571a15ce66b82478012620`（`438,576` B）；`mdworker_shared` `4504006d1911057be42435d4625f03d83c4d0b7b6898d14beb9cdeba6cf667b9`（`568,368` B）；本地落地网页实样 `0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7`（`9,418` B）
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/AmosStealer-ClickFix_0cc15a5078a1_0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/AmosStealer-ClickFix_0cc15a5078a17228.htm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告与假破解软件站引流定向分发

* **行为序列与强迫交互**：
  1. 攻击者通过恶意广告（Malvertising）、SEO 投毒或仿冒破解站（如 `haxmac[.]cc` 假冒提供 `CleanMyMac` 破解版）以及高仿 GitHub 暗黑风格的开发者下载页面吸引 macOS 用户访问。
  2. 用户点击 `"Download Now"` 后，先经临时中转页（如 `*.cfd` 域名）检测客户端操作系统；识别为 macOS 后，自动重定向至每次访问都会轮换域名的 AMOS 安装引导页（如 `ekochist[.]com`、`misshon[.]com`、`toutentris[.]com` 或 `getmacouscloud[.]com`）。
* **真实诱骗原话 / 界面文案**：

> **【假破解站点与高仿 GitHub 下载页文案】**
> * `"Download Now"`（英语，破解站按钮：“立即下载”）
> * `"Download for macOS — DMG or via bash"` / `"Download for macOS"` / `"Verified Publisher"`（英语，高仿 GitHub 页面标题、主标题与伪造认证徽章：“macOS 下载 — DMG 或通过 bash” / “已验证发布者”）
> * `"© 2025 GitHub, Inc."`（英语，页脚版权伪装文本）

#### 阶段 2：诱导打开终端复制粘贴命令绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 由于 macOS Sequoia（15.5/15.6）的 Gatekeeper 会直接拦截未签名/未公证的 `.dmg` 安装包（如 `Installer_v.2.13.dmg`），攻击者在引导页将重心转向“单行终端命令”或提供 `DMG + Bash` 双轨安装选项。
  2. 页面假借 `"macOS toolkit"` 快速部署或“高级用户单命令安装”名义，引导受害者通过 Spotlight 打开 `Terminal`，点击 `Copy` 按钮复制经 Base64 遮蔽的远程拉取指令并粘贴回车执行；本地实样 `0cc15a50` 还会内置演示视频（`/media/terminal.mp4`、`/media/dmg.mp4`）强化引导。
* **真实诱骗原话 / 界面文案**：

> **【Unit 42 实测 `getmacouscloud[.]com` 假工具箱终端引导文案】**
> * `"macOS toolkit"` / `"Verified"`（英语，顶部仿 GitHub 徽标与伪认证标签：“macOS 工具箱” / “已验证”）
> * `"Quick setup"` / `"Single command — paste into Terminal"` / `"Copy"`（英语：“快速设置” / “单条命令——粘贴到终端” / “复制”）
> * `"System requirements"` -> `"macOS 11.0+ (Big Sur or newer)"` / `"Apple Silicon · Intel-based Macs"`（英语：“系统要求：macOS 11.0+（Big Sur 或更新版本）/ Apple Silicon · Intel 架构 Mac”）
> * `"Terminal guide"` -> `"Launch Terminal"` -> `"1. Press Command (⌘) + Space → Spotlight"` / `"2. Type \"Terminal\" → press Return"`（英语：“终端指南——启动终端：1. 按 Command (⌘) + Space → 聚焦搜索；2. 输入 ‘Terminal’ → 按回车”）
> * `"Installation"` -> `"1. Copy the command from the field above"` / `"2. Paste into Terminal → press Return"` / `"3. Enter password if prompted"`（英语：“安装：1. 复制上方输入框中的命令；2. 粘贴到终端 → 按回车；3. 如弹出提示请输入密码”）
>
> **【Trend Micro 与本地实样 `0cc15a50` 双轨诱导文案】**
> * `"Download for MacOS"`（英语，DMG 方式按钮：“下载 macOS 版”）
> * `"Terminal installation"` / `"Advanced users can perform installation with a single terminal command."` / `"✓ Copied"`（英语：“终端安装” / “高级用户可通过单条终端命令完成安装。” / “✓ 已复制”）
> * `"Installation via Terminal command"` -> `"1. Copy the installation command above."` / `"2. Open the terminal on your device and paste the command, then press the \"Return\" button."` / `"3. Enter your device password and confirm the installation."`（英语：“通过终端命令安装：1. 复制上方安装命令。2. 在设备上打开终端并粘贴命令，然后按 Return 键。3. 输入您的设备密码并确认安装。”）

![阶段 2 实景（报告原图）：getmacouscloud.com 仿 GitHub macOS toolkit 网页诱导复制命令并按步骤打开 Terminal 粘贴执行](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--d854f2bf8d_bcc38e5d.png)

#### 阶段 3：载荷解码落盘持久化并弹窗套取系统密码与 TCC 授权

* **行为序列与强迫交互**：
  1. 受害者在 Terminal 执行粘贴指令后，系统绕过浏览器下载隔离标志并由外部 URL（如 `ferncore13[.]com` 或 `goatramz[.]com`）拉取初始 Zsh 脚本；脚本内嵌经 Base64 与 GZIP 压缩的二阶段载荷，解码释放通用 Mach-O 安装器 `/tmp/helper` 与 `/tmp/starter`，或通过 `osascript` 执行 AppleScript `/tmp/update` 并部署 `LaunchDaemons` 持久化项（`com.finder.helper.plist` 循环拉起 `.agent`）。
  2. 执行过程中终端窗口自动隐藏或关闭，随后强制弹出仿“系统设置（System Preferences）”密码框，若不输入正确管理员口令则无法关闭；套取口令并写入 `.pass` 后，Terminal 进程连续触发 macOS 隐私弹窗请求控制 `Finder`、访问 `Desktop` / `Documents` 目录及控制 `Notes` 应用权限，诱导用户点击“允许（Allow）”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 引导页面预先提示用户“如弹出提示请输入密码（Enter password if prompted）”以完成安装确认；脚本运行后弹出伪装的“系统设置”密码框强制要求输入登录密码方能继续，随后提示点击“允许（Allow）”授权 Terminal 控制 Finder 与访问个人目录。

![阶段 3 实景（报告原图）：初始 Zsh 载荷中嵌套的 Base64 与 GZIP 压缩载荷解码结构](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--d854f2bf8d_3a0db657.png)

#### 阶段 4：全面收割钥匙串、浏览器凭据、加密钱包与云端配置

* **行为序列与强迫交互**：
  1. 持久化组件 `AccountsHelper` 与 `mdworker_shared`（或 `.helper`）在后台全面搜集系统档案、钥匙串（Keychain）、Chrome/Firefox/Edge/Opera/Brave/Chromium/Vivaldi/Safari 等浏览器凭据与 Cookie、`Binance` 和 `TonKeeper` 桌面加密钱包、Telegram 会话、OpenVPN 配置、Apple Notes、桌面/文稿/下载目录中的文档与密钥文件，以及 `AWS`、`Docker`、`FileZilla`、`GCloud` 配置与 `zsh_history`。
  2. 所有窃取数据暂存于 `/tmp` 随机子目录并打包压缩为 `/tmp/out.zip`，随后借助自带 `user`、`BuildID`、`cl`、`cn` 自定义请求头的 HTTP POST 请求分阶段上报至 C2 服务器（Unit 42 实测通信 URL 涵盖 `stage=boot`、`init_session`、`messengers`、`credentials`、`browsers`、`wallets`、`resolve_auth`、`local_data` 等 8 个阶段）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反 Gatekeeper 双轨投递与前后端轮转**：当 macOS Sequoia 严格拦截未公证 `.dmg` 后，攻击者通过轮转跳转域（`*.cfd`）与动态脚本域（`ekochist[.]com` / `goatramz[.]com`）将投递链迁移至用户主动粘贴终端命令；本地实样 `0cc15a50` 采用 GitHub Dark CSS 变量并热链官方 `docs.github.com` 链接掩护，同时结合 `navigator.clipboard.writeText` 与 `document.execCommand("copy")` 双通道写入经 Base64 编码的远程脚本地址以规避用户直观审查。
* **多态载荷封装与环境侦察对抗**：Unit 42 捕获的初始 Zsh 脚本采用 `openssl base64 -d` 衔接 `gunzip` 解包二阶段安装器；Trend Micro 分析的 `/tmp/update` 则利用 `osascript` 调用 `system_profiler`（检测 `SPMemoryDataType` 与 `SPHardwareDataType` 中的 `QEMU`、`VMware`、`KVM` 等虚拟化及特定硬件序列号特征），命中分析环境则返回退出码 `100` 终止运行。
* **系统隐蔽目录与持久化机制**：恶意 Mach-O 通用二进制（支持 `x86_64` 与 `ARM64`）伪装为 `AccountsHelper`、`mdworker_shared` 或 `.helper` 隐藏文件驻留于 `~/Library/Application Support/.com.apple.accountsd/` 等苹果系统风格隐藏目录，或通过 `/Library/LaunchDaemons/com.finder.helper.plist` 配合无限循环脚本 `.agent` 维持跨重启驻留。
* **防御缓解要点**：在策略层限制终端用户对未知网页命令的粘贴执行并对未受信任来源下载的脚本禁用 `osascript`/Shell 直接运行；在端侧检测重点关联“浏览器访问后立即通过 Terminal 触发 `curl` 管道执行 + `osascript` 弹窗采集口令 + 连续申请 `Finder`/个人文件夹 TCC 权限 + 向 `/tmp/*.zip` 归档外传”的跨进程行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Atomic macOS (AMOS) Stealer Activity - Unit 42](https://unit42.paloaltonetworks.com/atomic-macos-amos-stealer-activity)
  * [An MDR Analysis of the AMOS Stealer Campaign - Trend Micro](https://www.trendmicro.com/ja_jp/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
* **真实下载样本**：
  * 本地关联样本来源池：`live_malwarebazaar`（`AmosStealer-ClickFix`，SHA-256：`0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7`，原始文件名 `Download for macOS — DMG or via bash.htm`）
  * 本地样本总库原始归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/AmosStealer-ClickFix_0cc15a5078a1_0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/AmosStealer-ClickFix_0cc15a5078a17228.htm`
  * 同目录关联实样解析：`[sample] ClickFix_macOS_GitHubDarkMode_DMG_or_Bash_AMOS_202509_0cc15a50.md`
