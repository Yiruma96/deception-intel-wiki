# [事件] 伪装macOS工具箱网站getmacouscloud诱导终端运行命令连续触发Finder、桌面、文稿与备忘录四重TCC授权弹窗案

* **攻击类型**：高危权限诱导（macOS 终端命令粘贴执行与连续 TCC 隐私授权弹窗诱导） / 伪装系统凭据弹窗窃密
* **活跃时间与地区**：2023 年 4 月 – 2026 年 9 月（Unit 42 统计 2024 年后两季度 macOS 窃密木马检出量激增 101%；本案核心复现样本捕获于 2026 年 7 月 31 日及 8 月 5 日） · 全球多区域多行业 macOS 用户
* **涉事软件与样本**：
  * 核心恶意家族：`Atomic macOS Stealer`（AMOS，MaaS 模式售卖），同系活跃窃密家族包括 `Poseidon Stealer`（化名 `Rodrigo4` 推广）与 `Cthulhu Stealer`（`Cthulhu Team` 推广）
  * 诱骗载体与域名：伪装 `"macOS toolkit"` 快速配置教程页 `getmacouscloud[.]com`；关联二阶段下载与指标域名 `ferncore13[.]com`、`grove-89[.]com`；同系木马亦常见假冒 `CleanMyMac`、`InstallSoraAI.dmg` 等木马化安装包
  * 活跃 C2 地址：AMOS 2026 年 8 月样本 `161.35.146[.]120`、7 月样本 `188.166.78[.]138`；早期 AMOS C2 `94.142.138[.]177`、`194.169.175[.]117`
  * 本案核心样本 SHA-256（2026 年 8 月 `getmacouscloud` 感染链）：
    * 初始 Zsh 脚本：`71781ad8adefb499aee9bcbe1a166e69ccc37a47066682f617d65c76d8cde88c`
    * 解压后二阶段 Zsh 载荷：`7ea6ff8b12c59aaae1ab6f4f5a57045dad5a8127954f3ffd3d1c154d40d7ca3a`
    * AMOS 安装器 Mach-O（`/tmp/helper`）：`a598fcdcd49247312861ff90c16cb4a5d49fede6072e30e7416dd276668fa2a9`
    * 持久化 Mach-O（`AccountsHelper`）：`6bfcdb4920383375b7e519918df7eb4db751b974b5571a15ce66b82478012620`
    * 持久化 Mach-O（`mdworker_shared`）：`4504006d1911057be42435d4625f03d83c4d0b7b6898d14beb9cdeba6cf667b9`
  * 高危权限目标：管理员登录密码、Finder 自动化控制权、Desktop 目录访问权、Documents 目录访问权、Notes 备忘录应用控制权

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装“macOS 工具箱”或破解工具引流

* **行为序列与强迫交互**：
  1. 攻击者通过恶意广告（Malvertising）、钓鱼垃圾邮件或假冒软件破解站导流，将用户引至托管在 `getmacouscloud[.]com` 的伪装页面，宣称提供 `"macOS toolkit"` 一键快速配置教程。
  2. 同类 macOS 窃密活动（如 Poseidon 与 Cthulhu）亦常投放伪装为 `InstallSoraAI.dmg`、`CleanMyMac` 等软件的木马化镜像，通过图标与图文引导受害者右键打开以绕过系统默认拦截。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼网页主题与引导文案】**
> * 页面宣称提供 `"quick setup"`（快速安装配置）以部署 `"macOS toolkit"`（macOS 工具箱），引导用户复制页面命令文本。
>
> **【同系木马 DMG 安装器绕过拦截引导文案】**
> * `"1 STEP RIGHT CLICK"`（第一步：右键点击）
> * `"2 STEP CLICK 'OPEN'"`（第二步：点击“打开”）

![阶段 1 实景（报告原图）：同系 macOS 窃密木马伪装 InstallSoraAI.dmg 通过两步右键打开话术引导用户绕过系统拦截](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--5407e82dff_51dd821d.png)

#### 阶段 2：诱导终端粘贴执行与多阶段载荷落地

* **行为序列与强迫交互**：
  1. 受害者按照 `getmacouscloud[.]com` 页面指示，将网页提供的编码文本复制并粘贴至 macOS `Terminal`（终端）窗口执行。
  2. 初始命令从 `ferncore13[.]com` 拉取一段包含 Base64 编码与 GZIP 压缩内容的 Zsh 脚本，解码后运行二阶段脚本，同时向 `grove-89[.]com` 回报粘贴执行事件并下载通用架构（x86_64/ARM64）Mach-O 安装器至 `/tmp/helper` 及配套属性列表 `/tmp/starter`。
  3. 载荷随即在用户 `Application Support` 目录下创建仿冒苹果系统服务命名的隐藏目录（`.com.apple.accountsd/` 与 `.com.apple.metadata.mds/`），落地持久化脚本与可执行文件 `AccountsHelper`、`mdworker_shared`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段终端额外诱导话术。

