# [APT] SideCopy利用虚构社交账号与防务公文快捷方式诱导双击植入ActionRAT远控案

* **攻击类型**：APT 社交平台桃色诱捕与定向鱼叉攻击（虚构女性社交账号 / 军政公文诱饵 + 快捷方式 LNK / Microsoft Publisher 宏文档 / 特洛伊化图片查看器 `3DViewer.exe` + 白程序 `credwiz.exe`/`credbiz.exe` DLL 侧加载植入 `ActionRAT`、`AllaKore` 与 `AuTo Stealer`）
* **活跃时间与地区**：2019 年至 2023 年 11 月（2021 年 7 月 Cisco Talos 披露武器库扩展、2021 年 8 月 Facebook 处置阿富汗桃色诱捕账号、2021 年 12 月 Malwarebytes 披露阿富汗及印度受害实情与 `AuTo Stealer`） · 阿富汗（喀布尔政府机构）、印度及巴基斯坦等南亚地区 · Malwarebytes 披露在塔利班全面接管阿富汗前，SideCopy 成功攻陷阿富汗总统行政办公厅（AOP）10 名人员、外交部分支 1 名人员、财政部 2 名人员、国家采购局（NPA）1 名人员，窃取外交签证/外交身份证及政府官员资产登记数据库，并攻陷印度一台共享计算机
* **涉事软件与样本**：
  * **定向与通用诱饵压缩包及载体**：`Report-to-NSA-Mohib-Meeting-with-FR-GE-UK.zip`（MD5: `4E26CCAD3FC762EC869F7930A8457E4D`，内含 `.pub` 文档 `Report to NSA Mohib – Meeting with FR, GE, UK – 12 Nov 2020.docx.pub`）、`address-list-ere-update-sep-2021.zip`、`NCERT-NCF-LTV-Vislzr-2022.zip`、`schengen_visa_application_form_english.zip`（MD5: `C2831369728B7247193E2DB567900ABE`，内含 `schengen_visa_application_form_english.pub`）、`new document.zip`（MD5: `689B9FDBF35B8CEFC266A92D1D05A814`）、`Image-8765.zip`（MD5: `D52021F350C9C2F8EE87D3B9C070704A`）、`Image-8853.zip`（MD5: `D99491117D3D96DA7D01597929BE6C8E`）、`479_1000.zip`（MD5: `7C0A49F3B4A012BADE8404A3BE353A48`）、`Muniba.zip`（MD5: `A65D3AB8618E7965B9AE4FAE558EB8F2`）、`nisha.zip`（MD5: `48C165124E151AA2A1F4909E0B34E99C`，内含 `.3d` 图像与特洛伊化 `3Dviewer.exe`）、`Whatsapp-Image-7569.zip`（MD5: `0023A30B3F91FA9989E0843BBEB67CC1`）、`Download-Maria-Gul-CV.zip`（MD5: `5044027CCB27401B06515F0912EB534A`）
  * **恶意家族与加载组件**：定制远控 `ActionRAT`（含 Delphi 变体 `Duser.dll`，利用合法 `credwiz.exe` 侧加载）、`CetaRAT`、`DetaRAT`、`ReverseRAT`、`MargulasRAT`、`AllaKore`（`AllakoreRAT`）、商品化木马 `njRAT`、`Lilith`、`Epicenter`（`EpicenterRAT`）；HTA 加载器 `hta.dll` 与 `PreBotHta.dll`；新型 C++ 窃密木马 `AuTo Stealer`（加载器 `DP_TCP.exe` MD5: `ec87ddad01869b58c4c0760a6a7d98f8`、`DP_HTTP.exe` MD5: `e246728aa4679051ed20355ae862b7ef`；由重命名的合法程序 `credbiz.exe` 侧加载 `TextShaping.dll` MD5: `c598a8406e2b9ec599ab9e6ec4e7d7c2` 与 `5f49c816d7d2b6fa274041055cc88ba7`）；后渗透插件（文件枚举 `FList`/`FileSearcher`/`UPirate`、浏览器窃密 `PasswordStealer`/`Chromer`、键盘记录 `Xeytan`/`Lagger`）
  * **C2 与载荷基础设施**：运营管理后台 `Scout`（4 名操作员代号 `Hendrick`、`Alexander`、`Hookes`、`Malone`）与 `ActionRAT` 统计面板 `Crusader`；C2 与托管域名包括 `afrepublic[.]xyz`（`/classification/classification.php`）、`newsroom247[.]xyz:8080`、 `afghannewsnetwork[.]com`、`maajankidevisevasansthan[.]org`、`amsss[.]in`、`scouttable[.]xyz`、`securedesk[.]one`、`eurekawatersolution[.]com`、`republicofaf[.]xyz`、`securecheker[.]in`、`appsstore[.]in`、`scout[.]fontsplugins[.]com`、IP `144.126.141[.]41` 及 `masterrealtors[.]in`
  * **关联本地实样**：多态内嵌真 PDF 快捷方式 `SideCopy-APT`（SHA-256: `324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23`，本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideCopy-APT_324ab6f36d61a5a8.lnk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（虚构女性社交账号搭讪与高定制军政公文投递）

