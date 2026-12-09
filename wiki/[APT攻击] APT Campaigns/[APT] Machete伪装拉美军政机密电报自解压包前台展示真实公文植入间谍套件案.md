# [APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案

* **攻击类型**：国家级鱼叉式网络钓鱼与水坑攻击（Spearphishing Attachment/Link、Web 假博客挂载恶意 Java Applet、自解压归档包 SFX 障眼诱饵 + 武器化 OLE2 宏文档、Python 多组件间谍后门窃密）
* **活跃时间与地区**：2010 年起启动、2012 年升级基础设施、2018 年 4 月—2019 年 8 月持续活跃（本地实样捕获至 2021 年 4 月 / 2023 年 9 月） · 拉丁美洲为主（委内瑞拉、厄瓜多尔、哥伦比亚、秘鲁、古巴及拉美国家驻俄罗斯使馆、西班牙等；ESET 2019 年 3 月底至 5 月底观测到超过 50 台受害主机活跃连接 C&C 服务器，每周外传数 GB 机密数据，其中超过 75% 的受害主机隶属委内瑞拉政府机构，涵盖军队、教育、警察与外交部门，厄瓜多尔军方亦为重点目标）
* **涉事软件与样本**：
  * **威胁组织与家族名**：Machete（又名 El Machete / APT-C-43；ESET 检测名 `Python/Machete`，卡巴斯基检测名 `Trojan-Spy.Python.Ragua`；关联本地拉美线实样另含 `TA558-LATAM-JS`）
  * **伪装载体与文件名**：
    * 早期 Nullsoft Installer 自解压诱饵包（伪装 PowerPoint 演示文稿，体积超 3 MB）：`Hermosa XXX.pps.rar`（MD5：`df2889df7ac209e7b696733aa6b52af5`、`e486eddffd13bed33e68d6d8d4052270`）、`Hermosa XXX.rar`（MD5：`d6c112d951cb48cab37e5d7ebed2420b`）、`Suntzu.rar`（MD5：`e9b2499b92279669a09fef798af7f45b`）、`El arte de la guerra.rar` / `EL ARTE DE LA GUERRA.exe`（MD5：`b5ada760476ba9a815ca56f12a11d557`）、`Hot brazilian XXX.rar` / `Hot Brazilian XXX.rar`（MD5：`f7e23b876fc887052ac8e2558f0d638`）、`AwgXuBV31pGV.eXe`（MD5：`61d33dc5b257a18eb6514e473c1495fe`）
    * 假冒 Java 更新与 Web 挂载载荷：`Signed_Update.jar`（MD5：`b26d1aec219ce45b2e80769368310471`）、`Java Update.lnk`（指向 `appdata/Jre6/java.exe`）
    * 2018—2019 年 7z SFX / RAR SFX 释放与伪装组件：盗窃自真实军事通信的 `Radiogramas`（无线电密电）PDF / Office 前台诱饵文档、`GoogleCrash.exe`（主调度器）、`Chrome.exe`（数据采集器）、`GoogleUpdate.exe`（C&C 通信组件）、`jer.dll`（AES 加密配置）、计划任务 `Microsoft_up` 与 Google Chrome 伪装计划任务
    * 本地实样文件：`02-RAD-2572.doc`（SHA-256：`813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b`）、`02-RDGMA-0538.doc`（SHA-256：`a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13`）、`ta558.js`（SHA-256：`bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630`）
  * **分发平台与 C&C 域名**：Dropbox、Google Docs 外链托管下载；卡巴斯基披露恶意域名 `java.serveblog.net`、`agaliarept.com`、`frejabe.com`、`grannegral.com`（已被 Kaspersky Sinkhole）、`plushbr.com`、`xmailliwx.com`、`blogwhereyou.com`（已被 Kaspersky Sinkhole）；C&C 默认走 FTP 协议（2019 年新增 HTTP 回退通道）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（基于窃取公文定制的鱼叉邮件及假博客水坑投递）

