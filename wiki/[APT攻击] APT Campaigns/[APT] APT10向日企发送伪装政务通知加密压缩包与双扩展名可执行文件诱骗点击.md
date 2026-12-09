# [APT] APT10向日企发送伪装政务通知加密压缩包与双扩展名可执行文件诱骗点击

* **攻击类型**：APT 鱼叉式网络钓鱼（Windows）· 日语时政/外交/媒体采访诱饵、加密文档“启用内容”宏诱骗、伪装文档图标自解压 SFX 与快捷方式投递、合法签名程序 DLL 侧加载及无文件内存后门植入
* **活跃时间与地区**：2017 年起持续活动，涵盖 2018 年 7 月（UPPERCUT/ANEL 波次）、2022 年 3 月–7 月（LODEINFO v0.5.9–v0.6.5 与 DOWNIISSA 波次）及 2024 年 6 月–10 月（Earth Kasha / APT10 关联 ANEL 5.5.4–5.5.7 rev1 回归波次） · 日本本土及全球日企子公司（重点锁定日本媒体、外交、政府公共部门、执政党相关机构、智库、科研机构及国际关系研究个人） · 公开报告未披露具体受害总人数或经济损失金额
* **涉事软件与样本**：
  * **威胁行为体与关联家族**：`APT10`（又名 `Menupass`）及关联活动 `Earth Kasha` · 恶意家族 `UPPERCUT / ANEL`（版本 5.3.2、5.4.1、5.5.0 rev1、5.5.4 rev1、5.5.5 rev1、5.5.6 rev1、5.5.7 rev1 及混淆版本）、`LODEINFO`（版本 v0.5.9、v0.6.3、v0.6.5）、`DOWNIISSA` 下载器、`ROAMINGMOUSE` 宏释放器、`ANELLDR` 加载器及 `NOOPDOOR` 模块化后门
  * **冒用/滥用合法程序（DLL 侧加载白程序）**：Notepad++ 数字签名更新程序 `GUP.exe`（v4.1，加载恶意 `libcurl.dll`）、K7Security Suite 数字签名程序 `NRTOLF.exe` / `K7SysMon.exe`（加载恶意 `K7SysMn1.dll`）、合法程序 `ScnCfg32.Exe`（加载恶意 `vsodscpl.dll` / ANELLDR）
  * **鱼叉诱饵与载体文件**：`自民党海洋総合戦略小委員会が政府に提言申し入れ.doc`（MD5 `4f83c01e8f7507d23c67ab085bf79e97`）、`グテマラ大使講演会案内状.doc`（MD5 `f188936d2c8423cf064d6b8160769f21`）、`米国接近に揺れる北朝鮮内部.doc`（MD5 `cca227f70a64e1e7fcf5bccdc6cc25dd`）、宏 Word 文档（MD5 `da20ff8988198063b56680833c298113`）、SFX 自解压 RAR（MD5 `76cdb7fe189845a0bc243969dba4e7a3`、`edc27b958c36b3af5ebc3f775ce0bcc7`）、`<masked>sns用動画 拡散のお願い.exe`、密码保护 Word 文档 `日米同盟の抑止力及び対処力の強化.doc`、伪装 `.docx` 图标的 SFX 与 `.lnk` 快捷方式组合、`normal_.dotm` 恶意 Word 模板
  * **恶意下载与 C2 基础设施**：`eservake.jetos[.]com`、`82.221.100[.]52`、`151.106.53[.]147`（`/VxQG`）、`153.92.210[.]208`（`/wBNh1`）、`167.99.121[.]203`、`http://172.104.112[.]218/11554.htm`、`http://www.dvdsesso[.]com/11554.htm`（含 `3390.htm` MD5 `0fcf90fe2f5165286814ab858d6d4f2a`、`11554.htm` MD5 `f7de43a56bbb271f045851b77656d6bd`、`5246.htm` MD5 `6780d9241ad4d8de6e78d936fbf5a922`、`16412.htm` MD5 `15b80c5e86b8fd08440fe1a9ca9706c9`）、OneDrive 共享下载链接、以及 2024 年 ANEL C2 IP（`139.84.131[.]62`、`139.84.136[.]105`、`45.32.116[.]146`、`45.77.252[.]85`、`208.85.18[.]4`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：日语时政外交与媒体采访鱼叉邮件投递

