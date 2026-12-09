# [事件] AsyncRAT与VenomRAT 滥用TryCloudflare隧道投递及2025主嫌落网案

* **攻击类型**：恶意电子邮件钓鱼 / ClickFix 假验证码与云隧道 WebDAV 远程载荷投递
* **活跃时间与地区**：2022 年 – 2026 年 1 月（2024 年中至 2025 年夏 VenomRAT 活动高峰，2025 年 11 月 13 日 Operation Endgame 在希腊逮捕 VenomRAT 开发者并查封基础设施，2025 年 9 月后未再观测到 VenomRAT 活动）· 波及拉丁美洲（葡语/西语目标）、西欧、北美（尤以酒店接待与航空行业为重）及德语企业用户（Windows）· 定量指标：TA558 占 2022 年以来 Proofpoint 监测 VenomRAT 活动的 58%，未归因团伙占 31%，TA2541 占 11%；VenomRAT 活动于 2024 年 12 月达单月 17 起峰值、2025 年 4 月达 14 起；TA558 与 TA2541 单轮邮件投放通常 ≤ 1,000 封；Operation Endgame 多轮打击使邮件投递类初始访问载荷占比由 2023 年 2 月的 17% 降至 2025 年 9 月的 1%。
* **涉事软件与样本**：关联团伙为 TA558（自 2018 年起活跃）、TA2541 及未归因多阶段 AsyncRAT 团伙；恶意家族包括 VenomRAT（基于开源 Quasar RAT 衍生，含远控与部分勒索组件）、AsyncRAT（Donut 封装 Shellcode `new.bin`）、Remcos RAT、XWorm；查封的 VenomRAT 基础设施包括 `remotesystem[.]in`（推广分发域）与 `venomlicense[.]com`（授权域）；滥用服务与隧道域名包括 Dropbox（`dl[.]dropboxusercontent[.]com`）、GitHub、TryCloudflare 免费隧道（`plus-condos-thy-redeem.trycloudflare[.]com`、`owners-insertion-rentals-pursuit.trycloudflare[.]com`、`strength-blind-bristol-ten.trycloudflare[.]com`、`syracuse-seeks-wilson-row.trycloudflare[.]com`、`citysearch-packed-bacterial-receptors.trycloudflare[.]com`，关联中转节点 `87[.]106[.]191[.]217:5380` 与 `104[.]16[.]230[.]132:443`）；关键诱饵与载荷文件包括 `Rechnung zu Auftrag W19248960825.pdf.zip`、`Rechnung-zu-Auftrag-W19248960825.pdf.url`、`as.wsh`、`wa.wsh`、`anc.wsf`、`vio.bat`、`xeno.bat`、`ahke.bat`、`olsm.bat`、合法便携版 Python 3.14.0（`python-3.14.0-embed-amd64.zip` / `p.zip`）、APC 注入脚本 `ne.py`、密钥文件 `a.txt`、邮件搜集清单 `email_verify_20251110113314.txt`，以及同隧道服务器共用的假 CAPTCHA 页面 `new.html` / `we.html` 与遍历快捷方式 `ab.lnk`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业订单/投诉邮件钓鱼与云盘压缩包投递

* **行为序列与强迫交互**：
  1. **行业定制化邮件触达**：
     * **TA558 / TA2541（VenomRAT 链）**：以每轮不超过 1,000 封的低频规模精准投放，TA558 使用葡语、西语及英语伪造投诉网站通知（2025 年 8 月），主要投向拉美、西欧与北美酒店旅游企业；TA2541 则冒充航空包机公司（2025 年 4 月）定向打击北美和欧洲航空企业。
     * **多阶段 AsyncRAT 链**：通过企业邮箱（`Outlook.exe`）发送伪造德语订单发票的诱饵邮件，内嵌合法 Dropbox 分享链接，引导受害者通过 Edge 浏览器下载名为 `Rechnung zu Auftrag W19248960825.pdf.zip` 的压缩包。
  2. **双扩展名伪装文件欺骗点击**：解压后暴露互联网快捷方式 `Rechnung-zu-Auftrag-W19248960825.pdf.url`（隐藏 `.url` 真实后缀伪装成 PDF 文档）；另一复用同一云隧道的分支则在网页中投放扩展名伪装成 PDF 的 JavaScript 下载件，或借助 Dropbox 404 跳转页面掩人耳目。
