# [APT] Lyceum 利用失陷企业邮箱向中东能源与电信人员投递培训及安全规范 Excel 诱饵部署 DanBot 后门案

* **攻击类型**：APT 鱼叉式网络钓鱼 / 内部账号接管与恶意 Excel 宏投递（密码喷洒/暴力破解接管高管与 HR 邮箱 + 内部发信投递含 `DanDrop` VBA 宏的 Excel 表格 + 基于 DNS/HTTP 隧道的 `DanBot` 后门及后续 C++ 变种 `James`/`Kevin`）
* **活跃时间与地区**：至少自 2018 年 4 月起活跃（2018 年中聚焦南非目标，2019 年 2 月在多引擎在线扫描平台高频测试武器库，2019 年 5 月发起针对中东油气组织的新一轮行动，Sophos/Secureworks 于 2019-08-27 披露；2021 年 Kaspersky 在 Virus Bulletin 31 会议披露其新集群转向突尼斯两家实体）；**南非、中东地区及北非（突尼斯）**涉及国家战略关键基础设施的**油气能源与电信运营商**
* **涉事软件与样本**：
  * **组织别名与关联**：LYCEUM / HEXANE（战术风格接近 COBALT GYPSY/OilRig/APT34 及 COBALT TRINITY/Elfin/APT33，Kaspersky 后续指出其早期诱饵文档代码结构与变量命名亦与关联 OilRig 的 DNSpionage 组织高度相似）
  * **恶意工具链**：
    * `DanDrop`：嵌入 Excel `.xls` 电子表格的 VBA 宏释放器（提取 Base64 编码的 DanBot 并经计划任务安装）
    * `DanBot`：使用 .NET Framework 2.0 编写的 C# 第一阶段 RAT（支持 DNS IPv4 `A` / IPv6 `AAAA` 记录与 HTTP 双信道 C2；已知变种文件名 `AdobeReport.exe`）
    * `kl.ps1`：基于 PowerShell 与 .NET Core 的定制键盘记录器（通过计划任务与 VBScript 部署，Base64 存储窗口标题与击键）
    * `Decrypt-RDCMan.ps1`：源自 PoshC2 渗透框架的脚本，解密 RDCMan 配置文件中的远程桌面服务器与加密凭据
    * `Get-LAPSP.ps1`：借用 PowerShell Empire / PowerView 代码并经 `Invoke-Obfuscation` 混淆的脚本，通过 LDAP 收集 Active Directory 域账号信息
    * **2021 年演进载荷（Kaspersky 披露）**：以 C++ 重写的两款新植入物 **`James`** 与 **`Kevin`**（依据 PDB 路径中反复出现的名称命名，均保留 DNS/HTTP 自定义隧道，并出现无网络通信模块、推测用于隔离内网集群间流量代理的特殊变种）及浏览器凭据窃取 PowerShell 脚本
  * **诱饵文档主题**：2018 年 `"security best practice"` 系列 Excel 表格（含 `"Top 10 Security Practices"` 与 `"The Worst 25 Passwords of 2017"`）、2019 年 5 月多部门培训日程表（首行出现 `"Industrial Systems Control Programming"`）
  * **C2 域名与 IP**：
    * C2 域名：`bsolutions-cloude.com`、`cybersecnet.co.za`、`cybersecnet.org`、`excsrvcdn.com`、`online-analytic.com`、`web-traffic.info`、`web-statistics.info`、`dnscachecloud.com`、`dnscloudservice.com`、`opendnscloud.com`（多在注册数周内投入单次行动，以安全或 Web 技术词汇命名，注册商包括 PublicDomainRegistry.com、Web4Africa、Hosting Concepts B.V.）
    * C2 IP：`164.132.181.82`、`198.50.152.162`、`158.69.187.171`、`104.149.37.44`、`62.113.196.37`、`75.87.185.45`、`144.217.149.61`、`62.113.207.181`、`144.217.156.94`
  * **样本哈希（`AdobeReport.exe` DanBot 变种）**：
    * SHA-256：`10d0d53f5e5f34c424431492fa4ee95eb2fa4fe6327455384cf508c586dd2851`
    * SHA-1：`a8f68c928f82edd8a28c0fd25e207929a7dbce23`
    * MD5：`9df776b9933fbf95e3d462e04729d074`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：密码喷洒接管内部邮箱与高管/HR/IT 定向鱼叉投递