* **行为序列与强迫交互**：
  1. **2018 年 7 月波次（UPPERCUT/ANEL）**：APT10 面向日本媒体行业发送含密码保护 Word 附件的鱼叉邮件，邮件正文附带文档解压密码以绕过网关查杀；诱饵文件名直接选取日本实时热点或真实线下活动——包括政府海洋战略提言、朝鲜半岛局势新闻原题（`"米国接近に揺れる北朝鮮内部"`）及 2018 年 8 月举办的危地马拉大使讲座（刻意沿用活动官网的特殊日文拼写 `"グテマラ"`）。
  2. **2022 年 3 月–7 月波次（LODEINFO / DOWNIISSA）**：攻击者转向日本媒体、外交、政府公共部门与执政党相关组织，先后投递含恶意宏的 Word 文档、以日语媒体采访请求（`"取材のお願い"`）或知名政治家姓名命名的自解压可执行文件（`<masked>sns用動画 拡散のお願い.exe`，意为请求协助扩散某著名政治家的 SNS 视频），以及受密码保护的日美同盟议题文档 `日米同盟の抑止力及び対処力の強化.doc`。
  3. **2024 年 6 月波次（Earth Kasha / ANEL 回归）**：攻击对象从企业外围设备转向日本政治组织、科研院所、智库及国际关系领域的个人研究者，使用免费邮箱或被盗账户发信，在日语邮件正文中附带指向 OneDrive 的 URL 链接，诱导收件人点击下载包含压缩载荷的 ZIP 文件。
* **真实诱骗原话 / 界面文案**：

> **【鱼叉邮件主题与诱饵文件命名（2018 年 / 2022 年 / 2024 年多波次实录）】**
> * `自民党海洋総合戦略小委員会が政府に提言申し入れ.doc`（“自民党海洋综合战略小委员会向政府提交建言.doc”）
> * `グテマラ大使講演会案内状.doc`（“危地马拉大使演讲会邀请函.doc”）
> * `米国接近に揺れる北朝鮮内部.doc`（“因美国接近而动摇的朝鲜内部.doc”）
> * `<masked>sns用動画 拡散のお願い.exe`（“请协助扩散〈某日本知名政治家〉SNS 视频.exe”）
> * `取材のお願い`（“采访请求”）
> * `日米同盟の抑止力及び対処力の強化.doc`（“强化日美同盟的威慑力与应对能力.doc”）
> * `取材申請書`（“采访申请书”）
> * `米中の現状から考える日本の経済安全保障`（“从美中现状思考日本经济安全保障”）
> * `[官公庁・公的機関一覧]`（“[政府及公共机构一览]”）

#### 阶段 2：密码解锁、双扩展/伪装文档图标诱骗点击与宏启用提示

* **行为序列与强迫交互**：
  1. **宏文档诱导启用内容（2018 & 2022-03/06）**：受害者输入邮件正文给出的密码打开加密 Word 文档后，文档内部故意显示乱码或空白警告，并弹出日语提示要求点击顶部黄色安全栏的「启用编辑」与「启用内容」；部分 2024 年 ROAMINGMOUSE 变体还通过内嵌用户窗体监听 `MouseMove` 鼠标悬停事件，必须由真实用户移动鼠标才会激活宏执行以规避沙箱。
  2. **SFX 自解压与快捷方式伪装文档图标（2022-06/07 & 2024-06）**：当目标人员从邮箱或 OneDrive 下载并解压 ZIP 包后，在文件夹界面看到被更换为 Word 文档图标且命名极具欺骗性的 SFX 自解压程序（或 `.lnk` 快捷方式与伪装 `.docx` 扩展名的 SFX 组合）；一旦双击快捷方式，即调用同目录伪装 `.docx` 的 SFX，或由快捷方式内置 PowerShell 单行命令从自身特定偏移位置释放内嵌 `.cab` 压缩包并展开执行。
* **真实诱骗原话 / 界面文案**：

> **【Word 文档内部日语“启用宏”诱导文案（2022 年 3 月 LODEINFO 样本 `da20ff8988198063b56680833c298113`）】**
> * `"インターネットセキュリティ設定によると、ファイルを開くために、上の黄色のドキュメントバーの「編集を有効にする」と「コンテンツの有効化」をクリックしてください。"`（“根据互联网安全设置，为打开此文件，请点击上方黄色文档栏中的「启用编辑」和「启用内容」。”）

