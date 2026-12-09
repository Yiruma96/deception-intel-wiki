# [APT] TA2541投递云盘托管的航空零部件询价与包机行程双扩展名脚本植入AsyncRAT案

* **攻击类型**：网络犯罪集群定向鱼叉式钓鱼与云盘载荷投递（行业定制英文询价/医疗包机邮件 + Google Drive / OneDrive / Discord 云盘外链 + `.pdf.vbs` 双扩展名混淆 VBS 脚本 + `StrReverse` + PowerShell 无文件拉取远程文本载荷部署 `AsyncRAT` 等远控木马）
* **活跃时间与地区**：2017 年 1 月起持续活跃，2021 年 12 月至 2022 年 2 月集中剖析 · 北美、欧洲与中东等全球数千家组织（航空、航天、交通运输、制造业与国防工业） · 单波次投递数百至数千封邮件（极少单次超过 10,000 封），波及数十至数百家机构；2017 年以来累计使用超过 **12 种**商品化与开源远控家族
* **涉事软件与样本**：
  * **双扩展名及主题伪装 VBS 样本**：`Aircrafts PN#_ALT PN#_Desc_&_Qty Details.vbs`（SHA-256: `67250d5e5cb42df505b278e53ae346e7573ba60a06c3daac7ec05f853100e61c`）、`charters details.pdf.vbs`（SHA-256: `ebd7809cacae62bc94dfb8077868f53d53beb0614766213d48f4385ed09c73a6` 及 `4717ee69d28306254b1affa7efc0a50c481c3930025e75366ce93c99505ded96`）、`4Pax Trip Details.pdf.vbs`（SHA-256: `d793f37eb89310ddfc6d0337598c316db0eccda4d30e34143c768235594a169c`）
  * **持久化伪装脚本名**：`SystemFramework64Bits.vbs`、`RemoteFramework64.ps1`、`UserInterfaceLogin.vbs`、`HandlerUpdate64Bits.vbs`、`WindowsCrashReportFix.vbs`、`SystemHardDrive.vbs`
  * **恶意载荷家族**：`AsyncRAT`（当前主力）、`NetWire`、`WSH RAT`、`Parallax`、`Revenge RAT`、`StrRAT`、`Imminent Monitor`、`vjw0rm`、`AgentTesla`
  * **云托管、文本中转与 C2 基础设施**：利用 Google Drive、OneDrive、DiscordApp CDN 投递初始载荷，利用 `paste[.]ee`（如 `https://paste[.]ee/r/01f2w/0`）、Pastetext、Sharetext、GitHub 托管二阶段 PowerShell/PE 文本载荷；DDNS C2 域名（含 `kimjoy`、`h0pe`、`grace` 特征词）包括 `joelthomas[.]linkpc[.]net`、`rick63[.]publicvm[.]com`、`tq744[.]publicvm[.]com`、`bodmas01[.]zapto[.]org`、`bigdips0n[.]publicvm[.]com`、`6001dc[.]ddns[.]net`、`kimjoy[.]ddns[.]net`、`h0pe[.]ddns[.]net`、`e29rava[.]ddns[.]net`、`akconsult[.]ddns[.]net`、`grace5321[.]publicvm[.]com`（常用注册商/托管商：Netdorm、No-IP DDNS、xTom GmbH、Danilenko Artyom）
  * **关联本地实样（同类酒旅航运混淆脚本对照实样）**：`TA558-PRNGPermute-WSF`（`ANIMAL.wsf`，SHA-256: `355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef`，本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TA558-PRNGPermute-WSF_355440683f3a5acf.wsf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（英文航空零配件紧急询价与医疗包机报价邮件）

* **行为序列与强迫交互**：
  1. 自 2017 年 1 月起，威胁集群 TA2541 利用虚拟专用服务器（VPS）持续向北美、欧洲及中东地区的航空、航天、运输、制造与国防企业广泛群发高度行业化的英文钓鱼邮件（受众不限定特定岗位，单波次数百至数千封）。
  2. 不同于追逐时事热点的普通犯罪团伙，TA2541 几乎始终围绕**航班（flight）、飞机（aircraft）、燃油（fuel）、游艇（yacht）、包机（charter）**等运输采购业务词汇构造邮件（仅在 2020 年春季短暂发送过个人防护装备 PPE 与新冠检测试剂盒航空货运主题邮件后迅速回归）。
  3. **案例 A（飞机零部件紧急询价，2022 年 2 月报告披露图 1）**：攻击者伪造 `Abdul Raheem <rfq@quicklinkaviation.com>`（回复地址指向 `goldenfalconaviation@worker.com`），以“紧急询价（URGENT RFQ）”为题发送邮件，要求销售部门针对“附件急需飞机零部件清单”提供最优报价、库存地点及适航标签副本（tag copy），并详细列出接受替代料号（ALT）、PMA 件及需现货直发等逼真行业条款，邮件内嵌貌似 PDF 的云端共享文件 `Aircrafts PN#_ALT PN#_Desc_&_Qty Details.pdf`。
  4. **案例 B（医疗救护包机紧急报价，2021 年 12 月 24 日主题，报告图 2）**：攻击者冒充意大利医疗航空机构 `AeroAmbulanzaWeb <info@aeroambulanza.eu>`（签名含完整企业 Logo 与电话），以“紧急救护航班报价请求（URGENT Ambulance-flight request quote）”为题发送邮件，并特意用红字标出 `NOTE: Stretcher patient, one relative`（担架病患及一名陪护亲属）以制造医疗救援的极度紧迫感，诱导收件人立即点击邮件内的 `Air-Ambulance Flight Details.pdf` 获取航程细节。