#### 阶段 3：伪装系统密码弹窗与连续四重原生 TCC 授权轰炸

* **行为序列与强迫交互**：
  1. **密码窃取与提权确认**：安装流程首先触发密码输入框要求输入本机用户密码；在管理员账户环境下输入密码后，恶意流程随即继续推进。同类 AMOS/Poseidon/Cthulhu 样本普遍利用原生 AppleScript 弹窗仿冒 `System Preferences` 或助程序安装框套取系统密码及 MetaMask 钱包密码。
  2. **四重 TCC 弹窗连续诱导**：随后，恶意代码借受信任宿主进程 `Terminal` 名义连续弹出四项 macOS 原生 TCC（透明、同意与控制）隐私授权提示，依次索要：① 控制 `Finder` 应用权限；② 访问用户 `Desktop`（桌面）文件夹权限；③ 访问用户 `Documents`（文稿）文件夹权限；④ 控制 `Notes`（备忘录）应用权限。用户在“正在配置工具箱”的预期下极易连续点击允许。
* **真实诱骗原话 / 界面文案**：

> **【AMOS / 同系窃密木马伪装系统密码弹窗原话】**
> * 标题 `"System Preferences"`，正文 `"macOS needs to access System settings Please enter your password."`（macOS 需要访问系统设置，请输入您的密码。）
> * 同系 Poseidon 弹窗标题：`"Application wants to install helper"`（应用程序想要安装辅助工具）
>
> **【原文转述话术（连续 TCC 授权请求内容）】**
> * 终端进程依次向用户请求控制 macOS Finder、读取桌面目录文件、读取文稿目录文件以及控制 macOS 备忘录应用。

![阶段 3 实景（报告原图）：Atomic Stealer 通过伪装 System Preferences 弹窗套取密码并访问 Chrome 凭据文件的执行流分析图](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--5407e82dff_82f1a507.png)

#### 阶段 4：敏感资产搜刮、本地归档与分阶段 C2 回传

* **行为序列与强迫交互**：
  1. 获权后，AMOS 在 `/tmp` 目录暂存搜刮数据并打包为 `out.zip`，目标涵盖浏览器凭据与 Cookie、加密货币桌面钱包（如 Binance、TonKeeper）、云与开发配置（AWS、Docker、FileZilla、gcloud）、Shell 历史记录（`zsh_history`）、Telegram 数据、系统与用户名信息以及受权目录与备忘录内容。
  2. 恶意程序通过分阶段 HTTP POST 请求（路径标识涵盖会话初始化、即时通讯、凭据、浏览器、钱包、认证解析与本地数据等阶段）将数据外传至高频轮换的 C2 服务器（如 `161.35.146[.]120`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段话术。

---

### 真实样本静态逆向与代码对抗特征

* **多阶段脚本解包与双架构持久化**：初始命令采用编码文本规避静态直读，解码解压后分阶段释放通用 Mach-O（x86_64 + ARM64）二进制；通过隐藏目录及仿冒系统守护进程名（`.com.apple.accountsd/AccountsHelper`、`.com.apple.metadata.mds/mdworker_shared`）配合隐藏启动脚本维持驻留。
* **宿主信任借用与原生框架社工**：核心交互不强求高门槛的完全磁盘访问权（FDA），而是借 `Terminal` 进程上下文逐项触发细粒度 TCC 弹窗降低戒心；同时利用 macOS 原生 AppleScript 对话框与系统图标伪装系统设置认证窗口，并结合本机目录服务校验机制确认凭据有效性。
* **基础设施快速轮换**：对比 2026 年 7 月末与 8 月初两次感染快照，其分阶段回传语义保持一致，但域名、URL、C2 IP、文件名与哈希均高频变更，体现活跃迭代特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Stealers on the Rise: A Closer Look at 101% Surge in Poseidon, Atomic & Cthulhu macOS Threats - Unit 42](https://unit42.paloaltonetworks.com/macos-stealers-growing)
  * [Atomic macOS Stealer Activity: 'macOS Toolkit' Lure Triggering Finder, Desktop, Documents & Notes TCC Prompts - Unit 42](https://unit42.paloaltonetworks.com/atomic-macos-amos-stealer-activity)
* 本地真实样本总库归档（SHA-256 `4504006d1911057be42435d4625f03d83c4d0b7b6898d14beb9cdeba6cf667b9`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_4504006d1911057be42435d4625f03d83c4d0b7b6898d14beb9cdeba6cf667b9.zip`
* 本地真实样本总库归档（SHA-256 `6bfcdb4920383375b7e519918df7eb4db751b974b5571a15ce66b82478012620`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/AMOS_6bfcdb4920383375b7e519918df7eb4db751b974b5571a15ce66b82478012620.zip`
