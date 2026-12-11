# [事件] RustDoor后门伪装Visual Studio更新程序诱导授权窃取敏感办公文档案

* **攻击类型**：macOS 后门与信息窃取恶意软件 · 虚假开发工具更新/求职面试社会工程诱骗、仿冒更新弹窗骗取管理员密码与敏感办公文档/加密资产窃取
* **活跃时间与地区**：2023 年 10 月 13 日出现早期求职诱饵，RustDoor 主体自 2023 年 11 月初至 2024 年 2 月初隐蔽活跃超三个月（Bitdefender 于 2024 年 2 月披露）；2025 年 2 月 Unit 42 进一步披露其与未公开 macOS 版 `Koi Stealer` 协同投放 · 面向全球 macOS 用户，重点定向加密货币行业软件开发人员（部分 C2 与 Windows 勒索团伙基础设施存在历史交叠；针对加密货币开发者的持续行动被 Unit 42 中等置信度评估与朝鲜关联威胁行为体及 Contagious Interview 类似手法有关）
* **涉事软件与样本**：
  * **恶意家族**：`RustDoor`（`Trojan.MAC.RustDoor.*`，Rust 编写的 Universal FAT Mach-O 裸二进制，同时兼容 x86_64 与 ARM，演进为 Variant Zero / 1 / 2）、协同投放的 macOS 版 `Koi Stealer` 及 Go 语言侦察组件（`DataCollector`、`psaux`、`erp_soft`）。
  * **伪装载体与数字签名**：裸二进制伪装为 `VisualStudioUpdater`、`VisualStudioUpdater_Patch`、`VisualStudioUpdating`、`visualstudioupdate`、`VisualStudioHelper`、`Previewers`、`zshrc2`、`.zsh_env`、`npm`、`DO_NOT_RUN_ChromeUpdates`；早期求职包名为 `Jobinfo.app.zip` / `Jobinfo.zip`（含应用标识 `com.id.jobinfo`，由开发者 TeamID `X43S7HF655` 签名）及恶意 Visual Studio 面试编码挑战工程。
  * **代表性基础设施与样本规模**：分发与 C2 域名/IP 包括 `sarkerrentacars[.]com`、`turkishfurniture[.]blog`、`linksammosupply[.]com`、`maconlineoffice[.]com`、`serviceicloud[.]com`、`apple-ads-metric[.]com`、`visualstudiomacupdate[.]com` 及 `193.29.13[.]167`、`88.214.26[.]22`、`5.255.101[.]148`、`31.41.244[.]92`；两份报告共披露数十个 MD5/SHA-256 哈希（代表性 FAT 样本 SHA-256：`VisualStudioHelper` 为 `adde2970b40634e91b9ef8520f8e50eaa7901a65f9230e65d7995ac1a47700ef`，macOS 版 `Koi Stealer` 为 `97abafff549ea21797c135c965c5e4a46a44ec7353b2edd293e8a22d5954b6aa`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚假求职考核与开发工具更新伪装投递

* **行为序列与强迫交互**：
  1. **求职诱饵入口**：攻击者冒充招聘人员或雇主联系加密货币行业开发者，通过邮件、聊天工具或在线面试发送虚假职位压缩包（`Jobinfo.app.zip` / `Jobinfo.zip`）或藏有恶意逻辑的 Visual Studio 面试测试项目（类似 `SlackToCSV` 风格的编码挑战）。
  2. **掩护释放载荷**：求职包内的首阶段下载器（Shell 脚本或编译型 AppleScript）在后台静默拉取并执行 RustDoor 主体（如 `Previewers`），同时下载并打开一份无害的保密协议（NDA）PDF 文档分散受害者注意力；另见直接分发伪装成 `VisualStudioUpdater` 等裸二进制更新程序的变体。
* **真实诱骗原话 / 界面文案**：

> **【原文转述社会工程托词】**
> * 报告指出，攻击者冒充招聘方或潜在雇主，以面试评估环节为由要求求职软件开发人员安装并运行伪装成合法开发软件或编程挑战项目的载荷，并借助保密协议 PDF 文件作为视觉掩护。

![阶段 1 实景（报告原图）：求职诱饵压缩包内首阶段脚本同步打开保密协议 PDF 掩护文件并后台拉取 RustDoor 载荷](../../../../assets/report_screenshots/p1_perm/www-bitdefender-com-fba202d93a_ce12f035.png)

#### 阶段 2：高仿 Visual Studio 更新弹窗强迫输入管理员密码

