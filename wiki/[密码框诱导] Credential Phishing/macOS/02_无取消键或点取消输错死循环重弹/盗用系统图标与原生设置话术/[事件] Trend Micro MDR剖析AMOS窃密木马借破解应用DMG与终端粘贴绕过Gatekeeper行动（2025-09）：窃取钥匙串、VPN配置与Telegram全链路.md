# [事件] Trend Micro MDR剖析AMOS窃密木马借破解应用DMG与终端粘贴绕过Gatekeeper行动（2025-09）：窃取钥匙串、VPN配置与Telegram全链路

* **攻击类型**：高危权限诱导 · 破解软件双轨诱骗、终端粘贴绕过 Gatekeeper 与企业级多源敏感资产窃密
* **活跃时间与地区**：2025 年 7 月观测到实网 MDR 处置案例（2025-07-20 至 2025-07-22 连续触发多条主机告警），2025 年 9 月 4 日由 Trend Micro Research 公开披露 · 全球 macOS 个人与企业办公终端（原文未披露总体受害规模与经济损失）
* **涉事软件与样本**：威胁行为体追踪名为 Water Daruanak，核心木马家族为 Atomic macOS Stealer（AMOS，检出名 `Trojan.MacOS.Amos.PFH`、`TrojanSpy.MacOS.AMOS.MANP`；隐藏主载荷 `.helper` SHA-1：`41008d8a157784dfdde11cac20653b1af2ee8cd9`）。涉事伪装诱饵为破解版 `CleanMyMac`，源下载站为 `haxmac[.]cc`（IP：`104.17.15.101`）；跳转层使用多枚动态 `.cfd` 域（如 `dtxxbz1jq070725p93[.]cfd`、`im9ov070725iqu[.]cfd` 等）；着陆页轮换使用 `ekochist[.]com`、`misshon[.]com`、`toutentris[.]com`；载荷投递涵盖假镜像（如 `Installer_v.2.13.dmg`）与远端脚本域（`goatramz[.]com`、`letrucvert[.]com`、`halesmp[.]com`）；数据回传与任务服务器为 `sivvino[.]com` 及 `45[.]94.47.143`、`45[.]94.47.149`、`45[.]94.47.186`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：破解软件站点访问与动态跳转导流

* **行为序列与强迫交互**：
  1. MDR 历史遥测回溯显示，受感染主机用户在过去一个月内多次通过 Chrome 访问托管大量 macOS 破解软件的站点 `haxmac[.]cc`，并于 2025 年 7 月 20 日定向搜索并尝试下载破解版 `CleanMyMac`。
  2. 点击页面下载入口后，浏览器先经过短暂中转窗与 `.cfd` 轮换跳转域完成系统指纹探测，随后被重定向至动态分配的 AMOS 着陆页（如 `misshon[.]com`、`ekochist[.]com`、`toutentris[.]com`），以规避基于固定 URL 的黑名单拦截并延缓域名关停。
* **真实诱骗原话 / 界面文案**：

> **【假冒 CleanMyMac 下载页按钮文案】**
> * `"Download Now"`（中文直译：“立即下载”）

![阶段 1 实景（报告原图）：Trend Vision One 遥测显示 Chrome 经辅助进程访问破解软件分发站 haxmac.cc](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8364513e4_51e75e42.png)

#### 阶段 2：双轨安装页引导与终端绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 着陆页向受害者呈现两套并行安装路径：一是通过下载按钮获取随机命名的假安装包（如 `Installer_v.2.13.dmg`，历史遥测显示受害者曾从 `misshon[.]com` 两次下载 `.dmg`），二是直接引导用户复制并粘贴页面命令至 macOS Terminal。
  2. 在 macOS Sequoia 15.5（ARM）与 15.6 环境下，未公证 `.dmg` 安装器会被 Gatekeeper 强制阻断（且在隐私与安全中点击“仍要打开”亦无法放行）；受害者随之落入第二路径，打开 Terminal（`zsh`）粘贴并执行远端脚本下载命令，从 `goatramz[.]com` 或 `letrucvert[.]com` 获取并运行 `install.sh`，绕过图形层签名与公证校验。
* **真实诱骗原话 / 界面文案**：

> **【着陆页安装选项按钮文案】**
> * `"Download for MacOS"`（中文直译：“下载 macOS 版本”）
>
> **【原文转述话术（终端激活与安装指引）】**
> * 网页在提供 macOS 安装包按钮的同时，指示用户复制页面给出的动态命令并粘贴至 Apple Terminal 执行，以触发安装脚本完成破解软件部署。

![阶段 2 实景（报告原图）：AMOS 从破解软件下载到双轨执行、持久化与窃密回传的完整感染链](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8364513e4_5d162413.png)

#### 阶段 3：伪造系统偏好设置口令框与 TCC 权限诱导