* **真实诱骗原话 / 界面文案**：

> **【德语商业发票诱饵文件名（Trend Micro）】**
> * `"Rechnung zu Auftrag W19248960825.pdf.zip"`（德语直译：订单 W19248960825 发票）
>
> **【原文转述话术（Proofpoint）】**
> * TA558 冒充消费者投诉网站发送包含外链的葡语/西语/英语通知邮件；TA2541 冒充航空包机公司发送业务联络邮件，诱导收件人点击链接获取所谓业务文件。

![阶段 1 实景（报告原图）：2022 年 10 月至 2025 年 9 月 VenomRAT 恶意邮件活动月度趋势图](../assets/report_screenshots/p4_cf/www-proofpoint-com-72d572e53e_1fe22ed8.png)

![阶段 1 实景（报告原图）：VenomRAT 主要分发团伙占比分布（TA558 58%、未归因 31%、TA2541 11%）](../assets/report_screenshots/p4_cf/www-proofpoint-com-72d572e53e_3713305c.png)

---

#### 阶段 2：TryCloudflare 临时隧道挂载与真文档/假验证码掩护

* **行为序列与强迫交互**：
  1. **拉起本地 WebDAV 与隐藏脚本**：受害者双击 `.pdf.url` 快捷方式后，系统自动唤起 `svchost.exe` 启动 WebClient 服务，并由 `rundll32.exe` 调用 `davclnt.dll` 的 `DavSetCookie` 函数连接攻击者创建的免费 `trycloudflare[.]com` 临时隧道（SSL 加密挂载 `DavWWWRoot`），经 `wscript.exe` 执行远程脚本 `as.wsh` 及二阶段 `anc.wsf`。
  2. **同台隧道复用假人机验证（ClickFix 变体）**：在同台 TryCloudflare 隧道服务器上，Trend Micro 还发现 `myfile.tar\new.html` 与 `we.html` 等共享诱饵页面，展示伪造 CAPTCHA 验证界面诱导用户复制命令行在本地执行，并在完成后打开 GitHub 托管的空白 PDF 作为视觉掩护。
  3. **拉取合规官网 PDF 麻痹受害者**：在 AsyncRAT 主链中，`anc.wsf` 将 `vio.bat` 与 `xeno.bat` 落地至 `%TEMP%`；`xeno.bat` 随即将 `msedge.exe` 定向打开德国工商会（`ihk[.]de`）官网托管的真实合规发票样张 `rechnung-kleinunternehmer-data.pdf`，让受害者误以为刚刚打开的就是一份正常业务 PDF。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Trend Micro）】**
> * 共享隧道内的 `new.html` 假 CAPTCHA 页面指示受害者复制命令行指令并在本地终端运行，同时拉起 GitHub 托管的空白 PDF 假装正常打开文档；`xeno.bat` 则直接调起 `ihk[.]de` 的真实 PDF 文件掩盖后台安装动作。

---

#### 阶段 3：合法 Python 环境部署与启动项持久化

* **行为序列与强迫交互**：
  1. **官方嵌入式 Python 落盘**：`vio.bat` 与 `xeno.bat` 在隐藏窗口下调用 PowerShell 从官方站点 `python.org` 下载合法便携版 `python-3.14.0-embed-amd64.zip`（保存为 `%TEMP%\p.zip`）并解压至 `%LOCALAPPDATA%\z1man`；部分变体则改用 `net use Q:` 直接映射远程 TryCloudflare WebDAV 盘，将完整 Python 运行环境拷贝至 `%LOCALAPPDATA%\Microsoft\SystemCache25`。
  2. **VenomRAT 邮件链等效执行**：在 TA558 / TA2541 链路中，恶意 URL 引导下载并运行 JavaScript 文件，同样借助 WSH 派生 PowerShell 下载并加载 VenomRAT 可执行体。
  3. **多文件启动目录驻留**：批处理脚本另从隧道下载 `ahke.bat` 与 `olsm.bat` 写入当前用户的 Windows 启动目录（`Startup`），确保每次系统重启或用户登录时自动以本地部署的 Python 解释器重新唤醒远控链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的施害方交互文案（全程以后台隐藏窗口或最小化命令窗静默完成）。

---

#### 阶段 4：合法进程 APC 注入、远控窃密与执法打击收场