* **行为序列与强迫交互**：
  1. LYCEUM 首先针对目标能源或电信企业暴露在互联网上的企业邮箱及远程访问服务（如 Office 365/Outlook 等）实施**密码喷洒（password spraying）或暴力破解**，窃取初始合法账号凭据。
  2. 攻击者利用已攻陷的企业**内部真实邮箱账号**，向组织内的高管、人力资源（HR）专员以及 IT 运维人员发送高度定向的鱼叉钓鱼邮件，并附上武器化的 Excel（`.xls`）附件。
  3. 由于邮件直接发自企业内部同事或合作伙伴的真实邮箱地址，收件人极易放松戒心打开附件；攻击者亦借此优先控制掌握人员名录的 HR 账号与掌握高权限凭据及拓扑文档的 IT 账号，为后续跨组织鱼叉扩展铺路。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者利用通过密码喷洒或暴力破解获得的已失陷企业内部账号向外发送附带恶意 Excel 附件的鱼叉邮件，专门针对企业高管、HR 人员与 IT 人员（2019 年 5 月样本以涵盖多部门的培训日程表为饵，首项列为 `"Industrial Systems Control Programming"`；2018 年行动则以“安全最佳实践”为主题），利用内部发件人身份显著提高收件人打开附件的概率。

#### 阶段 2：打开行业培训或信息安全规范主题 Excel 诱饵表格

* **行为序列与强迫交互**：
  1. 目标员工从内部邮箱下载并打开附带的 `.xls` 电子表格，表格正文刻意填充符合行业或内部行政语境的真实感内容以掩护恶意宏执行：
     * 在 2018 年多次行动中，表格采用“安全最佳实践（security best practice）”主题，分别展示红字标题 `"Top 10 Security Practices"`（附带反病毒更新、强密码与公共电脑注销等英文安全指引正文）以及黄底黑字表格 `"The Worst 25 Passwords of 2017"`（列举 `123456`、`PW123456`、`qwerty`、`welcome` 等常见弱口令清单）。
     * 在 2019 年 5 月上传至在线查毒库的样本中，表格表面是一份覆盖多部门的培训日程安排，因第一行包含 `"Industrial Systems Control Programming"`（工业系统控制编程）而极易使人误判为直指工控/OT，实则旨在诱骗 HR、高管与 IT 人员查看内部培训计划。
* **真实诱骗原话 / 界面文案**：

> **【2018 年诱饵 Excel 表格界面原文（Figure 3）】**
> * `"Top 10 Security Practices"`（十大安全实践）
> * `"1. & 2. Install anti-virus software and keep all computer software patched. Update operating systems, applications, and antivirus software regularly"`（1.& 2. 安装杀毒软件并为所有计算机软件打补丁。定期更新操作系统、应用程序与杀毒软件）
> * `"3. Use a strong password"`（3. 使用强密码）
> * `"4. Log off public computers"`（4. 注销公共计算机）
> * `"The Worst 25 Passwords of 2017"`（2017 年最差 25 个密码）
>
> **【2019 年 5 月诱饵表格关键词原文】**
> * `"Industrial Systems Control Programming"`（工业系统控制编程——实为覆盖多部门培训日程表的首项内容）

![阶段 2 实景（报告原图）：2018 年 Lyceum 使用的两份“安全最佳实践”主题 Excel 诱饵表格截图——左侧为《十大安全实践》，右侧为《2017 年最差 25 个密码》，表格背后均嵌入用于释放 DanBot 的恶意宏](../assets/report_screenshots/p5_apt/www-sophos-com-b7b4715124_6937a727.png)

#### 阶段 3：触发 `DanDrop` VBA 宏释放并持久化驻留 `DanBot` 后门