![阶段 1 实景（报告原图）：Proofpoint 披露的 TA2541 飞机零部件紧急询价诱饵邮件（含云端共享图标附件 Aircrafts PN#_ALT PN#_Desc_&_Qty Details.pdf）](../assets/report_screenshots/p5_apt/www-proofpoint-com-4aa4eae081_af1d650a.png)

![阶段 1 实景（报告原图）：Proofpoint 披露的 TA2541 紧急医疗救护包机报价诱饵邮件（含红色加粗担架病人备注与 Air-Ambulance Flight Details.pdf 链接）](../assets/report_screenshots/p5_apt/www-proofpoint-com-4aa4eae081_94dce590.png)

* **真实诱骗原话 / 界面文案**：

> **【案例 A：飞机零部件紧急询价邮件全文（英文原文与中文直译）】**
> * 主题：`"URGENT RFQ // Aircraft Parts - REF C190122"`（紧急询价 // 飞机零部件 - 参考号 C190122）
> * 正文：`"Good Day Sales, Please send us your best offer with stock location and tag copy for the attached list of aircraft parts need urgently."`（销售部您好，请针对所附急需飞机零部件清单，向我们发送包含库存地点和标签副本的最优报价。）
> * 条款：`"We accept ALT / We accept PMA, or Alternate Brand ref to Consumables subjected to QC approval. / Prefer stock ready to go. / Looking forward to your soonest reply even if negative"`（我们接受替代件 / 接受 PMA 件或经质检批准的耗材替代品牌 / 优先现货 / 即使无货亦盼尽早回复）
>
> **【案例 B：紧急医疗救护包机报价邮件全文（英文原文与中文直译）】**
> * 主题：`"URGENT Ambulance-flight request quote"`（紧急救护航班报价请求）
> * 正文：`"Dear colleagues, We would like to receive your availability and best offer for the following urgent ambulance-flight as per the attached flight details."`（各位同事，请依据所附航班详情，提供以下紧急救护包机的可用运力及最优报价。）
> * 紧迫备注：`"DATE: 24th December 2021 / NOTE: Stretcher patient, one relative / Looking forward in receiving your best quote options at your earliest possible."`（日期：2021 年 12 月 24 日 / 备注：担架病患及一名亲属 / 盼尽早收到贵方最优报价方案。）

#### 阶段 2：点击受信云盘外链下载双扩展名 VBS 脚本

* **行为序列与强迫交互**：
  1. 早期 TA2541 发送带宏 Word 附件，后全面转向在邮件中嵌入合法公有云服务（主要为 **Google Drive**，偶见 **OneDrive**；2021 年末亦开始使用 **DiscordApp** CDN 压缩包链接或 RAR 内嵌带下载链接的可执行文件）。
  2. 受害者点击邮件中的“PDF 询价单/航程表”云盘图标或链接后，跳转到 Google Drive / OneDrive 下载界面，实际下载到本地的文件是以航空、包机或旅客行程命名的混淆 VBScript（`.vbs`）文件，且普遍采用**`.pdf.vbs` 双扩展名伪装**（如 `charters details.pdf.vbs`、`4Pax Trip Details.pdf.vbs`、`Aircrafts PN#_ALT PN#_Desc_&_Qty Details.vbs`）。
* **真实诱骗原话 / 界面文案**：

> **【Proofpoint 报告对云盘与双扩展名脚本投递的披露原话（英文原文与中文直译）】**
> * `"Proofpoint observed this group using Google Drive URLs in emails that lead to an obfuscated Visual Basic Script (VBS) file."`（Proofpoint 观测到该组织在邮件中使用 Google Drive 链接，引导下载经过混淆的 Visual Basic Script（VBS）文件。）
> * `"the VBS files are usually named to stay consistent with the overall email themes: fight, aircraft, fuel, yacht, charter, etc."`（VBS 文件的命名通常与邮件整体主题保持一致：航班、飞机、燃油、游艇、包机等。）

#### 阶段 3：本地双击执行混淆 VBS 与 `StrReverse` 拉取文本托管载荷

* **行为序列与强迫交互**：
  1. 由于 Windows 默认隐藏已知脚本扩展名 `.vbs`，且文件名贴合当前商务询价上下文，业务人员在本地文件管理器中误认其为 PDF 附件并双击打开。
  2. 双击后，`wscript.exe` 解析运行高度混淆的 VBS 脚本：脚本内部利用 `StrReverse` 字符串反转等混淆手段拼出 PowerShell 指令，并以 `-ExecutionPolicy RemoteSigned` 参数启动 PowerShell。
  3. PowerShell 进程从托管在 `paste[.]ee`（如 `https://paste[.]ee/r/01f2w/0`）、Pastetext、Sharetext 或 GitHub 上的纯文本页面拉取下一阶段编码后的可执行代码或十进制编码的 RUNPE 载荷并直接注入各类 Windows 进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面弹窗文案（脚本静默在后台拉起 PowerShell）。

#### 阶段 4：安全软件探测、多方式持久化与 `AsyncRAT` 远控植入

* **行为序列与强迫交互**：
  1. 载荷通过 WMI 查询受害主机上安装的杀毒软件和防火墙产品信息，尝试关闭系统内置安全防护，并采集主机基础系统信息。
  2. 随后从远端服务器下载并部署最终木马载荷（2021–2022 年主力为开源远程控制木马 **`AsyncRAT`**，同时混用 `NetWire`、`WSH RAT`、`Parallax`、`STRRAT`、`Imminent Monitor`、`vjw0rm` 与 `AgentTesla`），建立与动态域名（DDNS，如 `rick63[.]publicvm[.]com`、`tq744[.]publicvm[.]com`、`bodmas01[.]zapto[.]org`、`grace5321[.]publicvm[.]com`）C2 服务器的连接。
  3. 为确保长期驻留，TA2541 在受害主机执行三种持久化机制中的一种或多种：
     * **启动目录 VBS + 临时目录 PS1**：向 `AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\` 写入仿冒系统组件名的 VBS（如 `SystemFramework64Bits.vbs`、`UserInterfaceLogin.vbs`、`HandlerUpdate64Bits.vbs`、`WindowsCrashReportFix.vbs`、`SystemHardDrive.vbs`），每次开机静默拉起 `%LocalAppData%\Temp\RemoteFramework64.ps1`；
     * **计划任务**：使用 `schtasks` 创建每分钟触发或 XML 定义的定时任务（如名为 `Updates\BQVIiVtepLtz` 或 `Skype`）；
     * **注册表自启键**：写入 `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run\svchost` 或 `...\Run\xubntzl`。

---

### 真实样本静态逆向与代码对抗特征

1. **TA2541 启动目录 VBS 持久化脚本源码（Proofpoint 披露原文）**：
   * 落盘路径：`C:\Users[User]\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\SystemFramework64Bits.vbs`
   ```vbscript
   Set Obj = CreateObject("WScript.Shell")
   Obj.Run "PowerShell -ExecutionPolicy RemoteSigned -File " & "C:\Users\[User]\AppData\Local\Temp\RemoteFramework64.ps1", 0
   ```
2. **TA2541 计划任务与注册表持久化命令（Proofpoint 披露原文）**：
   ```text
   schtasks.exe /Create /TN "Updates\BQVIiVtepLtz" /XML C:\Users\[User]\AppData\Local\Temp\tmp7CF8.tmp
   schtasks /create /sc minute /mo 1 /tn Skype /tr "C:\Users\[Use]\AppData\Roaming\xubntzl.txt"

   Key: HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run\svchost
   Data: C:\Users[User]\AppData\Roaming\server\server.exe
   Key: HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run\xubntzl
   Data: C:\Users\User\AppData\Roaming\xubntzl.txt
   ```
3. **关联酒旅航运同类脚本混淆实样逆向特征（`ANIMAL.wsf` / `35544068`，2023-09-21，已落盘校验）**：
   * 样本归属长期渗透拉美酒旅与航空业的 `TA558`（同样频繁投递 AsyncRAT / RevengeRAT），文件大小 `4,384` 字节，保留微软官方示例标签 `<job id="IncludeExample">`，内置基于线性同余伪随机数生成器（LCG）的字符数组置换密码 `gSp(e)`（在运行时通过确定性两两交换还原整段 JScript 载荷，全文无明文 C2 URL）：
   ```javascript
   <job id='IncludeExample'><script language='JScript'>
   ...
   function gSp(e){
     var g=1349072;
     ...
     k=g*(a+317)+(g%18462);
     m=g*(a+542)+(g%14069);
     ...
     g=(k+m)%7133406;
     return o.join('')
   }
   ```
   * 脚本尾部经变量组合后调用 `mAE(5910)` 并返回 `4749` 完成解码执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TA2541: Threats to Aviation, Aerospace, & Travel | Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/charting-ta2541s-flight)
* **真实下载样本**（来源池：MalwareBazaar，同类酒旅航运混淆脚本对照实样）：
  * `TA558-PRNGPermute-WSF`（`ANIMAL.wsf`）| SHA-256: `355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TA558-PRNGPermute-WSF_355440683f3a_355440683f3a5acfa576e278ae407edf38a17d2350ec5359de49c37b714fe4ef.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TA558-PRNGPermute-WSF_355440683f3a5acf.wsf`