* **行为序列与强迫交互**：
  1. **多态 APC 注入正常系统进程**：批处理调用刚部署的合法 `python.exe` 运行 `ne.py` 并传入解密密钥文件 `a.txt` 与加密载荷 `new.bin`（基于 Donut 生成的位置无关 Shellcode），通过多态异步过程调用（Polymorphic APC）技术直接注入正在运行的 `explorer.exe` 内存空间执行 AsyncRAT（同服务器 `ab`、`ow`、`vb` 子目录还托管了其他多套不同后门载荷）。
  2. **端侧监视与信息回传**：AsyncRAT 与 VenomRAT 建立加密远控信道后，执行键盘记录、屏幕截图、远程命令执行与横向渗透，并在隧道服务端留存有类似 `email_verify_20251110113314.txt` 的疑似失陷主机邮箱收集清单。
  3. **2025 年执法收网与家族替代**：2025 年 11 月 13 日，美欧执法机构在 **Operation Endgame** 行动中查封 VenomRAT 营销及授权核心域名 `remotesystem[.]in` 与 `venomlicense[.]com`，并在希腊逮捕 VenomRAT 开发者；自 2025 年 9 月后未再监测到 VenomRAT 新发活动，TA558 随之转投 Remcos RAT 与 XWorm。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的施害方交互文案。

---

### 真实样本静态逆向与代码对抗特征

* **“白环境+隐蔽隧道”抗检测链路**：
  * **免费云隧道掩护与 WebDAV 无接触投递**：放弃传统高危附件直发，采用 `.pdf.url` 快捷方式触发 Windows 原生 `WebClient`（`svchost.exe`）与 `davclnt.dll,DavSetCookie` 通过 HTTPS 挂载 `trycloudflare[.]com` 隧道中的 `DavWWWRoot` 目录，使初期网络流量混入 Cloudflare 可信 CDN 节点；部分样本另辅以 `ab.lnk` 目录遍历写法（`..\..\..\%system%\calc.exe` 混淆指向 `new.bat`）。
  * **AMSI 暴露的脚本调度时序**：Trend Micro 捕获的 AMSI 遥测揭示 `anc.wsf` 借助 `IWshShell3` 与 `IFileSystem3` 依次复制 `vio.bat` / `xeno.bat` 并交替采用隐藏窗口（参数 `0`）与最小化窗口（`cmd /c start /MIN`）间隔 1–3 秒延迟执行，以合法官源 Python 压缩包替代自打包恶意 EXE，降低二进制落地静态拦截率。
* **内存注入与运维瑕疵特征**：
  * **模块化加密 Shellcode + Python APC 注入**：`ne.py` 负责解析命令行参数指定载荷输入、密钥文件、压缩选项及目标进程（默认 `explorer.exe`），从 `a.txt` 读取密钥在内存还原 Donut 封装的 `new.bin` 并实施 APC 注入，全程避免 AsyncRAT 明文 PE 文件落盘。
  * **隧道多案复用与脚本硬编码失误**：同一 TryCloudflare 隧道实例在被封禁前常跨多起攻击复用（兼含伪造 CAPTCHA ClickFix 与传统快捷方式链路）；同时持久化脚本暴露出复制粘贴拼装痕迹——`ahke.bat` 检测安装目录 `z1man` 可正常触发，而并发写入的 `olsm.bat` 硬编码检查不存在的 `qo1man` 目录导致启动报错失效。
* **防御与检测要点（原则性缓解）**：
  * 在邮件网关与端点策略中阻断或高危隔离 `.url` 互联网快捷方式及含双扩展名（`.pdf.url`、`.pdf.zip`）的压缩包，禁止用户态通过 `WebClient` 服务向非企业白名单域名发起 WebDAV 挂载与 `trycloudflare[.]com` 等临时隧道通信。
  * 限制从用户临时目录或 `%LOCALAPPDATA%` 非标准路径启动脚本及自解压 Python 运行时，重点检测 `explorer.exe` 遭受 `python.exe` 跨进程 APC 注入与启动目录（`Startup`）异常 `.bat` 写入行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Security brief: VenomRAT is defanged - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/security-brief-venomrat-defanged)
  * [Analyzing a Multi-Stage AsyncRAT Campaign via MDR - Trend Micro (2026-01)](https://www.trendmicro.com/en/research/26/a/analyzing-a-a-multi-stage-asyncrat-campaign-via-mdr.html)
