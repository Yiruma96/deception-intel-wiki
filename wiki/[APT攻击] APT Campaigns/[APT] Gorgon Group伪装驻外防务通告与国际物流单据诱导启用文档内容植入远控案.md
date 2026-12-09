# [APT] Gorgon Group伪装驻外防务通告与国际物流单据诱导启用文档内容植入远控案

* **攻击类型**：鱼叉式网络钓鱼与恶意垃圾邮件（Spear Phishing & Malspam）· 办公文档宏/OLE2Link 远程模板利用（CVE-2017-0199）+ 前台新闻掩护文档诱骗
* **活跃时间与地区**：2018 年 2 月至 5 月（核心定向攻击集中于 3 月、4 月下旬及 5 月上旬，部分成员可追溯至 2016–2017 年）· 英国、西班牙、俄罗斯、美国驻巴基斯坦政府/外交机构（定向攻击）及全球多行业（网络犯罪）· 披露定量指标：犯罪类 Bitly 短链累计点击 132,840 次；定向攻击 Bitly 点击中巴基斯坦占 410 次（39%）、美国占 194 次（19%）；单个共用域名 `stevemike-fireforce[.]info` 在 2018 年 4 月 1 日至 5 月 30 日期间涉及超 2,300 封初始钓鱼邮件及 19 份诱饵文档
* **涉事软件与样本**：
  * **伪装载体与文件名**：
    * 犯罪类邮件常见诱饵：`SWIFT {Date}.doc`、`SWIFT COPY.doc`、`PURCHASE ORDER {Random Value}.doc`、`DHL_RECEIPT {Random Value}.doc`、`SHIPPING RECEIPT {Date}.doc`
    * 定向攻击常见诱饵：`Liberation Freedom Fighter.xlam`、`NSC details of participants.xlam`、`Raw Sect Vikram report on Pak Army Confidential.doc`、`USA Immagration Policy for Families.ppam`、`CV FM.doc`、`Sukhoi35 deal report.doc`、`Nominal Roll.doc`、`Press Release 17 April.doc`、`Afghan Blast report by ISI.doc`、`Rigging in Pakistan Senate.doc`、`Afghan Terrorist group report.doc`
  * **恶意家族**：NanoCore RAT、RemcosRAT、QuasarRAT、NjRAT、RevengeRAT、LokiBot
  * **投递短链与 C2 基础设施**：利用 Bitly、t2m[.]io 短链；关联域名 `stevemike-fireforce[.]info`、`stemtopx[.]com`、`umarguzardijye[.]com`（IP `91[.]234[.]99[.]206`，同 IP 关联 `fudpages[.]ru`、`fudpage[.]ru`）、`lokipanelhostingpanel[.]gq`、`onedrivenet[.]xyz`、`fast-cargo[.]com`、`asaigoldenrice[.]com`、`acorn-paper[.]com`、`panelonetwothree[.]ml`、`diamondfoxpanel[.]ml`、`0-day[.]us`、`zupaservices[.]info`、`brevini-france[.]cf`、`stevemikeforce[.]com`、`guelphupholstery[.]com`；NanoCore RAT C2 为 `115.186.136[.]237:6666`
  * **关键 SHA-256 哈希**：
    * `446e1c80102c8b9662d66d44525cb9f519369061b02446e0d4cd30cd26d79a25`（fudpages 投递之 Word 文档）
    * `84ed59953f57f5927b9843f35ca3c325155d5210824d3b79b060755827b51f72`（第一阶段载荷 `1.exe`）
    * `649e3922ec53d5b195ed23aac08148faeb561f47e891b1e6ff60a2a9df4fea17`（嵌入 VBScript `khm.vbs`）
    * `690fc694b0840dbabb462ae46eb836777420b3354e53a6944a2e169b965b0bec`（最终释放器 `1s.exe`）
    * `5e805a88294f6d25d55103d19d13e798e01ad70e6b89e9c58db5d468cc63b3d5`（解密后的 NanoCore RAT）
    * `4e4967e3d39256049bc1054b966e5c609245fd3b2a934fda5cd1885526d8221e`（`stemtopx[.]com/work/1.doc`）、`d2f58b08f8abfe5055f3c1f0b8d991dfe1deb62807a5336b134ce2fb36d7284`（`3.exe`）、`db4d8d931f1b979cf32d311f9b03e851d3283b4f7e86252730247da25cf9f093`（`2.exe`）、`4c6e3d8fdb2394edffe4a5bc45a238749e929301efa8bcfa3a247b1ab68eac54`（`1.exe`）、`81de431987304676134138705fc1c21188ad7f27edf6b77a6551aa693194485e`（`20.exe` / `1s.exe`）、`26151f1e24bc97532e49013fbe04919de1f51e346dba1f10ce2e389160f2fb9d`（`new/3.exe`）、`a100ce0a67c5890bcc38d2b6e30f9164dfe266126ec40a2fd7eb8e941dc7d025`（`new/2.exe`）、`806098afc2148dabb838d2b6e30f9164dfe266126ec40a2fd7eb8e941dc7d025`（`work/doc/20.doc`）、`bf37d6cb393b440f790ad2b333624fde079e10bfaeb44d65188e3ccc551c982f`（`work/k/1.docx`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（冒充军政高层与国际物流发信）