* **行为序列与强迫交互**：
  1. 巴基斯坦关联 APT 组织 SideCopy（在手法与主题上高度贴近 Transparent Tribe / APT36，并刻意模仿 SideWinder 感染链）自 2019 年起在南亚开展长期定向渗透，其诱饵分**定向定制（Targeted lures）**与**广撒网通用/交友诱饵（Generic / Romantic lures）**两类：
  2. **社交平台虚构女性账号桃色诱捕（阿富汗等南亚目标）**：据 Facebook 2021 年 8 月披露的处置行动及 Malwarebytes 关联溯源，SideCopy 在社交网络与即时通讯场景中冒充虚构女性（romantic lures）与阿富汗等目标建立联系，投递以女性名字或照片命名的压缩包，如 `nisha.zip`、`Muniba.zip`、`image-<随机数>.zip`（如 `Image-8765.zip`、`Image-8853.zip`）、`Whatsapp-image-<随机数>.zip`（如 `Whatsapp-Image-7569.zip`），以及求职简历主题 `Download-Maria-Gul-CV.zip`（遵循 `Download-Name-FamilyName-CV.zip` 命名模板）和欧洲申根签证申请表 `schengen_visa_application_form_english.zip`。
  3. **高定制军政与外交公文诱饵**：针对具体机构目标精心伪造历史往来与官方公文主题：
     * **阿富汗外交与国安高层主题**：向阿富汗政府及外事官员投递 `Report-to-NSA-Mohib-Meeting-with-FR-GE-UK.zip`，伪造前阿富汗国家安全委员会国际关系与区域合作总司长 Ahmad Shuja Jamal 致前国家安全顾问 Hamdullah Mohib 的正式函件，讨论与法、德、英代表团的会晤；
     * **印度军方与教育机构主题**：向印度陆军及国家学兵团（NCC）投递 `address-list-ere-update-sep-2021.zip`，诱饵 PDF 标题为《ERE 单位电子邮件地址列表：2021 年 9 月 20 日》；向教育与培训机构投递 `NCERT-NCF-LTV-Vislzr-2022.zip`，伪装印度国家教育研究与培训委员会（NCERT）课程大纲。
* **真实诱骗原话 / 界面文案**：

> **【Cisco Talos 与 Malwarebytes 披露的诱饵主题及公文原话（英文原文与中文直译）】**
> * `"These include using decoys posing as operational documents belonging to the military and think tanks and honeytrap-based infections."`（其中包括使用冒充军方和智库作战/业务文件的诱饵，以及基于桃色陷阱的感染手法。）
> * `"Mr Ahmad Shuja Jamal, former DG for International Relations and Regional Cooperation at the National Security Council of Afghanistan"` → `"Hamdullah Mohib, former National Security Adviser of Afghanistan"` — `"meeting with representatives of France and UK delegations of Afghanistan"`（伪造前阿富汗国安会总司长致前国安顾问关于法英代表团会晤的公函内容）
> * `"Email facility address list of the ERE units: 20 Sept 2021"`（ERE 单位电子邮件地址列表：2021 年 9 月 20 日）
> * `"Living the values, a value-narrative to grass-root leadership"`（践行价值观：面向基层领导力的价值叙事——冒充 NCERT 课程文件）

#### 阶段 2：诱导解压与多载体打开（伪装文档图标 LNK、Publisher 宏与特洛伊看图器）

