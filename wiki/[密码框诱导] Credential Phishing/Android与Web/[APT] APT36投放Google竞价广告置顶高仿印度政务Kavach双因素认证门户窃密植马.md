# [APT] APT36投放Google竞价广告置顶高仿印度政务Kavach双因素认证门户窃密植马

* **攻击类型**：搜索广告投毒（Malvertising）与高仿政务凭据钓鱼（Credential Phishing） · 捆绑正常应用安装包释放窃密木马（CrimsonRAT / LimePad）
* **活跃时间与地区**：2021 年 6 月至 2022 年 11 月持续活跃（Cisco Talos 追踪 2021 年 6 月–2022 年 2 月多波投递演化；Zscaler ThreatLabz 追踪 2022 年全年恶意广告周期及 2022 年 8 月上线的新型外传工具 LimePad） · 印度政府机构、国家信息中心（NIC）公职人员与国防军事人员（载荷硬编码校验印度/斯里兰卡时区，钓鱼站按印度 IP 分流）
* **涉事软件与样本**：
  * **攻击归因与关联组织**：APT36（亦称 Transparent Tribe、Mythic Leopard），疑似巴基斯坦关联威胁组织
  * **仿冒官方应用与政务主题**：印度国家信息中心（NIC）官方多因素认证客户端 `Kavach` 下载门户与邮箱登录页、国防部食堂部门（CSD）、国防军官学院（DSOI）、第 7 届中央薪资委员会（7th CPC）薪资调整、COVID-19 防疫通告及国防部官员履历
  * **高仿门户与钓鱼域名**：`nic-updates[.]in`（全路径仿冒 `kavach.mail.gov[.]in/mfid/secureLogin_showSecureLogin.action#!`）、`kavachmail-govin.rf[.]gd`、`kavach-app[.]com`、`kavachguide[.]com`、`kavach-app[.]in`、`get-kavach[.]in`、`getkavach[.]com`、`kavachsupport[.]com`、`kavachdownload[.]in`、`kavachauthentication.blogspot[.]com`、`acmarketsapp[.]com`（受控第三方应用商店跳转站）、`dsoi[.]info`（HTTrack 克隆站点）
  * **恶意家族与载荷组件**：`CrimsonRAT`、`LimePad`（基于 PyInstaller 编译并打包于 >60 MB VHDX 镜像中的新型同步窃密工具，使用本地 SQLite 数据库 `Limepad.db`）、轻量级 .NET 后门、Python 阶段加载器（Stager）、`WUDFAgent.exe`、`oraclenotepad45.dll`、`dotsqueeze.dll`
  * **C2 与托管基础设施**：`ncloudup[.]com`、`gcloudsvc[.]com`、`139.59.79[.]86`、`139.59.23[.]88`、`wzxdao[.]com`、`zoneflare[.]com`、`secure256[.]net`、`directfileshare[.]net`、`otbmail[.]com`、`iwestcloud[.]com`、`144[.]91.79.40`、`194[.]163.129.89`、`200[.]202.100.110`、`206[.]215.155.105`、`45[.]147.228.195`、`5[.]189.170.84`
  * **样本哈希（原文披露）**：
    * **MD5（Zscaler 披露）**：`6b552512c1b6479d8a8ae526663af864`（捆绑 Kavach 样本，PDB 含 `Apolo Jones`）、`faeb19cd668de953afd6f2c953251665`（假 Kavach 安装器）、`123b180ed44531bfbac27c6eb0bbe01d`（`Update Portal.vhdx`）、`3817590cf8bec4a768bb84405590272f`（`Student online update.exe`）、`0ed6451ffe34217e44355706f4900ecc`（`NvidiaUpdate (2).scr`）、`94daa776792429d1cb65edc1d525e2fc`（`Student detail.vhdx`）、`c195d6bb06c93b94d39e5c1a2dfc6792`（`Confirmation_ID.vhdx`）、`889c5c98e88c4889220617f57f5480f7`（`details.exe`）、`ac3f2c8563846134bb42cb050813eac8`（`Confirmation_ID.exe`）
    * **SHA-256（Cisco Talos 披露）**：Maldocs（`15b90d869b4bcc3cc4b886abbf61134e408088fdfbf48e9ab5598a4c80f6f4d8` 等 2 个）、Downloaders（`b0ecab678b02fa93cf07cef6e2714698d38329931e5d6598b98ce6ee4468c7df` 等 12 个）、Lightweight implant（`f66c2e249931b4dfab9b79beb69b84b5c7c4a4e885da458bc10759c11a97108f` 等 5 个）、CrimsonRAT（`67ad0b41255eca1bba7b0dc6c7bd5bd1d5d74640f65d7a290a8d18fba1372918`、`a0f6963845d7aeae328048da66059059fdbcb6cc30712fd10a34018caf0bd28a`）、Python downloaders（`b9fea0edde271f3bf31135bdf1a36e58570b20ef4661f1ab19858a870f4119ba` 等 3 个）、VHDX（`5e645eb1a828cef61f70ecbd651dba5433e250b4724e1408702ac13d2b6ab836`）、IMG（`adaf7b3a432438a04d09c718ffddc0a083a459686fd08f3955014e6cf3abeec1`）、RAR（`adc8e40ecb2833fd39d856aa8d05669ac4815b02acd1861f2693de5400e34f72`）、LNK/VBS 及中间文件（其余 9 个）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 竞价广告置顶与政务钓鱼矩阵搭建