* **行为序列与强迫交互**：
  1. **早期双轨社会工程投放（2010—2014，Kaspersky 披露）**：Machete（西班牙语母语团队）无视零日漏洞，专门通过两类社工渠道接触情报机构、军方、使馆及政府部门目标——其一是发送携带压缩附件的鱼叉邮件，附件名采用军事典籍或成人/娱乐诱饵（如 `Suntzu.rar`、`El arte de la guerra.rar`、`Hermosa XXX.pps.rar`、`Hot brazilian XXX.rar`）；其二是搭建伪装博客站点，页面嵌入从社会工程学工具包（SET, Social Engineering Toolkit）复制的恶意 HTML/Java 代码片段，引导访问者加载并运行伪装成 Java 应用更新的 `Signed_Update.jar`（`hxxp://name.domain.org/nickname/set/Signed_Update.jar`）。
  2. **2018—2019 军政公文精准定制投放（ESET 披露）**：Machete 运营人员利用此前已失陷机构内窃取到的**真实机密公文**作为当日诱饵，向委内瑞拉及厄瓜多尔军政外交目标点对点发送定制鱼叉邮件。例如 2019 年 5 月 21 日投递的一份自解压 `.zip` 附件，内部捆绑了日期同样为 2019 年 5 月 21 日的委内瑞拉军队真实机密 `Radiogramas`（日常军事无线电通信公文）PDF 文件，并精准套用军方术语、公文编号格式与礼仪措辞。
  3. **2021—2023 年本地实样延续投递**：在 2021 年 4 月 16 日捕获的本地实样中，攻击者延续委内瑞拉/拉美军用无线电密电收发号命名体系，以 `02-RAD-2572.doc`（594,944 字节）和 `02-RDGMA-0538.doc`（610,816 字节）作为邮件附件投递；另在 2023 年 9 月 25 日拉美线（`TA558`）实样中，攻击者针对酒店与旅游业目标投递 473 KB 宽字符脚本附件 `ta558.js`。
* **真实诱骗原话 / 界面文案**：

> **【原始权威报告披露诱饵文件名与军方公文载体（外文原词）】**
> * 2019 年军方日常密电伪装体：`"Radiogramas"`（委内瑞拉军队日常收发的无线电通信公文，攻击者直接复用当天窃得的真实机密 PDF 作为诱饵）
> * 早期鱼叉附件伪装名：`"Hermosa XXX.pps.rar"`（直译：美女 XXX.pps.rar）、`"Suntzu.rar"`（直译：孙子.rar）、`"El arte de la guerra.rar"`（直译：战争艺术.rar）、`"Hot brazilian XXX.rar"`（直译：火辣巴西女郎 XXX.rar）
> * 2021 年本地实样军用电报编号附件名：`"02-RAD-2572.doc"`、`"02-RDGMA-0538.doc"`（`RAD` / `RDGMA` 对应拉美军方无线电密电 `Radiograma` 编号规范）

#### 阶段 2：诱导进入与打开自解压归档 / 宏文档

* **行为序列与强迫交互**：
  1. **鱼叉附件或云盘链接触发**：邮件正文中或附带 `.zip` 自解压压缩包，或附带指向 Dropbox、Google Docs 的外链，诱导收件人下载并解压打开。
  2. **2018—2019 年两段式与单包式演变**：
     * **2018 年 4 月—2019 年 4 月（两段式）**：邮件携带由 `7z SFX Builder` 生成的自解压可执行归档；用户双击运行后，自解压代码将内嵌的 PDF 或 Microsoft Office 诱饵文档解压并直接调用系统默认阅读器打开，同时在后台运行另一个内嵌下载器（同样为自解压文件，内含 `py2exe` 编译的 Python 下载器及加密配置文件，配置指向 Dropbox 或 Google Docs 上的下一阶段 RAR SFX 归档）。
     * **2019 年 5 月起（单包直投）**：Machete 取消中间下载器环节，直接将真实被盗 `Radiogramas` 诱饵文件与完整后门组件打包进同一个 RAR SFX 自解压归档中，减少外联下载环节以降低被拦截概率。
  3. **早期 Nullsoft Installer 自解压与 OLE2 宏文档分支**：在 2010—2014 年早期样本中，`.rar` 解压出的 `.exe`（如 `EL ARTE DE LA GUERRA.exe`）实际为 Nullsoft Installer 自解压安装包，体积超 3 MB（打包了全部 Python 运行库与 PowerPoint 演示文稿），运行后自动播放 PPT 掩护；而在 2021 年 4 月 `02-RAD-2572.doc` / `02-RDGMA-0538.doc` 实样中，受害者双击打开 Word 文档后需点击“启用宏”触发 `AutoOpen` / `Auto_Open` 宏执行链。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（ESET 与 Kaspersky 对自解压前台障眼机制的披露）】**