* **行为序列与强迫交互**：
  1. 攻击团伙（包括 `Subaat`、`fudpages` 等活跃于巴基斯坦线上身份的成员）使用同一套分发基础设施并行开展大规模恶意垃圾邮件与定向鱼叉攻击。
  2. 在常规网络犯罪场景中，攻击者投递大量伪装成国际贸易采购订单（Purchase Order）、SWIFT 银行汇款回执及 DHL 国际货运单据的恶意邮件。
  3. 在针对驻巴基斯坦的英、美、俄、西四国政府与外交机构的定向攻击中，攻击者多使用 Gmail 账号冒充巴基斯坦军方中校等知名军政人士发信，邮件主题高度聚焦军事采购、恐怖组织情报、大使馆外交活动及政局动态。
* **真实诱骗原话 / 界面文案**：

> **【定向鱼叉邮件真实主题原话】**
> * `"Acting FOREIGN Minister of Pakistan"`（巴基斯坦代理外交部长）
> * `"Invitation to lady wives of H.E. Ambassador/High Commissioner from lady wife of H.E. High Commissioner of Bangladesh"`（孟加拉国高级专员夫人致各国大使/高级专员夫人邀请函）
> * `"Pakistan eying Sukhoi-35 fighter planes as part of defense deal from Russia 2018.143"`（巴基斯坦拟将苏-35战机纳入对俄防务协议 2018.143）
> * `"PG COURSE IN 2018-2021 BATCH India Bangladesh and Pakistan"`（2018–2021 届印孟巴研究生课程）
> * `"Press Release on Observance of Historic Mujibnogor Dibosh by Pakistan Mission on 17 April 2018"`（2018 年 4 月 17 日巴基斯坦使团纪念历史性穆吉布纳加尔日新闻稿）
> * `"Afghan Bomb Blast report by ISI"`（三军情报局关于阿富汗炸弹袭击的报告）
> * `"USAJOBS Daily Saved Search Results for New GS15 for 3/30/2018"`（2018 年 3 月 30 日 USAJOBS GS15 职位每日订阅检索结果）
> * `"How Rigging take place in Senate Elections in Pakistan"`（巴基斯坦参议院选举舞弊方式）
> * `"Afghan Terrorist group details ISI Restricted113"`（三军情报局机密：阿富汗恐怖组织详情 Restricted113）
> * `"1971 Liberation War Freedom Fighters in Pakistan Army Custody Database"`（巴基斯坦陆军羁押的 1971 年解放战争自由战士数据库）

#### 阶段 2：诱导打开与安全机制绕过（诱骗启用宏与远程对象）

* **行为序列与强迫交互**：
  1. 受害者打开随信附带或通过短链下载的 Office 诱饵文档（`.doc`、`.xlam`、`.ppam`）。
  2. 部分初始文档内嵌轻量级 `OLE2Link` 对象或利用 CVE-2017-0199，指向 Bitly / t2m[.]io 短链以跳转加载远程文档或载荷；Bitly 自定义短链名常伪装为正在加载的提示词（如 `LoadingPleaseWait`、`DocumentIsLoadingPleasewait`）。
  3. 当用户打开含恶意宏的交付文档（如以 `"1971 Liberation War Freedom Fighters in Pakistan ArmyCustody Database98"` 为诱饵的 `.xlam` 样本）并点击 Office 顶部「启用内容」安全栏后，宏代码立即启动后台下载并试图清除防护屏障：批量终止 Word、Excel、Publisher、PowerPoint 及 Windows Defender 进程、清空 Defender 特征定义，并修改注册表关闭 Office 11.0 至 16.0 各版本的 `VBAWarnings` 与 `ProtectedView` 防护。
* **真实诱骗原话 / 界面文案**：

> **【短链伪装路径及附件诱饵文案】**
> * 短链路径伪装词：`"bit[.]ly/DocumentIsLoadingPleasewait"`（文档正在加载请稍候）、`"bit[.]ly/PleaseWaitLoading"`（请稍候正在加载）、`"bit[.]ly/paymentsuae"`（阿联酋付款单据）
> * 附带新闻/政局诱饵文档标题：`"Top civil-military body rejects Nawaz’s controversial statement on Mumbai attacks"`（最高文武决策机构驳斥纳瓦兹关于孟买袭击的争议言论）