* **行为序列与强迫交互**：
  1. 攻击者批量注册与印度官方 Kavach 高度相似的仿冒域名（如 `kavach-app[.]com`、`kavach-app[.]in`、`get-kavach[.]in`、`kavachguide[.]com`、`kavachsupport[.]com`、`kavachdownload[.]in`），使用 WordPress 搭建统一模板的高仿下载门户，并按月轮换主推域名。
  2. 滥用 Google Ads 付费搜索竞价功能，针对来自印度地区的 `"Kavach download"`、`"Kavach app"` 等检索词投放广告，将仿冒下载站以及由攻击者控制的第三方应用商店（如 `acmarketsapp[.]com`）强行推至搜索结果最顶部。
  3. 同步建设高仿 NIC 邮箱双因素认证登录站点 `nic-updates[.]in` 与 `kavachmail-govin.rf[.]gd`（利用 Zimbra 托管），仅当访问源 IP 归属印度时跳转至钓鱼登录页，非印度 IP 则重定向至官方域名 `nic.in` 以规避外部安全监测。
  4. **其他同步投递变体**：2021 年 6 月至 11 月间，攻击者还通过带宏恶意文档（7th CPC 薪资、COVID-19 防疫主题）、绕过 MOTW 标记的 IMG/VHDX 镜像（内含国防部官员工作履历或 `Confirmation_ID.pdf` 等诱饵文件）以及网盘加密 RAR 压缩包通过鱼叉邮件分发载荷。
* **真实诱骗原话 / 界面文案**：

> **【Google 搜索广告检索诱导关键词】**
> * `"Kavach download"`（Kavach 下载）、`"Kavach app"`（Kavach 应用）
>
> **【高仿 NIC 政务登录页 URL 路径伪装】**
> * 钓鱼路径：`hxxps://kavach.mail.nic-updates[.]in/mfid/secureLogin_showSecureLogin.action#!`（逐字符模仿官方门户路径 `hxxps://kavach.mail.gov[.]in/mfid/secureLogin_showSecureLogin.action#!`）

#### 阶段 2：第三方应用商店动态跳转与诱导下载假客户端

* **行为序列与强迫交互**：
  1. 印度政府及军方人员在搜索并点击置顶 Google 广告后，进入高仿 Kavach 下载门户或 `acmarketsapp[.]com`（该站表面提供通用软件下载，同时混杂 Kavach 与 Hamraaz 等政府/军用内部应用条目）。
  2. 攻击者随新域名注册进度动态更新 `acmarketsapp[.]com` 上的下载跳转链接（例如 2022 年 5 月指向 `kavach-app[.]com`，2022 年 10 月更新指向 `kavachauthentication.blogspot[.]com`），引导受害者下载带有 NIC 图标的伪造桌面/移动端安装包或大型 VHDX 镜像。
  3. 若受害者访问的为高仿 NIC 登录门户，界面直接呈现与官方一致的登录输入框，诱导其输入政务邮箱账号与密码并点击登录，表单通过 HTTP POST 将凭据提交至服务端 `error.php`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 第三方应用商店与高仿门户以提供官方必备多因素认证客户端 `Kavach` 及国防食堂部门（CSD）应用下载为名诱导用户点击下载按钮，同时登录门户模仿国家信息中心（NIC）官方认证界面要求输入政务邮箱凭据。

#### 阶段 3：本地运行时区校验、假安装界面掩护与正常 MSI 伴随释放

