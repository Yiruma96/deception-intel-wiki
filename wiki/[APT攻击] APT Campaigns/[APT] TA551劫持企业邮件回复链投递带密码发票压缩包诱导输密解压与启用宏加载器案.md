# [APT] TA551劫持企业邮件回复链投递带密码发票压缩包诱导输密解压与启用宏加载器案

* **攻击类型**：商业邮件会话劫持（Email Thread Hijacking）与初始访问代理（Initial Access Broker）多阶段投递（带密码加密 ZIP 压缩包 + 正文解压口令话术 + 诱导启用内容宏 Word 文档 + `IcedID` / `SLIVER` 红队框架及银行木马加载，后续衔接勒索软件）
* **活跃时间与地区**：2016 年起被 Proofpoint 追踪，Unit 42 溯源 2019 年 2 月至 2020 年 11 月连续波次，2021 年 10 月改用 `SLIVER` 攻击 · 英语国家、德国、意大利及日本等企业机构（其中 2020 年 10 月 27 日至 11 月 20 日连续三周专项针对日本用户，11 月 24 日起切回英语受害者） · Unit 42 GitHub 仓库收录 2020 年 7 月中旬至 11 月间 **超过 50 个**攻击波次日志；2020 年 `TA551` 投放的 `IcedID` 植入物曾直接关联 `Maze` 与 `Egregor` 勒索软件事件
* **涉事软件与样本**：
  * **邮件附件压缩包与 Word 宏文档样本**：仿冒发件公司名的 ZIP（`companyname.zip`）或通用名 `info.zip`、`request.zip`；解压后的带宏 `.doc` 样本包括 `Request11.doc`（SHA-256: `3dab8a906b30e1371b9aab1895cd5aef75294b747b7291d5c308bb19fbc5db10`，`157,696` 字节，2019-02-04）、`doc_02.04.doc`（SHA-256: `582213137bebc93192b0429f6687c859f007ef03e6a4c620eada8d98ca5d76ba`，`91,136` 字节，2019-04-02）、`info_10_30.doc`（SHA-256: `10ed909ab789f2a83e4c6590da64a6bdeb245ec9189d038a8887df0dae46df2a`，`269,312` 字节，2019-10-30）、`info_12_18.doc`（SHA-256: `3b28f3b1b589c9a92940999000aa4a01048f2370d03c4da0045aabf61f9e4bb6`，`101,528` 字节，2019-12-17）、`information_03.26.doc`（SHA-256: `62ecc8950e8be104e250304fdc32748fcadaeaa677f7c066be1baa17f940eda8`，`127,757` 字节，2020-03-26）、`docs,04.20.doc`（SHA-256: `bd58160966981dd4b04af8530e3320edbddfc2b83a82b47a76f347d0fb4ca93a`，`61,233` 字节，2020-04-28，同期含 `inquiry_04.20.doc`、`files 04.28.2020.doc`）、`file_05.20.doc`（SHA-256: `3562023ab563fc12d17981a1328f22a3d3e4c358535b9a0c28173a6e4ad869ba`，`74,338` 字节，2020-05-22，同期含 `input_05.20.doc`、`document_05.20.doc`、`deed contract 05.20.doc`）、`order.11.04.2020.doc`（2020-11-04 日本波次）及 2021-10-20 `SLIVER` 波次文档（SHA-256: `b7cc07bfc41e61a89e961dd5826fa2b4d47a85a5b5856d50f9a57667199635b3`）
  * **二阶段安装器与恶意家族**：`TA551`（别名 `Shathak`）先后投放 `Ursnif (Gozi/ISFB)`（EXE SHA-256: `3afc28d4613e359b2f996b91eeb0bbe1a57c7f42d2d4b18e4bb6aa963f58e3ff`、`8c72d5e5cb81f7a7c2b4881aff3be62cdc09caa52f93f9403166af74891c256e`、`9e5008090eaf25c0fe58e220e7a1276e5501279da4bb782f92c90f465f4838cc`、`3a22d206858773b45b56fc53bed5ee4bb8982bb1147aad9c2a7c57ef6c099512`）、`ZLoader (Silent Night)`（DLL SHA-256: `9b281a8220a6098fefe1abd6de4fc126fddfa4f08ed1b90d15c9e0514d77e166`）、`Valak`（DLL SHA-256: `9ce4835ef1842b7407b3c8777a6495ceb1b69dac0c13f7059c2fec1b2c209cb1`、`4468edc18de42e61b64441c75aedcb15d553410d473e77fc8ae31b358acd506a`）、`Qbot`、`Emotet`、`IcedID`（2020 年 7 月起主力直接投放）以及开源红队与对抗模拟框架 `SLIVER`（2021 年 10 月）
  * **载荷投递与 C2 域名/URL**：`gou20lclair[.]band`、`seauj35ywsg[.]com`、`onialisati[.]com`、`vestcheasy[.]com`、`x0fopmxsq5y2oqud[.]com`、`qut6oga5219bf00e[.]com`、`s6oo5atdgmtceep8on[.]com`、`carwaded[.]com`（文档载荷 URL）及 `SLIVER` C2 `hXXp://ruwejo[.]com/upload/admin.jsp`
  * **关联本地实样（同类企业邮件劫持初始访问钓鱼实样）**：`TA577-OctalURI-M365-PDF`（`VOLUPTASW.pdf`，SHA-256: `197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a`，本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/TA577-OctalURI-M365-PDF_197e9e7523f08c0f.pdf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（劫持真实历史邮件会话并附带加密 ZIP 与解压口令）