* **行为序列与强迫交互**：
  1. 受害者收到并解压 ZIP 压缩包后，面对三类不同交互陷阱中的一种：
     * **LNK 快捷方式伪装**：压缩包内为伪装成 PDF 文档或照片图标的 `.lnk` 文件（如印度陆军、NCERT 课程及交友照片 `Image-8765`、`Whatsapp-Image-7569`、`Download-Maria-Gul-CV` 压缩包，以及本地实样中尾部直接拼接完整 `%PDF-1.7` 诱饵、体积达 1.43 MB 的多态复合快捷方式 `324ab6f3`），诱导受害者在资源管理器中双击打开。
     * **Microsoft Publisher `.pub` 宏文档**：解压 `Report-to-NSA-Mohib-Meeting-with-FR-GE-UK.zip` 或 `schengen_visa_application_form_english.zip` 后，呈现 `.pub` 文档（`Report to NSA Mohib – Meeting with FR, GE, UK – 12 Nov 2020.docx.pub` 与 `schengen_visa_application_form_english.pub`，创建于 2021 年 8 月），诱导打开并触发文档内置宏。
     * **特洛伊化看图程序 `3DViewer.exe`（桃色诱饵专用）**：解压 `nisha.zip` 等女性名字压缩包后，里面是一组只能由专属看图工具打开的 `.3d` 扩展名图片和可执行文件 `3Dviewer.exe`（编译于 2021 年 10 月 26 日），迫使受骗者必须双击运行 `3Dviewer.exe` 才能查看图片。
* **真实诱骗原话 / 界面文案**：原文未披露 `.pub` 宏提示框或 `3DViewer.exe` 界面内的具体引导文案。

#### 阶段 3：前台正常展示掩护与后台 HTA/杀软探测侧加载

* **行为序列与强迫交互**：
  1. 受害者双击运行载体后，恶意程序在前台正常呈现预期内容以降低警觉：LNK 弹出真实 PDF 公文、简历或女性照片，而特洛伊化的 `3Dviewer.exe` 在正常运行并显示 `.3d` 女性照片的同时，在后台调用 `mshta.exe` 下载并执行远程 HTA；`.pub` 文档内的简单宏亦通过 `Shell` 函数调用 `mshta.exe` 拉取远程 HTA。
  2. HTA 文件将加载器 DLL（`PreBotHta.dll`）直接加载进内存并枚举本地已安装的杀毒软件名称，将杀软信息及编码载荷传入 `PinkAgain` 函数：
     * **ActionRAT 部署路径（2021 年 10 月变体）**：`PreBotHta.dll` 不再按杀软区分目录，统一将合法程序 `credwiz.exe` 与 Delphi 编写的 `Duser.dll`（ActionRAT Delphi 变体，编译于 2021 年 10 月 2 日）释放至 `C:\ProgramData\ShareIt`（若检测到 Avira 杀软则额外下载执行附加 HTA）；随后启动 `credwiz.exe` 侧加载 `Duser.dll`。
     * **AuTo Stealer 部署路径（2021 年 10 月 30 日编译变体）**：C++ 加载器（`DP_TCP.exe` / `DP_HTTP.exe`）将 `credwiz.exe` 重命名为 `credbiz.exe` 并与窃密组件 `TextShaping.dll` 一同释放至 `C:\ProgramData\Oracle`；针对 Avast、Avira、BitDefender 或 AVG 创建并执行 `sysboot.bat` 写入注册表 `AutoRun` 自启键，针对 Kaspersky、Symantec、McAfee 或 QuickHeal 则在 `StartUp` 目录创建 `Win Setting Loader.lnk` 实现持久化，随后通过 `CreateProcessW` 启动 `credbiz.exe` 侧加载 `TextShaping.dll`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

#### 阶段 4：政务凭据窃取、数据库外传与远控回传

* **行为序列与强迫交互**：
  1. **ActionRAT 远控与指令执行**：`Duser.dll` 内所有命令、字符串与域名均经 Base64 编码，启动后先执行 `cmd.exe WMIC /Node:localhost /Namespace:\rootSecurityCenter2 Path AntiVirusProduct Get displayName /Format:List` 收集主机名、用户名、操作系统版本与架构、MAC 地址及杀软列表，通过 HTTP 发送至 `https://afrepublic[.]xyz/classification/classification.php`，随后进入循环等待执行 `Command`（执行命令并向独立回传 URL 上报 Victim ID、命令、输出与报错）、`Download`、`Drives`、`GetFiles`、`Execute`（`CreateProcessW`）与 `Upload` 指令。
  2. **AuTo Stealer 批量文档窃密**：`TextShaping.dll` 先将用户信息提交至 `user_details` 接口，并将本地文件清单写入 `Hostname_UserName.txt` 后通过 `logs_receiver` 命令回传；随后按文件类型（PPT、Word、Excel、数据库、TXT、PDF、图片）通过 HTTP（如 `http://newsroom247.xyz:8080/streamppt?HostName_UserName`、`/streamdoc`、`/streamxls`、`/streamdb`、`/streamtxt`、`/streampdf`、`/streamimg`）或 TCP 通道外传文件，并借助独立插件窃取浏览器密码与键盘记录。
  3. **阿富汗与印度政要及政府库实损收割（Malwarebytes 披露实证）**：
     * 攻陷**阿富汗总统行政办公厅（AOP）10 名工作人员**，窃取政府门户 `mis.aop.gov.af`、内部服务、Maiwand Bank 银行账户及 Google、Twitter、Facebook 凭据；
     * 攻陷**阿富汗财政部 2 名人员**与**国家采购局（NPA）1 名人员**，窃取 `worldbankgroup.csod.com` 银行账户、`mis.aop.gov.af` 及 Twitter/Facebook/Instagram/Pinterest/Google 账号和加密 Office 文档；
     * 攻陷**阿富汗外交部 1 名人员**并窃取外交部数据库中的**外交签证与外交身份证**，以及阿富汗行政事务总署（General Director of Administrative Affairs）下属**资产登记与核查局（Asset Registration and Verification Authority）数据库**及多名阿富汗政府官员身份证件、电话、邮箱与机密公函（用于后续鱼叉伪装）。

