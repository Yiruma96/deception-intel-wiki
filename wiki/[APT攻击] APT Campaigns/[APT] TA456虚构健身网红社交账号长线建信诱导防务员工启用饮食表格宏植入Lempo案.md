# [APT] TA456虚构健身网红社交账号长线建信诱导防务员工启用饮食表格宏植入Lempo案

* **攻击类型**：国家关联网络间谍与长线社会工程学攻击（跨平台虚拟人设建信 + OneDrive 网盘投递恶意 `.xlsm` 宏表格 + 释放 VBS 侦察窃密脚本 `LEMPO`）
* **活跃时间与地区**：2018 年 5 月（社交账号最早头像上传）至 2021 年 7 月（核心投递发生于 2021 年 6 月 1 日，Facebook 于 2021 年 7 月 15 日处置关联账号网络，Proofpoint 于 2021 年 7 月 28 日披露；同类旧版样本曾于 2020 年 6 月现身公共样本库） · 美国与中东防务产业链（目标为美国航空防务主承包商旗下小型子公司的供应链管理人员，重点波及支持中东地区防务合同的防务工业基础企业及下游供应商）
* **涉事软件与样本**：
  * **攻击组织与关联归因**：`TA456`（与伊朗伊斯兰革命卫队 IRGC 存在松散关联，与 `Tortoiseshell`、`Imperial Kitten` 活动重叠；Facebook 将部分 Tortoiseshell 活动归因于伊朗 IT 公司 `Mahak Rayan Afraz (MRA)`）
  * **虚构社交人设与通信账号**：`"Marcella (Marcy) Flores"`（自称位于英国利物浦，使用个人 Gmail `marcellaflores39@gmail.com` 及已封停的 Facebook / Instagram 账号）
  * **恶意家族**：`LEMPO`（`Liderc` 的升级版纯文本 VBS 信息窃取与主机侦察脚本，文件名为 `Schedule.vbs`）
  * **投递载体与短链**：Microsoft OneDrive 共享链接（`https://1drv.ms/u/...`）投递 `.rar` 压缩包及内含 `.xlsm` 饮食调查表；连通性及外网 IP 探测接口 `showip[.]net`
  * **外传通道与持久化**：Microsoft Collaboration Data Objects (CDO) 通过 SMTPS（端口 465）硬编码凭据外传（2021 年版使用同一个 Yahoo 邮箱自发自收；2020 年版从伪装成能源行业大型科技公司的 Yandex 邮箱外传至 Tutanota 邮箱）；注册表自启动项 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run\Schedule`
  * **样本 SHA-256 哈希**：
    * 饮食调查表 `.rar` 压缩包：`dfddbd09ccea598c4841f1abbc927f1c661d85d4bd9bcb081f7c811212d8a64a`
    * 饮食调查表 `.xlsm` 工作簿：`612bdfb4f6eaf920a7a41fa06de8d99f6ecf6ad147374efa6eb1d5aff91df558`
    * 2021 年 6 月 `LEMPO`（`Schedule.vbs`）：`1534f95f49ddf2ada38561705f901e5938470c1678d6a81f0f4177ba7412ef5b`
    * 2020 年 6 月早期 `LEMPO` 样本：`da65aa439e90d21b2cf53afef6491e7dcdca19dd1bbec50329d53f3d977ee089`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台虚构网红人设与长线私聊建信

* **行为序列与强迫交互**：
  1. 攻击者至少自 2018 年 5 月 30 日起在 Facebook 上传头像运营虚构女性人设 `"Marcella (Marcy) Flores"`（自称身处英国利物浦），专门在社交平台上添加多名公开标注为防务承包商员工的个体为好友，其中包含与英国地理跨度极远的美国航空防务承包商下属小型子公司的一名供应链经理。
  2. 2019 年末起，该虚构账号在社交媒体与目标员工建立好友关系并展开互动；至少自 2020 年 11 月起（持续 8 个月以上），`"Marcella"` 将沟通延伸至企业与个人通信平台及 Gmail 邮件往来，期间持续向受害者发送无害的日常电子邮件、个人照片以及一段带有暧昧挑逗意味但本身不含恶意代码的视频（通过 OneDrive 链接发送），以核实自身“真实性”并稳步积累双方信任与共同话题（如疫情居家饮食）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段社交聊天与早期往来邮件的具体逐字对话内容（仅说明其持续发送无害问候邮件、照片及通过 OneDrive 发送暧昧视频以建立信任）。

#### 阶段 2：借前期日常话题通过邮箱投递 OneDrive 饮食调查表格链接

* **行为序列与强迫交互**：
  1. 2021 年 6 月 1 日 4:01 AM，攻击者沿用长期建立的邮件往来链路，以 `"Marcella Flores <marcellaflores39@gmail.com>"` 向目标防务员工发送主题为 `"Diet Survey"` 的定向钓鱼邮件。
  2. 邮件正文紧扣此前双方聊天话题，谎称这是一份关注疫情居家期间饮食体验的调查问卷，并特意在正文中预先引导受害者下载后点击 Office 界面上的“启用编辑”和“启用内容”按钮以查看完整页面，随后附上 Microsoft OneDrive 分享短链 `https://1drv.ms/u/...`。
  3. 受害者点击 OneDrive 链接后，下载得到一个 `.rar` 压缩包（`dfddbd09...`），解压后得到内含恶意宏的 Excel 文件（`.xlsm`，`612bdfb4...`）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题与正文（Figure 1 原文）】**