* **行为序列与强迫交互**：
  1. 攻击者先从此前被感染的 Windows 主机邮件客户端中窃取企业员工真实的历史往来邮件会话（Thread Hijacking），利用这些高度真实的上下文向原邮件通信参与方发起回复式鱼叉攻击。
  2. 伪造邮件沿用原有真实会话主题（例如 2020 年 11 月 4 日针对日本受害者的邮件主题 `Re: 別冊カタログ掲載についての確認とお願い`），在最新一条回复正文中加入一段简短的商务提示，要求收件人使用邮件正文写明的密码打开随附的 ZIP 压缩包。
  3. 附件 ZIP 压缩包的命名紧贴被冒充发件人的公司名（若冒充 `someone@companyname.com`，则附件命名为 `companyname.zip`；2020 年起亦大量使用 `info.zip`、`request.zip` 等通用业务文件名），通过加密压缩阻断企业邮件网关对内部 Word 文档的自动解包扫描。
  4. 密码格式随波次演化：2020 年 5 月采用“三位数字 + 两位字母”格式，2020 年 11 月 4 日日本波次采用 7 位纯数字密码 `4256223`。

![阶段 1 实景（报告原图）：Unit 42 绘制的 2020 年 7 月中旬至 11 月 TA551（Shathak）完整攻击链流程图](../assets/report_screenshots/p5_apt/unit42-paloaltonetworks--32efc19df1_70d5c0db.png)

![阶段 1 实景（报告原图）：2020 年 11 月 4 日针对日本目标的 TA551 会话劫持邮件实景（含 91 KB 加密 ZIP 附件及正文解压密码 4256223）](../assets/report_screenshots/p5_apt/unit42-paloaltonetworks--32efc19df1_f5d566e9.png)

* **真实诱骗原话 / 界面文案**：

> **【2020 年 11 月 4 日日本波次会话劫持邮件全文（日文原文与中文直译，Unit 42 实景图 2）】**
> * 主题：`"Re: 別冊カタログ掲載についての確認とお願い"`（回复：关于特刊目录刊载的确认与请求）
> * 正文：`"おはようございます、 / 添付ファイルのご確認、宜しくお願いいたします / ZIPファイル解凍用パスワード: 4256223 / ありがとう。"`（早上好，请查阅附件文件，拜托了。ZIP 文件解压密码：4256223。谢谢。）
>
> **【Unit 42 对会话劫持机制与口令话术的披露原话（英文原文与中文直译）】**
> * `"The initial lure is an email spoofing an email chain. These email chains are retrieved from email clients on previously infected hosts. The message has an attached ZIP archive and a message informing the user of a password necessary to open the attachment."`（初始诱饵是一封伪造邮件会话链的电子邮件。这些邮件会话提取自先前已被感染主机上的邮件客户端。邮件附带一个 ZIP 压缩包，并包含告知用户打开附件所需密码的提示消息。）