#### 阶段 3：端内多层载荷投递与前台新闻掩护（降低受害者怀疑）

* **行为序列与强迫交互**：
  1. 宏首先从远程服务器拉取第一阶段 .NET 下载器木马并落盘执行，随后该木马在内存中解密加载内嵌的 .NET 装配体（包含注入器与下载器模块）。
  2. 注入器将下载器注入系统白名单进程（`cvtres.exe` 或 `MSBuild.exe`）内存空间，释放并执行嵌入式 VBScript（`khm.vbs`）。
  3. `khm.vbs` 在后台下载并启动最终释放器 `1s.exe`（落盘为 `%PUBLIC%\svchost32.exe`）的同时，从同一服务器下载正常时政新闻文档 `1.docx`（落盘为 `%PUBLIC%\svchost32.docx`）并在前台自动打开展示。
  4. 受害者看到与当前热点新闻或政局话题一致的图文文档正常弹出，从而误以为附件本身安全无害、不再怀疑后台异常退出或卡顿现象。
* **真实诱骗原话 / 界面文案**：

> **【原文披露的掩护文档诱导机制】**
> * `"The infection process not only downloads and executes a payload, but it also downloads and opens a decoy document to lower the recipient's suspicions of the entire process."`（感染流程不仅会下载并执行恶意载荷，还会同时下载并打开一份诱饵文档，以降低收件人对整个异常过程的怀疑。）

#### 阶段 4：窃密、远控驻留与多家族收割

* **行为序列与强迫交互**：
  1. 前台诱饵文档展示的同时，最终释放器在后台从资源节解密出 NanoCore RAT（或同类定向/犯罪载荷 RemcosRAT、QuasarRAT、NjRAT、RevengeRAT、LokiBot）。
  2. 远控木马回连 C2 服务器（如 NanoCore 回连 `115.186.136[.]237:6666`），建立持久化控制通道，窃取浏览器存储凭据、加密货币钱包及涉密文档资料。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **开源代码嫁接与死分支流控制**：
  * 第一阶段下载器（`84ed59953f57f5927b9843f35ca3c325155d5210824d3b79b060755827b51f72`）基于开源 VB.NET 工具 `"Sales System Application"`（`a1vbcode[.]com/app-2999.asp`）源码改造，最终 NanoCore 释放器（`690fc694b0840dbabb462ae46eb836777420b3354e53a6944a2e169b965b0bec`）基于 `"Saransh Email System"`（`a1vbcode[.]com/app-4601.asp`）源码改造。
  * 恶意作者保留合法 GUI 类结构作为伪装，在初始化方法 `ETransaksi.Speed` / `Form1.Speed` 中设置恒假条件分支（如 `5 > 155`），使程序跳过原有合法界面逻辑，转而通过 `NewLateBinding.LateCall` 调用随机命名方法链（`diomadnfagaghagh` -> `fjcsERIfjfiojsGHIsdifjksi` -> `gsgjIDJIGJIGJIGJIFDOSpl` -> `FJaioefgkaoeK`），并在末尾调用 `ProjectData.EndApp()` 提前终止宿主界面。
* **多字节 XOR 资源解密与多层嵌入加载**：
  * `ETransaksi.FJaioefgkaoeK` / `Form1.FJaioefgkaoeK` 使用 16 字节固定密钥对内嵌资源 `fgjfaieSDFAOKEfj.GSrdofjksrgj`（或 `GSrdofjksrgj`）执行 XOR 解密，在内存中加载下一阶段 .NET 程序集。
  * 中间载荷内置构建器配置项（包括未启用的 `BINDERON` 与 `%STARTUPON%` 自启释放逻辑，指向 `%APPDATA%\Microsoft\Windows\DsvHelper\` 与 `RunOnce` 注册表项），实际启用资源 `R`（导出函数 `RPe.Test.Work`）与资源 `M`（VB2Exe 打包的下载脚本）。
* **防护削弱与合法进程注入架构**：
  * 宏阶段通过命令行终止常见 Office 与 Windows Defender 相关进程并尝试清理本地特征定义，同时修改 `HKCU\Software\Microsoft\Office\<11.0–16.0>\<Word|Excel|PowerPoint|publisher>\Security\` 下的 `VBAWarnings` 与 `ProtectedView` 键值以降低后续文档打开告警。
  * 内存加载阶段采用进程镂空（Process Hollowing）机制，将内嵌下载器模块注入合法 `.NET` 工具进程 `cvtres.exe` 或 `MSBuild.exe` 内存空间运行，规避基于静态可疑可执行文件的终端检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Gorgon Group: Slithering Between Nation State and Cybercrime - Unit 42](https://unit42.paloaltonetworks.com/unit42-gorgon-group-slithering-nation-state-cybercrime)