* **行为序列与强迫交互**：
  1. 当受害者打开文档并启用宏执行后，内嵌在 Excel 表格中的恶意 VBA 宏 **`DanDrop`** 被触发运行。
  2. `DanDrop` 从武器化文档中提取并 Base64 解码内嵌的 **`DanBot`** 载荷，将其落盘并通过创建 Windows **计划任务（Scheduled Task）** 实现持久化自启动。
  3. 早期 C#/.NET 2.0 编写的 `DanBot` 随即上线并与 C2 服务器（如冒充安全或云服务的 `cybersecnet.org`、`dnscloudservice.com` 等）建立连接，支持通过自定义 DNS 隧道（同时利用 IPv4 `A` 记录与 IPv6 `AAAA` 记录传输数据）或 HTTP 通道接收 `cmd.exe` 任意命令执行与文件上传/下载指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内网凭据收割、键盘记录与跨组织横向扩散（及 C++ 新载荷演进）

* **行为序列与强迫交互**：
  1. 在取得初始访问权限后约 1 小时内，攻击者便通过 `DanBot` 部署后渗透工具集搜集高权限凭据与域内信息：
     * 运行经 `Invoke-Obfuscation` 混淆的 `Get-LAPSP.ps1`，通过 LDAP 枚举 Active Directory 域账号信息；
     * 运行源自 PoshC2 的 `Decrypt-RDCMan.ps1`，解密 RDCMan 配置文件中保存的远程桌面服务器列表与加密登录密码，迅速扩大内网控制面；
     * 通过计划任务与 VBScript 部署定制键盘记录器 `kl.ps1`，持续捕获当前活动窗口标题与用户按键内容并以 Base64 编码回传。
  2. 依托窃取到的 HR/IT 高权限账号与通讯录资料，LYCEUM 在失陷组织内部及关联合作机构之间发动新一轮内部鱼叉钓鱼，形成“攻陷一处邮箱→横向收割更多同行邮箱”的扩散循环（IT 环境立足后亦具备向 OT/工控网络渗透的潜在跳板条件）。
  3. *(2021 年技术演进)*：Kaspersky 披露该组织随后将武器库从 .NET 版 `DanBot` 全面升级为 C++ 编写的 **`James`** 与 **`Kevin`** 两款新植入物（同时保留自定义 DNS/HTTP 隧道与一种无网络模块的内网流量代理变种），并配合浏览器凭据窃取 PowerShell 脚本继续针对突尼斯实体开展行动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`DanBot` 网络协议硬编码拼写错误指纹**：在 Secureworks 分析的所有早期 `DanBot` 样本中，其 HTTP C2 请求头存在固定开发者拼写缺陷：硬编码 `User-Agent` 在操作系统字段后多出一个 `&` 符号，关键元素间缺少空格，且 `Accept-Encoding` 请求头被一致拼写为 **`Accept-Enconding`**（多出一个字母 `n`），成为网络侧精准检测该木马 HTTP 流量的高置信度特征。
* **自定义 DNS 双栈隧道机制**：`DanBot` 及其演进后的 C++ 变种 `James`/`Kevin` 均支持自定义 DNS C2 协议，其中 `DanBot` 的 DNS 信道同时利用 IPv4 `A` 记录与 IPv6 `AAAA` 记录实现数据与指令双向隧道传输。
* **诱饵宏与工具同源演进特征**：
  * `DanDrop` 宏代码在核心功能保持稳定的同时持续迭代混淆与重构；Kaspersky 进一步指出其历史诱饵文档与曾关联 OilRig 的 **DNSpionage** 组织在代码结构与变量命名选择上存在显著同源特征。
  * 键盘记录器 `kl.ps1` 结合 PowerShell 与 .NET Core 机制，经由计划任务 + VBScript 隐蔽拉起，捕获窗口标题与击键序列。
  * 攻击者在 2019 年 2 月密集借助多引擎在线恶意软件扫描服务验证载荷免杀效果后，才于 2019 年 5 月正式投放中东行动。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lyceum Takes Center Stage in Middle East Campaign - Sophos X-Ops](https://www.sophos.com/en-us/blog/lyceum-takes-center-stage-in-middle-east-campaign)
  * [Lyceum group reborn: new shark in the Middle East - Kaspersky Securelist](https://securelist.com/lyceum-group-reborn/104586)