> * Once the archive is unpacked by the self-extraction code, the extractor opens a PDF or Microsoft Office file that serves as a decoy, and then runs the downloader executable from the archive.（自解压代码解包归档后，先打开作为诱饵的 PDF 或 Microsoft Office 文件，随后运行归档内的下载器可执行文件。）
> * These files display a PowerPoint presentation that installs the malware on the target system once the file is opened.（这些文件在打开后会展示一份 PowerPoint 演示文稿，同时在目标系统上安装恶意软件。）

#### 阶段 3：前台公文障眼交互与后台持久化驻留

* **行为序列与强迫交互**：
  1. **前台展示真实公文消除戒心**：当委内瑞拉或厄瓜多尔军政人员双击打开归档或文档时，屏幕前台立刻呈现出当天刚签发或正在军内流转的真实机密 `Radiograma` PDF 公文（或完整的 PowerPoint 幻灯片），其格式、日期、签章与日常公文完全一致，使受害者深信文件安全无误并专注阅读。
  2. **后台静默释放三核间谍组件与伪装 Chrome 持久化**：在受害者阅读前台公文的同一时刻，RAR SFX 释放器在后台隐藏目录（ESET 披露日志及暂存文件位于 `Winde` 文件夹；Kaspersky 早期记录位于 `appdata/ MicroDes/` 并创建指向 `appdata/Jre6/java.exe` 的 `Java Update.lnk`）静默落地 3 个 `py2exe` 组件和 1 个配置文件 `jer.dll`：
     * **`GoogleCrash.exe`**：核心主控模块，负责调度其余两个组件的运行，并创建伪装成 Google Chrome 的 Windows 计划任务（Windows Task Scheduler，早期任务名为 `Microsoft_up`），实现开机自启与定时唤醒驻留。
     * 2019 年 8 月最新版本中，Machete 进一步将 3 个 `py2exe` 可执行文件改为 6 个独立后门组件，连同原版 Python 2.7 可执行文件及全部依赖库一并封装进自解压归档。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装界面的额外交互提示文案（后台全静默执行，无弹窗）。

#### 阶段 4：窃密、地理位置测绘、双通道外传与物理 USB 摆渡收割

* **行为序列与强迫交互**：
  1. **`Chrome.exe` 全维度情报采集**：
     * **定向文件搜索与加密打包**：遍历本地磁盘及新插入的移动存储设备（通过监听 `WM_DEVICECHANGE` 窗口消息），专门搜刮 Microsoft Office 文档、OpenOffice 文档、备份文件、数据库文件、矢量图、**PGP 私钥/证书文件**，以及军事作战核心资产——**GIS 地理信息系统文件（地形图、导航航线、军事网格定位数据）**，并将浏览器（Chrome、Firefox）书签与保存的账号凭据压缩为 `.zip` 后使用 AES 加密（最新变种改用 Base64 编码）暂存于 `Winde` 目录。
     * **无 GPS 精准物理定位**：调用 `netsh` 命令扫描周边 Wi-Fi 接入点信息，将 Wi-Fi 特征发送至 **Mozilla Location Service API** 换取经纬度坐标，随后自动拼接生成 Google Maps URL，实现对无 GPS 台式机/笔记本的楼宇级精准地理定位。
     * **全天候监控（ESET 与 Kaspersky 综合）**：利用 Python Imaging Library 定时截屏、创建重叠窗口监听键盘事件窃取剪贴板数据、记录击键内容并附带当前活动窗口名称；早期版本亦具备麦克风录音与摄像头拍照能力。
  2. **`GoogleUpdate.exe` 双通道 C&C 外传与远控更新**：
     * 读取 `jer.dll` 中经 Base64 + AES 加密的 C&C 配置（域名、用户名、密码），每 10 分钟定时将窃取的加密文件自动上传至远程 FTP 服务器指定子目录；若 FTP 通道受阻，则切换至 2019 年新增的 HTTP 回退通道外传。
     * 同时从 C&C 服务器拉取攻击者投放的指令文件、更新后的恶意二进制文件及最新配置文件并执行。
  3. **物理介质近源摆渡外传**：若检测到接入的 U 盘等可移动驱动器中存在特定的标记文件，`Chrome.exe` 会将目标主机所有驱动器中收集到的机密文件直接复制到该可移动驱动器，暗示攻击者在目标所在国可能具备物理近源接触能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前台弹窗或界面文案（全程在后台隐蔽运行）。

---

### 真实样本静态逆向与代码对抗特征