* **行为序列与强迫交互**：
  1. `install.sh` 将二阶段 AppleScript 载荷下载保存为 `/tmp/update` 并交由 `osascript` 运行，随后立即关闭终端窗口隐藏痕迹。
  2. 载荷弹出仿冒系统原生的 `"System Preferences"` 密码对话框要求输入开机密码，并在后台校验密码真伪；若口令错误则持续重弹直至套取真实管理员密码。
  3. 密码校验通过后，攻击流程触发 `"Terminal"` 请求控制 `"Finder"` 的系统 TCC 授权弹窗；受害者点击 `"Allow"` 后弹窗消失，攻击链在不引起额外界面警觉的情况下完成权限获取。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（仿系统偏好设置密码框）】**
> * 终端自动关闭后弹出伪造的 `"System Preferences"`（“系统偏好设置”）对话框，提示需要输入系统密码才能继续执行，输错则会循环提示直至获取正确密码。

#### 阶段 4：系统级持久化部署与企业敏感资产全域外传

* **行为序列与强迫交互**：
  1. 样本利用窃得的管理员密码与权限，下载隐藏主程序 `/Users/<username>/.helper` 及循环监测脚本 `/Users/<username>/.agent`，并通过 `/Library/LaunchDaemons/com.finder.helper.plist` 注册开机自启守护进程，保持非 root 当前用户会话下的持久控制，同时定期向远端任务接口报到拉取指令。
  2. 随后在 `/tmp` 下创建随机数字临时目录（如 `FileGrabber` 及各浏览器子目录），全面收集：系统软硬件与显示画像、用户登录密码与钥匙串数据库（`login.keychain-db`）、Chrome 主密码及 Chrome/Firefox/Edge/Opera/Brave/Chromium/Vivaldi/Safari 等主流浏览器的 Cookie、登录凭据与扩展数据、桌面加密货币钱包及 Binance/TonKeeper 数据、Telegram Desktop 会话、OpenVPN Connect 配置文件、Apple Notes 数据库（`NoteStore` 系列文件），以及桌面、文档和下载目录中的文档与密钥类文件（`txt`、`pdf`、`docx`、`doc`、`json`、`db`、`wallet`、`key`、`keys`）。
  3. 上述敏感资产经压缩打包为 `/tmp/out.zip` 并附带设备识别请求头上传至 `sivvino[.]com` 等外传端点，随后删除本地压缩包及 `.username`/`.pass` 等隐藏文件；对于企业环境，失窃的 VPN 配置、钥匙串与通信记录极易诱发凭据填充、资金盗窃与内网二次入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Trend Vision One Workbench 触发的密码框输入捕获、浏览器凭据读取与敏感数据外传联动告警](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8364513e4_3687fbd8.png)

---

### 真实样本静态逆向与代码对抗特征

* **核心战术抽象**：本次 MDR 调查完整揭示了跨**执行、持久化与数据外传**三大核心阶段的复合攻击面，证明 macOS 已从边缘目标演变为面向企业高价值资产的重点窃密入口。
* **反沙箱与凭据真伪校验逻辑**：`/tmp/update` AppleScript 在收集数据前先执行硬件与内存画像检查，识别 QEMU、VMware、KVM 及特定虚拟化硬件标识并主动退出；在获取口令后通过系统目录服务验证密码有效性，再借助该口令提权安装系统级 `LaunchDaemon`。
* **隐蔽持久化与痕迹清理架构**：利用点前缀隐藏文件（`.helper`、`.agent`、`.pass`、`.username`）隐藏关键组件与明文口令；`com.finder.helper.plist` 与 `.agent` 构成双层常驻架构，持续监控登录用户并拉起核心窃密体；完成 HTTP POST 外传后自动清除临时压缩包与明文口令文件。
* **MDR 关联防御与检测启示**：针对单一静态 URL 或哈希查杀易被轮换域名绕过的痛点，需依托端侧行为关联遥测（将“浏览器访问破解站 → 终端执行下载脚本 → 临时目录 AppleScript 反沙箱与密码框捕获 → 浏览器/钥匙串/OpenVPN/Apple Notes 集中读取 → 压缩外传”串接为高置信度告警链），并配套员工反 ClickFix 终端粘贴培训与网络出口监控。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [An MDR Analysis of the AMOS Stealer Campaign Targeting macOS via Cracked Apps - Trend Micro](https://www.trendmicro.com/ko_kr/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
* [Trend Micro Research — An MDR Analysis of the AMOS Stealer Campaign Targeting macOS via Cracked Apps](https://www.trendmicro.com/ru_ru/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
* [An MDR Analysis of the AMOS Stealer Campaign: Terminal Auto-Close, System Preferences Loop, login.keychain-db Copy & .helper - Trend Micro](https://www.trendmicro.com/pl_pl/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