#### 阶段 3：前台弹出日语掩护文档，后台释放白程序与加密载荷

* **行为序列与强迫交互**：
  1. **前台掩护文本切换与虚假申请表展示**：
     * 在 2018 年危地马拉大使讲座诱饵中，恶意 VBA 宏执行后会动态将文档正文替换为从真实活动官网抓取的联系人信息，使受害者误以为已正常打开邀请函。
     * 在 2022 年 6 月 SFX 变体（`76cdb7fe189845a0bc243969dba4e7a3`）中，自解压脚本设置 `Silent=1`、`Overwrite=1`，在将三文件释放至 `%temp%\` 后立即打开仅包含「申请表」「姓名」「邮箱地址」等几行日语表单字段的 `1.docx` 掩人耳目，同时启动 `K7SysMon.Exe`。
     * 在 2024 年 Case 2/Case 3 变体中，SFX 或 PowerShell 向 `%APPDATA%\Microsoft\Templates` 写入一份无害诱饵文档以及恶意模板文件 `normal_.dotm`（内含 `ROAMINGMOUSE`）；当无害诱饵被打开时，Word 自动加载 `normal_.dotm` 静默触发宏代码。
  2. **隐蔽释放加载组件**：
     * 2018 年波次：宏向 `%TEMP%` 及 `%AllUserProfile%`（`C:\ProgramData\`）释放 `padre1.txt`、`padre2.txt`、`padre3.txt`，利用 Windows 原生 `certutil -decode` 解码并借 `esentutl.exe /y` 重命名为 `GUP.exe`、`libcurl.dll` 与 `3F2E3AB9`。
     * 2024 年 ROAMINGMOUSE 波次：利用自定义 Base64 编码表分段拼接 ZIP 或直接以 HEX 字符串在 VBA 中释放 `ScnCfg32.Exe`、`vsodscpl.dll`（`ANELLDR`）及随机文件名加密载荷，绕过直接调用 `cmd.exe` 的行为规则，改用 WMI 启动 `explorer.exe` 拉起 `ScnCfg32.Exe`。
* **真实诱骗原话 / 界面文案**：

> **【SFX 前台展示掩护文档 `1.docx` 内文（2022 年 6 月样本）】**
> * `"申込書"`（“申请表”）
> * `"名前"`（“姓名”）
> * `"メールアドレス"`（“电子邮箱地址”）

#### 阶段 4：DLL 侧加载、无文件内存注入与远控窃密持久化

* **行为序列与强迫交互**：
  1. **合法签名程序 DLL 侧加载与内存解密**：合法白程序（`GUP.exe`、`NRTOLF.exe`、`K7SysMon.exe`、`ScnCfg32.Exe`）在后台加载同目录恶意 DLL（`libcurl.dll`、`K7SysMn1.dll`、`vsodscpl.dll`）。2022 年新版 `K7SysMn1.dll` 将加密 BLOB 拆分为 4 字节碎片分散藏匿于 50 个随机导出函数，或读取外部 `K7SysMon.Exe.db` 解密出 LODEINFO v0.6.3；2024 年 `ANELLDR` 则采用 Adler-32 校验后以 AES-256-CBC 解密同目录加密载荷，随后依据当前可执行文件路径重新派生密钥并覆写原载荷文件以防止脱离宿主环境被离线分析。
  2. **无文件下载器与进程注入**：2022 年 `日米同盟の抑止力及び対処力の強化.doc` 样本跳过磁盘释放白程序，由宏直接将 `DOWNIISSA` shellcode 注入 `WINWORD.exe` 进程内存，通过 `URLDownloadToFileA()` 拉取 `11554.htm` 写入 `%TEMP%/${temp}.tmp` 读入内存后立即删盘，再新建 `msiexec.exe` 注入 LODEINFO v0.6.5。
  3. **C2 回连、UAC 提权与高价值二次投递**：UPPERCUT/ANEL 内存后门启动后执行命令控制（文件上传/下载、内存 PE 执行、桌面 PNG 截屏、`cmd.exe` 执行），2024 年 ANEL 5.5.6 rev1 更增加了 `0x596813980E83DAE6` 指令滥用 `CMSTPLUA` COM 接口绕过 UAC 获取高完整性权限；针对高价值目标，攻击者在执行 `arp`、`dir` 侦察后进一步部署模块化高级后门 `NOOPDOOR`。
* **真实诱骗原话 / 界面文案**：本阶段为静默侧加载、内存注入与后台 C2 通信，无面向受害者的前端界面提示。

---

### 真实样本静态逆向与代码对抗特征

* **2018 年宏利用系统白工具解码与释放（UPPERCUT/ANEL）**：
  * 利用 `certutil.exe` 与 `esentutl.exe` 进行 PEM 解码及扩展名还原，避免直接在宏中写入二进制可执行流：
    ```bat
    cmd.exe /c certutil -decode C:\ProgramData\padre1.txt C:\ProgramData\GUP.txt
    cmd.exe /c certutil -decode C:\ProgramData\padre2.txt C:\ProgramData\libcurl.txt
    cmd.exe /c certutil -decode C:\ProgramData\padre3.txt C:\ProgramData\3F2E3AB9
    esentutl.exe /y C:\ProgramData\GUP.txt /d C:\ProgramData\GUP.exe /o
    esentutl.exe /y C:\ProgramData\libcurl.txt /d C:\ProgramData\libcurl.dll /o
    ```
  * 反调试与加密特征：shellcode 调用 `ntdll!NtSetInformationThread` 脱离调试器并动态调用随机名导出函数（如 `l7MF25T96n45qOGWX`、`hJvTJcdAU3mNkuvGGq7L`、`WcuH`）；新版按 C2 URL 的 MD5 选取专属 Blowfish 密钥，且通过 Cookie 头回传 `GetLastError` 错误码（5.5.4 rev1 起移除该特征以规避检测）。
* **2022 年 RAR 自解压脚本与注释（LODEINFO v0.6.3）**：
  * 自解压脚本头部保留了日语注释，在释放至 `%temp%\` 后先启动诱饵文档 `1.docx`，同步拉起 `K7SysMon.Exe`：
    ```ini
    ;以下のコメントは自己解凍スクリプトコマンドを含んでいます(
    Path=%temp%\
    Setup=%temp%\1.docx
    Setup=%temp%\K7SysMon.Exe
    Silent=1
    Overwrite=1
    ```
* **2024 年 ROAMINGMOUSE 与 ANELLDR / ANEL 对抗机制**：
  * **沙箱规避与载荷混淆**：响应 UserForm `MouseMove` 事件触发执行；将 ZIP 拆分为 3 段并使用自定义 Base64 编码表或纯 HEX 嵌入 VBA，通过 WMI 启动 `explorer.exe ScnCfg32.Exe` 绕过 `WINWORD.exe -> cmd.exe` 进程树告警。
  * **ANELLDR 深度混淆与环境绑定重加密**：二进制内插入大量垃圾指令、控制流平坦化（CFF）与混合布尔算术（MBA）混淆；首次运行按 `文件末尾 0x34 字节`（0x20 AES Key + 0x10 IV + 0x4 Adler-32）解密后，基于当前文件路径、自定义 Base64、Blowfish 与 XOR 派生新密钥覆写载荷文件；二阶段 shellcode 调用 `ZwSetInformationThread(ThreadHideFromDebugger=0x11)`，并通过满载 `NOP` 的定位函数读取紧随其后的载荷，执行 **16 字节密钥逐字节连续异或 16 次** 与 LZO 解压后在内存加载 ANEL。
  * **ANEL 通信与提权更新**：GET 通信采用 `Custom ChaCha20 + random-byte XOR + Base64`，POST 采用 `Custom ChaCha20 + LZO`；5.5.4 rev1 在版本字段追加 `wow64` 标识系统架构，5.5.5 rev1 增加初始连接时刷新本地 IP 地址，5.5.6 rev1 新增命令哈希 `0x596813980E83DAE6` 滥用 `CMSTPLUA` COM 接口绕过 UAC。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Securelist: APT10: Tracking down LODEINFO 2022, part I](https://securelist.com/apt10-tracking-down-lodeinfo-2022-part-i/107742)
  * [Google Cloud / FireEye: APT10 Targets Japanese Corporations Using Updated TTPs](https://cloud.google.com/blog/topics/threat-intelligence/apt10-targeting-japanese-corporations-using-updated-ttps)
  * [Trend Micro: The Return of ANEL in the Recent Earth Kasha Spear-phishing Campaign](https://www.trendmicro.com/en_us/research/24/k/return-of-anel-in-the-recent-earth-kasha-spearphishing-campaign.html)