> * 主题：`"Diet Survey"`（“饮食调查”）
> * 正文：`"My dear [redacted] This is a diet survey, u should fill out ur experiences esp during the pandemic period at home. Please press enable editting and then enable content to see full page."`（“亲爱的[已脱敏]，这是一份饮食调查，你应该填写一下你在家期间、尤其是疫情时期的体验。请按下‘启用编辑’，然后再点击‘启用内容’以查看完整页面。”）
> * 链接与落款：`https://1drv.ms/u/[redacted]` —— `"Send me soon, Thanks for kindness and ur participation / Cheers / Marcy😉"`（“尽快发给我，感谢你的好意和参与 / 祝好 / Marcy😉”）

![阶段 2 实景（报告原图）：TA456 虚构账号 Marcella Flores 发送的 Diet Survey 诱骗邮件与 OneDrive 链接截图](../assets/report_screenshots/p5_apt/www-proofpoint-com-b5f07543af_2f16ab88.png)

#### 阶段 3：端内假借隐私保护诱导点击“启用内容”解锁宏执行

* **行为序列与强迫交互**：
  1. 受害者双击解压后的 `.xlsm` 工作簿并在 Microsoft Excel 中打开，表格内容伪装为结合过往聊天背景定制的“疫情饮食辅助问卷”。
  2. 工作簿界面提示文件包含受隐私保护的区域，要求用户必须点击安全警告栏上的“启用内容”（Enable Content）才能访问受保护部分的内容，这与邮件正文中 `"press enable editting and then enable content"` 的指引形成内外配合。
  3. 一旦受害者点击启用宏，内嵌 VBA 宏立即在后台创建并隐藏目录 `\Appdata\Perflog`，将核心侦察窃密脚本 `Schedule.vbs`（即 `LEMPO`）写入该目录。
  4. 宏代码同时写入 Windows 注册表启动项，确保受害者每次登录系统时自动拉起 `Schedule.vbs`；此外，该宏自身还包含向 `showip[.]net` 发送 HTTP POST 请求并将响应及 `net use`、`netstat -nao` 结果写入隐藏工作表的冗余侦察逻辑。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（工作簿界面提示）】**
> * `.xlsm` 表格伪装为疫情期间饮食辅助调查文件，在界面中要求用户点击“启用内容”（enable content）以访问文件中受隐私保护的部分（`"requested that the user enable content to access the privacy protected portions of the file"`）。

#### 阶段 4：主机深度侦察、凭据检索、SMTPS 外传与痕跡清理

* **行为序列与强迫交互**：
  1. 持久化落盘的 `Schedule.vbs`（`LEMPO`）执行系统内置 Windows 命令，先向 `%temp%\Logs.txt` 记录日期时间、主机名与用户名、WMIC 系统与环境信息、`SecurityCenter2` 路径下的杀毒软件清单、磁盘驱动器、进程列表、已安装软件及版本、`net user` 账户详情。
  2. 脚本随后通过 `ping` 和 `curl` 依次探测对 Yandex、Google、Yahoo、GitHub、Mailchimp、Mega、ArXiv 和 Twitter 的网络连通性（2020 年旧版仅探测 `ford[.]com`）。
  3. 连通性探测完成后，继续向 `%temp%\Logs.txt` 追加防火墙规则、PowerShell `Get-Process` 进程列表、`ipconfig`、域内主机/用户/计算机与本地组、受信任域、网络共享、ARP 缓存、`tracert`、经由 `showip.net` 获取的外网 IP 以及 `netstat -nao` 网络连接状态。
  4. 脚本将 `Logs.txt` 移动至 `\Perflog` 目录，核验注册表 Run 键是否完好，并使用 `findstr` 搜索本地包含 `"user"`、`"pass"`、`"vpn"` 关键字的文件以匹配潜在账号口令与 VPN 凭据，再将 `Logs.txt` 压缩为 `Logs.zip`。
  5. 最终，`LEMPO` 调用 Windows 内置 Microsoft CDO 组件及硬编码邮箱凭据，通过 SMTPS 465 端口将 `Logs.zip` 外传至攻击者控制的邮箱（2021 年版采用同一个 Yahoo 邮箱自发自收；2020 年版使用伪装为能源行业大型科技公司的 Yandex 邮箱发往 Tutanota 邮箱），外传完成后休眠 30 秒并删除本地 `Logs.txt` 与 `Logs.zip` 以掩盖痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为静默后台执行）。

---

### 真实样本静态逆向与代码对抗特征

* **VBA 宏冗余侦察与隐藏表残留**：`.xlsm` 宏除释放 `Schedule.vbs` 并写入隐藏目录 `\Appdata\Perflog` 及注册表 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run`（键名 `Schedule`，指向 `C:\Users\<username>\AppData\Perflog\Schedule.vbs`）外，还包含通过 HTTP POST 请求 `showip[.]net` 并把外网 IP 响应及 `net use`、`netstat -nao` 输出保存在 `.xlsm` 隐藏工作表（hidden sheet）中的代码，与早期 `Liderc` 家族做法一致。
* **纯文本 VBS 与系统内建工具滥用（LOLBins）**：`LEMPO` 完全以纯文本 Visual Basic Script 编写，不依赖外部二进制远控框架，通过调用 `WMIC`（`os`、`sysaccount`、`environment`、`computer system`）、PowerShell `Get-Process`、`findstr`、`ping`、`curl`、`netstat -nao`、`tracert` 与 `Microsoft CDO`（OLE Messaging / Active Messaging）完成信息收集与加密外传。
* **自清理规避机制**：每次经 SMTPS（TCP 465）发送 `Logs.zip` 后强制休眠 30 秒再删除当日侦察临时文件 `Logs.txt` 和 `Logs.zip`，降低终端留存取证证据的概率。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [I Knew You Were Trouble: TA456 Targets Defense Contractor with Alluring Social Media Persona - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/i-knew-you-were-trouble-ta456-targets-defense-contractor-alluring-social-media)