* **行为序列与强迫交互**：
  1. 在终端防护环境对抗中，若前期投放的 RustDoor 变体（如 `.zsh_env`、`VisualStudioHelper`）被拦截，攻击者会连续切换新变体、尝试部署远控脚本并最终投递 macOS 版 `Koi Stealer`。
  2. RustDoor（依据内置配置支持冒充多款目标应用）与 macOS 版 `Koi Stealer` 均伪造 `Visual Studio` 图标与更新通知对话框，要求受害者输入 macOS 管理员（root）密码以完成所谓“更新安装”；其中 Koi Stealer 会持续保持该密码弹窗，直至受害者输入正确密码才会消失。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Visual Studio 更新管理员密码弹窗原话】**
> * 弹窗标题：`"Visual Studio"`
> * 弹窗正文：`"Visual Studio requires permission to install update. Please enter password for [redacted]:"`（“Visual Studio 需要权限以安装更新。请输入 [已脱敏用户] 的密码：”）
>
> **【原文转述定制化弹窗能力】**
> * Bitdefender 指出，RustDoor 的配置项包含待冒充应用程序列表，可搭配不同定制提示语弹出对话框骗取管理员密码。

#### 阶段 3：隐私授权重置、静音隐蔽与多机制持久化驻留

* **行为序列与强迫交互**：
  1. 恶意软件在窃密前重置系统 Apple Events 隐私授权状态并利用骗取的权限访问受保护用户目录（如桌面与文稿）；Koi Stealer 在大批量拷贝文件前主动将系统音量静音，待采集完成后再恢复音频输出，以防操作提示音引起警觉。
  2. RustDoor 依据内嵌 JSON 配置支持多条持久化路径，涵盖登录启动代理（LaunchAgents）、定时任务（cron）、Shell 启动脚本及程序坞（Dock）常驻项，同时对磁盘落地的恶意二进制设置隐藏标志位。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：主机侦察、敏感办公文档与加密货币资产外传

* **行为序列与强迫交互**：
  1. 首次执行时向 C2 注册主机名、macOS 版本、当前目录及硬件 UUID 以换取唯一标识，随后进入心跳轮询与远控任务调度循环（支持文件上传下载、进程查看与终止及交互弹窗等功能），并配合 Go 语言侦察组件收集软硬件、网络及启动项清单。
  2. **RustDoor Variant 2 办公文档搜刮**：调用内嵌脚本按配置筛选文件大小与扩展名，重点收集 `Desktop`、`Documents` 目录下的办公文档、密钥证书、数据库与 VPN 配置（如 `.doc`/`.pdf`/`.pem`/`.key`/`.kdbx`/`.ovpn`/`.sql` 等）及 Apple Notes 数据库，打包压缩后上传 C2；在 Unit 42 案例中还定向打包窃取 Chrome LastPass 扩展数据并检索 `.pem` 密钥文件。
  3. **macOS 版 Koi Stealer 分阶段收割**：第一阶段加密回传用户名、密码、主机硬件与进程/应用清单；第二阶段遍历采集多款主流浏览器数据、十余种加密货币钱包数据（如 Exodus、Electrum、Ledger、Atomic 等）、钥匙串（Keychain）、SSH 配置、FileZilla、OpenVPN、Discord、Telegram 与 Steam 资料，并采用内存流直传 C2 减少磁盘落盘痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨架构编译与多语言协同体系**：RustDoor 采用 Rust 编写并编译为 Universal FAT Mach-O 裸二进制（缺乏常规 `.app` 应用包或 `.dmg` 封装），利用 Rust 二进制静态特征复杂性提升逆向与检测门槛；行动生态同步融合 Go 语言侦察工具与跨平台移植的 macOS 版 `Koi Stealer`（与 Windows 版本共享通信报文格式、模块化窃密流程与内存流传输架构）。
* **配置驱动演进与静态对抗**：RustDoor 历经 Variant Zero（精简后门）、Variant 1（含测试型持久化模板）到 Variant 2（完整 JSON 配置驱动的伪装弹窗、持久化与脚本窃密）三代迭代；macOS 版 Koi Stealer 则对敏感字符串实施运行时异或解密，并借助系统内置脚本自动化框架隐蔽完成弹窗诱骗、音量控制与文档筛选。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New macOS Backdoor Written in Rust Shows Possible Link with Windows Ransomware Group - Bitdefender](https://www.bitdefender.com/en-au/blog/labs/new-macos-backdoor-written-in-rust-shows-possible-link-with-windows-ransomware-group)
  * [RustDoor and Koi Stealer for macOS Used by North Korea-Linked Threat Actor to Target the Cryptocurrency Sector - Unit 42](https://unit42.paloaltonetworks.com/macos-malware-targets-crypto-sector)