![阶段 4 实景（报告原图）：Malwarebytes 披露的遭窃取阿富汗政府资产登记与核查局（General Director of Administrative Affairs）系统界面](../assets/report_screenshots/p5_apt/www-malwarebytes-com-a0dced7f3e_c6ea71a5.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方话术（图内为遭窃取的阿富汗政府资产登记与核查局系统登录界面，包含「د افغانستان اسلامي جمهوري دولت / د چارو ادارې لوی ریاست / د شتمنیو د ثبت او بررسي اداره」及「کارن نوم（用户名）」「پټ نوم（密码）」栏位）。

---

### 真实样本静态逆向与代码对抗特征

1. **ActionRAT（Delphi 变体 `Duser.dll`）侦察与回传特征（Malwarebytes 披露）**：
   * 使用 WMIC 枚举安全软件：
     ```text
     cmd.exe WMIC /Node:localhost /Namespace:\rootSecurityCenter2 Path AntiVirusProduct Get displayName /Format:List
     ```
   * 首次上线注册接口：`"https://afrepublic.xyz/classification/classification.php"`。
   * 支持的核心 C2 指令：`Command`、`Download`、`Drives`、`GetFiles`、`Execute`（`CreateProcessW`）、`Upload`。
2. **AuTo Stealer（`TextShaping.dll`）PDB 与 HTTP 外传路径特征（Malwarebytes 披露）**：
   * 原始 PDB 路径：`"D:Project AlphaHTTP AutoappReleaseapp.pdb"`。
   * 分类外传 URI 端点：`user_details`、`logs_receiver`（上传 `Hostname_UserName.txt`）、`/streamppt`、`/streamdoc`、`/streamxls`、`/streamdb`、`/streamtxt`、`/streampdf`、`/streamimg`（示例：`http://newsroom247.xyz:8080/streamppt?HostName_UserName`）。
3. **本地在野多态复合体 LNK 实样逆向特征（`324ab6f3`，2023-11-30，已落盘校验）**：
   * 实测体积达 `1,434,394` 字节（约 1.43 MB），远超常规 LNK；其 ASCII 字节区段中检出完整 `%PDF-1[.]7` 与 `4 0 obj` PDF 对象结构，将真实 PDF 文档直接拼接在 LNK 尾部以混淆文件体积与特征检查。
   * LNK 指向 `C:\Windows\System32\mshta[.]exe`，命令参数字符串包含远端载荷 URL `hxxps://masterrealtors[.]in/assets/css/files/db/acr` 以及 `tar[.]exe=hxxps://masterrealtors[.]in/assets/css/files/db/acrcrn/word[.]ico` 串联加载指令，同时残留编译主机名 `desktop-g4b6mh4` 与本地 SID `S-1-5-21-1839828555-1754563426-1606662802-1001`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [InSideCopy: How this APT continues to evolve its arsenal - Cisco Talos Blog](https://blog.talosintelligence.com/sidecopy)
  * [SideCopy APT: Connecting lures to victims, payloads to infrastructure - Malwarebytes](https://www.malwarebytes.com/blog/threat-intelligence/2021/12/sidecopy-apt-connecting-lures-to-victims-payloads-to-infrastructure)
* **真实下载样本**（来源池：MalwareBazaar）：
  * `SideCopy-APT` | SHA-256: `324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SideCopy-APT_324ab6f36d61_324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideCopy-APT_324ab6f36d61a5a8.lnk`