#### 阶段 2：在资源管理器手动输入密码解压商业订单/合同文档

* **行为序列与强迫交互**：
  1. 由于回复邮件上下文来自真实商务合作往来，受害者对发件人与附件保持高度信任，下载并双击打开加密 ZIP 压缩包。
  2. Windows 资源管理器弹出系统自带的密码输入框，提示内部 Word 文档（如 2020 年 11 月 4 日波次中的 `order.11.04.2020.doc`，其余波次为 `docs,04.20.doc`、`deed contract 05.20.doc`、`inquiry_04.20.doc` 等订单、合同、询价单命名）受密码保护。
  3. 受害者照搬邮件正文提供的密码（如 `4256223`）手动键入并点击 `OK` 完成解压，主动绕过了外围静态沙箱检查。

![阶段 2 实景（报告原图）：受害者在 Windows 资源管理器输入邮件内提供的密码解压 order.11.04.2020.doc 界面](../assets/report_screenshots/p5_apt/unit42-paloaltonetworks--32efc19df1_6c9b5829.png)

* **真实诱骗原话 / 界面文案**：

> **【Windows 解压密码弹窗界面文案（英文原文与中文直译，Unit 42 实景图 3）】**
> * `"Password needed"`（需要密码）
> * `"File 'order.11.04.2020.doc' is password protected. Please enter the password in the box below."`（文件 `'order.11.04.2020.doc'` 受密码保护。请在下方输入框中输入密码。）

#### 阶段 3：打开 Word 文档并被诱导点击“启用内容”执行恶意宏

* **行为序列与强迫交互**：
  1. 受害者双击解压后的 `.doc` 文档在 Microsoft Word 中打开，文档模板（如针对日语、英语、德语、意大利语受害者分别定制的对应语言诱饵模板）诱导受害者点击顶部安全警告栏的“启用内容 / 启用宏（Enable Macros）”按钮。
  2. 一旦启用宏，文档内置恶意 VBA 宏立即静默向外网发起 HTTP GET 请求下载二阶段安装器 DLL 或 EXE。
  3. 宏生成的请求 URL 经历了显著对抗演进：
     * **2020 年 10 月 19 日之前**：固定采用 `.php?l=` 路径并以 `.cab` 结尾（如 `GET /docat/hyra.php?l=dybe18.cab`）；
     * **2020 年 10 月 20 日**：短暂切换为 `.php?l=chfon4.ppt&lhe=...`；
     * **2020 年 10 月 27 日至 11 月 24 日**：路径前缀改为英语常规词 `/update/` 或 `/share/`，末尾为 4–6 个小写英文字母加 1–18 的数字（如 `GET /update/JvYqBVMJCxSDX/.../xrei12`、`GET /share/kvNqzh1tF4Y8zyxtL/.../lxnt10`）。
* **真实诱骗原话 / 界面文案**：

> **【Proofpoint 报告转述】**
> * `"When a victim downloads the zipped attachment, they are ultimately directed to a macro-laden Microsoft Word document. If macros are enabled, SLIVER is downloaded."`（当受害者下载压缩附件后，最终会被引导至带有宏的 Microsoft Word 文档；一旦启用宏，即会下载 SLIVER。）

#### 阶段 4：DLL 代理执行、`IcedID`/`SLIVER` 驻留及勒索软件前哨权限收割