* **行为序列与强迫交互**：
  1. 受害者双击运行伪造的 .NET 安装程序（图标与文件元数据均仿冒印度国家信息中心 NIC）或打开 VHDX 压缩包内的可执行文件。
  2. 恶意程序首先检查系统时区设置是否包含 `"india"`（部分变种同时检查 `"sri lanka"`，即 IST 时区），若不匹配则中止后续恶意流程以躲避海外沙箱分析。
  3. 确认位于印度环境后，假安装程序在前台弹出伪造的 Kavach 安装启动画面（Splash Screen），同时从自身资源段释放或从远程服务器下载并执行**正版合法的 `Kavach.msi` 安装包**（另有一类 141 MB 大体积变种直接将完整的合法 MSI 压缩内嵌于资源段，或展示 `confirmation_id.pdf` / `details.pdf` 诱饵文档），使受害者在整个安装交互过程中看到正常的官方安装向导，完全丧失警惕。
* **真实诱骗原话 / 界面文案**：

> **【假安装启动画面提示（原文转述）】**
> * 启动画面（Splash Screen）向受害者提示 Kavach 应用程序正在安装中（原文：`"A splash screen is displayed to the victim notifying them that the Kavach application is being installed"`），同时在后台拉起合法 `Kavach.msi` 安装界面完成视觉掩护。

#### 阶段 4：多阶段载荷落地、CrimsonRAT 远控与 LimePad 文档持续同步窃取

* **行为序列与强迫交互**：
  1. 在前台安装合法 Kavach 客户端的同时，后台下载并执行多阶段载荷：第一阶段下载伪装为音频的阶段文件并重命名为 `.scr` 屏保可执行文件运行；第二阶段 PyInstaller 载荷检查本地 `.NET Framework` 版本，拉取对应压缩包解压出加载器 `WUDFAgent.exe`、主后门 `oraclenotepad45.dll` 与辅助 DLL `dotsqueeze.dll`。
  2. 加载器伪装成 POS 收银应用并写入虚假账目文件 `Expense_Account_Hierarchy.csv` 混淆视线，随后将控制权移交主后门及 `CrimsonRAT` 植入物，实现屏幕截图、键盘记录、U 盘蠕虫传播、进程枚举、任意命令执行及文件读写窃密。
  3. **LimePad 持久化数据同步窃密**：2022 年 8 月起新部署的 `LimePad` 在确认印度时区并在启动目录建立指向自身的 `.url` 快捷方式（伪装扩展名 `Limepad.dll`）后，建立本地 SQLite 同步数据库 `Limepad.db`，依据预设规则持续监控本地磁盘、固定盘与可移动存储中的 PDF、Office 文档、DBX 本地邮件库及 AutoCAD 工程图纸（`.dwg` / `.dxf`），并通过 `bind.php` 探活、`information.php` 注册主机、`adjustfile.php` 持续上传新增及变更文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反分析与地理围栏特征**：
  * 钓鱼 Web 服务端基于来访 IP 地理归属实施分流：仅印度 IP 渲染高仿 Kavach NIC 登录页，非印度 IP 直接重定向至官方 `nic.in`。
  * 端侧各阶段载荷（假安装器、Python Stager 与 LimePad）均在主逻辑前校验系统时区配置是否包含十六进制编码或明文 `"india"`（部分含 `"sri lanka"`），不符合时区条件直接退出；同时利用 VHDX/IMG 容器绕过浏览器 Mark of the Web（MOTW）安全标记，避免触发 Office 宏警告或 SmartScreen 拦截。
* **伪装与持久化设计**：
  * 假安装器不仅使用 NIC 图标与伪造版本信息，还通过内嵌或远端拉取正版 `Kavach.msi` 同步执行，确保用户视觉预期与最终端内可用状态一致；中间加载器则生成虚假 CSV 业务数据掩盖进程行为。
  * LimePad 与轻量级 .NET 植入物均采用在当前用户 Windows Startup 目录写入 InternetShortcut（`[InternetShortcut]`）方式维持开机自启，并将数据同步状态持久化至本地 SQLite 表（`file`、`syncdirs`、`config`），按文件大小与扩展名分盘筛选目标文档与 CAD 图纸。
* **同源归因线索**：
  * 诱饵 PDF 元数据作者字段与多个带后门 Kavach 样本 PDB 调试路径（`C:\Users\Apolo Jones\source\repos\Kavach\...`）均指向同一开发标识 `"Apolo Jones"`；钓鱼站开放目录中遗留的 `kavach.jpg` 图片哈希与恶意广告投放域名 `kavach-app[.]com` 完全一致。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zscaler ThreatLabz: Indian Governmental Organizations Targeted by APT-36 Kavach Ads](https://www.zscaler.com/blogs/security-research/apt-36-uses-new-ttps-and-new-tools-target-indian-governmental-organizations)
  * [Cisco Talos: Transparent Tribe Fake Kavach Campaign](https://blog.talosintelligence.com/transparent-tribe-new-campaign)