1. **多层 Python 源码混淆与加壳演变（ESET 披露）**：
   * **下载器与早期载荷封装**：采用 `7z SFX Builder`（前期）与 `RAR SFX`（后期）构建自解压载体，内嵌 `py2exe` 打包的 Python 二进制（下载器另加 UPX 压缩壳）；2019 年 8 月新版直接打包原版 Python 2.7 解释器及依赖库与 6 个 Python 脚本，规避 `py2exe` 特征。
   * **双层脚本混淆**：早期使用 `pyobfuscate` 对 Python 代码混淆；2018 年 8 月起在 `pyobfuscate` 外层新增 `pyminifier -gzip` 混淆，生成由 `zlib` 压缩并经 `base64` 编码的文本块。
   * **C&C 配置加密**：`jer.dll` 并非标准 PE 动态库，而是存储 Base64 编码 + AES 加密字符串（含 FTP 域名、用户名、密码）的配置文件。
2. **早期 Web 感染 HTML（Kaspersky 披露）**：
   * 伪装博客网页中嵌入直接复制自 **SET（Social Engineering Toolkit）** 的 HTML 代码，通过恶意 `<applet>` / Java 更新诱导页面触发 `Signed_Update.jar` 下载。
3. **本地已归档 Windows 实样字节级逆向特征**：
   * **军政密电宏文档实样 1（`02-RAD-2572.doc`，SHA-256：`813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b`）**：
     * 文件格式：OLE2 复合文档（文件头魔数 `0xd0cf11e0`，体积 `594,944` 字节），首次捕获于 `2021-04-16`。
     * 关键静态字符串：OLE2 底层流检出 `VBE7.DLL`、`AutoOpen`、`Auto_Open`、`WScript.Shell` / `WshShell`，证实打开文档启用宏后自动触发脚本执行引擎落地后续载荷。
   * **军政密电宏文档实样 2（`02-RDGMA-0538.doc`，SHA-256：`a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13`）**：
     * 文件格式：OLE2 复合文档（文件头魔数 `d0cf11e0a1b11ae1`，体积 `610,816` 字节），首次捕获于 `2021-04-16`。
     * 关键静态字符串：宏流中检出 `AutoOpen`、`Set WshShell = CreateObject("WScript.Shell")` 及 `WScript.Shell`，与 `02-RAD-2572.doc` 同属 `02-R*-<4位编号>.doc` 拉美军方电报诱饵命名体系。
   * **关联拉美线 JScript 加载器实样（`ta558.js` / `TA558-LATAM-JS`，SHA-256：`bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630`）**：
     * 文件格式：UTF-16LE（BOM `0xfffe2000`）宽字符编码 `.js` 脚本，体积 `473,646` 字节，首次捕获于 `2023-09-25`，用于面向拉美酒店与旅游业投递 `QuasarRAT`。
     * 对抗与混淆特征：以全宽字符编码规避仅匹配 ASCII 的静态扫描，并构造巴西葡萄牙语俚语变量名（如 `merdacarneirovolei`、`merdavacabarquete`）结合 `new Date().toLocaleString(...)` 包裹巨型解码载荷串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sharpening the Machete: Venezuelan military under attack - ESET Research](https://www.welivesecurity.com/2019/08/05/sharpening-machete-cyberespionage)
  * [El Machete targeted cyberespionage campaign - Kaspersky Securelist](https://securelist.com/el-machete/66108)
* **真实下载样本**：
  * **Machete `02-RAD-2572.doc`**（`2021-04-16` · MalwareBazaar 检索标签 `apt, APT_C_43, doc, Machete`）：SHA-256 `813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b` | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Machete-LATAM-MilitaryDoc_813c8b8b43be_813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.zip`；解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Machete-LATAM-MilitaryDoc_813c8b8b43be5a92.doc`
  * **Machete `02-RDGMA-0538.doc`**（`2021-04-16` · 标签 `Machete-MilitaryMacro-DOC`）：SHA-256 `a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13` | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Machete-MilitaryMacro-DOC_a140a4e60c69_a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip`；解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Machete-MilitaryMacro-DOC_a140a4e60c699dcf.doc`
  * **关联拉美线 TA558 `ta558.js`**（`2023-09-25` · MalwareBazaar 标签 `js, QuasarRAT, TA558`）：SHA-256 `bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630` | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TA558-LATAM-JS_bb543077d798_bb543077d79873ae0ebad6d2f140699b6ce3f6e8a7000f08a5748ff5bde0d630.zip`；解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TA558-LATAM-JS_bb543077d79873ae.js`