* **行为序列与强迫交互**：
  1. 宏脚本下载二阶段安装器 DLL 后，通过系统白程序代理执行（2020 年 11 月前使用 `regsvr32.exe [installer DLL]`，11 月起改为 `rundll32.exe [installer DLL], ShowDialogA -r` 以规避检测）。
  2. 安装器随后通过 HTTPS 拉取核心恶意载荷：
     * **2019 年至 2020 年 7 月初**：依次投放 `Ursnif (Gozi/ISFB)`、`ZLoader (Silent Night)` 与 `Valak`（常继发下载 `IcedID`）；
     * **2020 年 7 月中旬至 11 月**：跳过下载器中间环节，由 Word 宏直接部署 `IcedID`；2020 年 11 月起初始 `IcedID` DLL 的落盘路径与扩展名从 `AppData\Local\Temp\~*.dll` 变更为 `AppData\Local\*.dat`，并创建包含“多触发器（multiple triggers defined）”的计划任务维持持久化；
     * **2021 年 10 月波次（Proofpoint 披露）**：直接投递开源跨平台红队对抗模拟框架 **`SLIVER`**（连接 `hXXp://ruwejo[.]com/upload/admin.jsp`），使攻击者无需依赖二次访问代理即可立即进行令牌操纵、进程注入、持久化和内网横向移动。
  3. 作为长期活跃的**初始访问经纪人（Initial Access Facilitator）**，`TA551` 借助上述植入体窃取企业凭据与内网通道，直接将受害企业转手或协同用于 `Maze`、`Egregor` 等勒索软件攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **TA551 宏请求 URL 模式与加载命令演进特征（Unit 42 披露实证）**：
   * 宏载荷 HTTP GET 路径演化样本：
     ```text
     2020-10-14: GET /docat/hyra.php?l=dybe18.cab
     2020-10-19: GET /biwe_zibofyra/ripy_lani.php?l=qedux18.cab
     2020-10-20: GET /_bxlzcpjlmpxlkzblf_zhlsplspz/wtlmwrqnnxfwgzzlkvzdbvnp_mphdqpggxfljvffj_.php?l=chfon4.ppt&lhe=hcqjvtfezhsogtrdxdfs
     2020-11-04: GET /update/JvYqBVMJCxSDX/nNBk/XhEfjPMvaV_dDFlXqGZNCDTLhTXlPWxEsGjTdzfQBUZCvkBqWOgjo/xrei12
     2020-11-24: GET /share/kvNqzh1tF4Y8zyxtL/HQpK6K42Wr8SP9PLJSqxc5h/ROwPcKsG/dbULREqlb1Kj0_RRT/Dfnj/lxnt10
     ```
   * 安装器 DLL 调用方式切换（2020 年 11 月）：
     ```text
     Old method: regsvr32.exe [installer DLL filename]
     New method: rundll32.exe [installer DLL filename], ShowDialogA -r
     ```
2. **关联本地企业邮件劫持初始访问钓鱼实样逆向特征（`TA577-OctalURI-M365-PDF` / `VOLUPTASW.pdf` / `197e9e75`，2024-04-03，已落盘校验）**：
   * 该 `62,841` 字节 `%PDF-2.0` 实样来自同样以劫持企业邮件回复链投递勒索前哨著称的 `TA577` 团伙。
   * 样本在尾部 `/Annots` 第 9 号对象的 `/URI` 动作中，利用 PDF 规范的八进制字符转义语法对钓鱼链接进行编码以绕过明文 URL 正则提取：
     ```text
     /URI (https\072\057\057loginmlcrosoftonline\056wobilya\056info\057\077OVRZ\075SUO)
     ```
   * 经八进制解码（`\072`=`：`、`\057`=`/`、`\056`=`.`、`\077`=`?`、`\075`=`=`）还原为 `hxxps://loginmlcrosoftonline[.]wobilya[.]info/?OVRZ=SUO`——利用小写字母 `l` 替换 `i` 构造 `loginmlcrosoftonline` 同形字域名，仿冒 Microsoft 365 官方登录页（`login.microsoftonline.com`）窃取企业邮箱与会话凭据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TA551: Email Attack Campaign Switches from Valak to IcedID - Unit 42](https://unit42.paloaltonetworks.com/ta551-shathak-icedid)
  * [Security Brief: TA551 Uses 'SLIVER' Red Team Tool in New Activity - Proofpoint](https://www.proofpoint.com/us/blog/security-briefs/ta551-uses-sliver-red-team-tool-new-activity)
* **真实下载样本**（来源池：MalwareBazaar，同类邮件线程劫持初始访问实样）：
  * `TA577-OctalURI-M365-PDF`（`VOLUPTASW.pdf`）| SHA-256: `197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/TA577-OctalURI-M365-PDF_197e9e7523f0_197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/TA577-OctalURI-M365-PDF_197e9e7523f08c0f.pdf`
