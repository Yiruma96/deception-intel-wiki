# [APT] GoldenJackal投递伪装政府授勋通告与系统目录图标的可执行诱饵诱导外交人员双击植入监控套件案

* **攻击类型**：APT 跨隔离网外交间谍窃密（伪装软件安装包与远程模板利用 Follina 漏洞文档 + Windows 目录图标仿冒 USB 摆渡渗透 + 模块化跨网窃密）
* **活跃时间与地区**：2019 年 6 月（至少 2019 年 8 月观测到实战部署）持续至 2024 年 3 月（卡巴斯基 2023 年 5 月首次公开披露，ESET 2024 年 10 月补充披露其两套物理隔离攻击套件） · 中东、南亚及欧洲政府与外交机构（卡巴斯基观测受害国涵盖阿富汗、阿塞拜疆、伊朗、伊拉克、巴基斯坦与土耳其；ESET 观测目标包括驻白俄罗斯的某南亚国家大使馆[2019 年 8–9 月及 2021 年 7 月]与某欧盟成员国国家级政府机构[2022 年 5 月至 2024 年 3 月]）
* **涉事软件与样本**：
  * **恶意家族与跨网套件**：
    * 卡巴斯基披露套件（.NET / C#）：`JackalControl`、`JackalSteal`、`JackalWorm`、`JackalPerInfo`（主类名 `PersonalInfoContainer`）、`JackalScreenWatcher`
    * 2019 物理隔离套件（ESET 披露）：`GoldenDealer`（`winaero.exe`，伪装服务 `NetDnsActivatorSharing`）、`GoldenHowl`（Python 2.7.15 自解压包 `WinAeroModule.exe`，计划任务 `SystemSoundsService2`）、`GoldenRobo`（Go 编写，`OfficeAutoComplete.exe`）
    * 2022–2024 模块化隔离网套件（ESET 披露）：`GoldenUsbCopy`（`prinntfy.dll`）、`GoldenUsbGo`（`zUpdater.exe`）、`GoldenAce`（`fc.exe`，配合轻量版 `JackalWorm` `upgrade` 与 `update.bat`）、`GoldenBlacklist`（`fp.exe`）、`GoldenPyBlacklist`（`fp.exe`，原脚本 `duplxer_black_list_for_external_use.py`）、`GoldenMailer`（`cb.exe`，原脚本 `send_to_hole.py`）、`GoldenDrive`（`GoogleUpdate.exe`）、PyInstaller HTTP 服务（`fp.exe`）
  * **伪装载体与诱饵文件**：假冒 `Skype for Business` 独立安装包（`skype32.exe`，约 400 MB）；仿冒巴基斯坦外交部通告的 Word 文档（`Gallery of Officers Who Have Received National And Foreign Awards.docx`）；仿冒 Windows 文件夹图标的可执行木马（如 `Folder1.exe`、`<hidden_dir>.exe`）
  * **被入侵合法网站与 C2 / 外传通道**：
    * 2019 年专用服务器：`83.24.9[.]124`、`196.29.32[.]210`
    * 载荷投递与 C2 中继站点（逾 30 个遭入侵的 WordPress 等网站）：`www.pak-developers[.]net/internal_data/templates/template.html`、`finasteridehair[.]com/wp-includes/class-wp-network-statistics.php`、`tahaherbal[.]ir/wp-includes/class-wp-http-iwr-client.php`、`winoptimum[.]com/...`、`pabalochistan[.]gov[.]pk/...`、`nassiraq[.]iq/...`、`assistance[.]uz`、`thehistore[.]com`、`xgraphic[.]ro` 等
    * 2022–2024 外传通道：合法 Google Drive API 及 Outlook/Office365 SMTP（587 端口，外传邮箱 `mariaalpane@outlook[.]com`、`katemarien087@outlook[.]com`、`spanosmitsotakis@outlook[.]com`）
  * **核心样本哈希**：
    * 卡巴斯基披露 MD5：`JackalControl`（`5ed498f9ad6e74442b9b6fe289d9feb3`、`a5ad15a9115a60f15b7796bc717a471d`、`c6e5c8bd7c066008178bc1fb19437763`、`4f041937da7748ebf6d0bbc44f1373c9`、`eab4f3a69b2d30b16df3d780d689794c`、`8c1070f188ae87fba1148a3d791f2523`）、`JackalSteal`（`c05999b9390a3d8f4086f6074a592bc2`）、`JackalWorm`（`5de309466b2163958c2e12c7b02d8384`）、`JackalPerInfo`（`a491aefb659d2952002ef20ae98d7465`）、`JackalScreenWatcher`（`1072bfeee89e369a9355819ffa39ad20`）
    * ESET 披露 SHA-1：`DA9562F5268FA61D19648DFF9C6A57FB8AB7B0D7`（`GoldenDealer`）、`5F12FFD272AABC0D5D611D18812A196A6EA2FAA9`（`GoldenHowl`）、`6DE7894F1971FDC1DF8C4E4C2EDCC4F4489353B6`（`GoldenRobo`）、`7CB7C3E98CAB2226F48BA956D3BE79C52AB62140`（`GoldenUsbCopy`）、`8F722EB29221C6EAEA9A96971D7FB78DAB2AD923`（`GoldenUsbGo`）、`24FBCEC23E8B4B40FEA188132B0E4A90C65E3FFB`（`GoldenAce`）、`A87CEB21EF88350707F278063D7701BDE0F8B6B7`（`upgrade`/轻量 `JackalWorm`）、`9CBE8F7079DA75D738302D7DB7E97A92C4DE5B71`（`GoldenBlacklist`）、`9083431A738F031AC6E33F0E9133B3080F641D90`（`GoldenPyBlacklist`）、`C830EFD843A233C170285B4844C5960BA8381979`（`GoldenMailer`）、`F7192914E00DD0CE31DF0911C073F522967C6A97`（`GoldenDrive`）、`B2BAA5898505B32DF7FE0A7209FC0A8673726509`（Python HTTP Server）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造政府授勋通告文档与捆绑通信软件诱饵投递

* **行为序列与强迫交互**：
  1. **捆绑安装包投递（2020 年）**：GoldenJackal 向外交与政务人员投放约 400 MB 的假冒 `Skype for Business` 安装程序 `skype32.exe`，其资源段同时嵌入合法 `Skype for Business` 独立安装程序与 `JackalControl` 木马，运行时照常启动正版安装流程以掩护植入。
  2. **政务授勋公文鱼叉投递（2022 年 6 月）**：针对巴基斯坦外交系统人员投递名为 `Gallery of Officers Who Have Received National And Foreign Awards.docx` 的恶意 Word 文档。该文档在 Follina 漏洞（CVE-2022-30190）公开仅两天后（2022 年 6 月 1 日修改、6 月 2 日首次捕获）即被武器化，内部植入外部远程模板链接指向被入侵的合法站点 `hxxps://www.pak-developers[.]net/internal_data/templates/template.html!`。
* **真实诱骗原话 / 界面文案**：

> **【假冒安装包与政务授勋公文诱饵文件名】**
> * 捆绑安装包文件名：`"skype32.exe"`（伪装 Skype for Business 独立安装包）。
> * 政务授勋通告文件名：`"Gallery of Officers Who Have Received National And Foreign Awards.docx"`（国内外获奖授勋官员名录）。

#### 阶段 2：打开授勋通告或双击 U 盘「伪装文件夹」触发执行

* **行为序列与强迫交互**：
  1. 当外交或政务人员打开授勋通告 Word 文档时，首页呈现格式完整的「巴基斯坦伊斯兰堡外交部通函（No. O&M-1/1/2022，2022 年 5 月 26 日）」，要求曾获国内外勋章的 FSP 外交官在 2022 年 6 月 1 日前按规定格式提交获奖信息及高清照片；在受害者阅读公文的同时，Word 静默加载远程 `template.html` 触发漏洞下载执行 `%Temp%\GoogleUpdateSetup.exe`（`JackalControl`）。
  2. **USB 文件夹图标诱骗（跨物理隔离网摆渡）**：在受控连网主机上，`JackalWorm`（及后期配合 `GoldenAce` 分发的轻量版 `upgrade`）监听可移动磁盘插入，将 U 盘上最新修改的子目录设为「隐藏（Hidden）」属性，同时在 U 盘根目录释放与该被隐藏目录完全同名的可执行程序（如原目录为 `Folder1` 则释放 `Folder1.exe`），并为其配置 **Windows 标准文件夹图标**。
  3. 当人员将该 U 盘插入另一台主机（包括无互联网连接的涉密物理隔离终端）并在资源管理器中双击该「文件夹图标」时，`JackalWorm` 会立即在前台打开真正的隐藏子目录窗口以消除任何异常感，同时在后台静默释放载荷并驻留。
* **真实诱骗原话 / 界面文案**：

> **【恶意 Word 诱饵文档首页公文原文（2022 年 5 月 26 日通函）】**
> * `"Government of Pakistan / Ministry of Foreign Affairs / Islamabad / No. O&M-1/1/2022 / May 26, 2022 / CIRCULAR / Subject: Gallery of Officers Who Have Received National and Foreign Awards"`
> * 正文：`"The Ministry is in process of collecting data of FSP officers who have been decorated by Pakistan's government/host government with awards and medals etc. for some outstanding achievements."`
> * `"2. In this regard, all those FSP officers who have been decorated by any national or foreign awards/medals are requested to share such information latest by 01st June, 2022 on prescribed proforma along with a high definition photograph of the award/medal..."`
> * 落款与分发范围：`"Network Administrator / Distribution: i. All Sections of the Ministry. ii. All Pakistan Missions abroad."`（巴基斯坦外交部通函：请获国内外奖章的外交官于 2022 年 6 月 1 日前提交表格与勋章高清照片）。
>
> **【原文转述文件夹图标诱骗交互】**
> * `"Moreover, JackalWorm uses an icon mimicking a Windows directory, tricking the user into executing the malware when trying to access a directory."`（此外，JackalWorm 使用模仿 Windows 目录的图标，诱骗用户在试图访问文件夹时运行恶意程序）。

![阶段 2 实景（报告原图）：伪装巴基斯坦外交部授勋通告的恶意 Word 文档首页诱饵（Gallery of Officers Who Have Received National And Foreign Awards.docx）](../assets/report_screenshots/p5_apt/securelist-com-b0b04efc94_1bdc1b99.png)

#### 阶段 3：伪装系统组件持久化、隐藏文件屏蔽与物理隔离网双向摆渡

* **行为序列与强迫交互**：
  1. `JackalControl` 的安装模式会遍历 `CommonApplicationData`（`C:\ProgramData`）下的合法软件目录（如 `Windows App Certification Kit Launcher`）或硬编码品牌目录（`Google`、`Viber`、`AdGuard`、`WinZip`、`WinRAR`、`Adobe`、`CyberLink`、`Intel`），生成同名 `<目录名>Launcher.exe` 并将时间戳伪造为与目录一致；随后通过 `sc.exe` 注册伪装服务（如 `WEvMngS` / `Windows Event Manager` 或 `WORKPATH`）、写入 `HKCU\...\Run` 或注册计划任务（如 `Adobe Update`、`Event Manager`）实现驻留。
  2. 在 2019 年南亚使馆物理隔离网攻击中，`GoldenDealer` 篡改注册表 `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\Advanced` 下的 `ShowSuperHidden=0`，强制阻止资源管理器显示隐藏文件；随后每 15 分钟探测 `https://1.1.1.1/<user_id>` 判断是否处于断网隔离态，并通过修改 U 盘 MBR 中 `BOOTMGR` 字节的两个 `O` 为 `0` 作为「连网机—U盘—隔离机」双向握手标志，在无网络隔离终端上自动读取 `37b3-ebe5-568e-0676` 执行下发载荷并回写隔离机信息 `bc41-ac6f-e55e-61a8`。
  3. 在 2022–2024 年欧洲政府机构攻击中，`GoldenAce` 将隐藏文件夹与载荷隐藏在 U 盘 `trash` 目录，利用 `upgrade`（轻量 `JackalWorm`）在目标机释放 `update.bat` 执行 `update` 后自删除，并在U盘回插至有网主机时把 `trash` 内窃取资料转存至 `C:\ProgramData\Microsoft\Windows\DeviceMetadataCache`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面对终端用户的新增交互话术（服务描述伪装为系统更新文案 `"This service keeps your installation up to date with the latest enhancements and security fixes."`）。

#### 阶段 4：全盘文档/凭据/邮件收割、桌面录屏与合法云/邮件通道回传

* **行为序列与强迫交互**：
  1. **敏感文档与移动介质收割**：`JackalSteal` 与 `GoldenUsbCopy` / `GoldenUsbGo` 监听本地磁盘、网络共享及新插入的 U 盘，按配置或硬编码关键词（如 `pass`、`login`、`key`）及扩展名（`.doc/.docx/.pdf/.odt/.xls/.xlsx/.ppt/.pptx/.crt/.key/.p12/.ovpn` 等）加密归档至隐蔽容器（如伪装 Firefox 目录下或 `SquirrelCache.dat`）。
  2. **凭据、浏览器库与屏幕监控**：`JackalPerInfo` 提取本机网络拓扑、进程列表及 Chrome、Opera、Firefox 的书签、Cookie、历史记录与 `Login Data` 密码库；`JackalScreenWatcher` 监测鼠标光标移动判断用户处于活跃操作状态时即连续截取桌面画面加密回传。
  3. **邮件筛选与伪装新闻邮件外传**：在最新欧洲政务案例中，攻击者采用分工架构——`GoldenBlacklist` / `GoldenPyBlacklist` 从内网自建 HTTP 服务拉取 `update46.zip`，剔除新闻简报/公关稿黑名单发件人邮件，仅保留含附件（`Content-Type: application`）或 `.msg` 格式邮件重加密为 `archive.out` / `ArcSrvcUI.ter`；最终由 `GoldenDrive` 上传至 Google Drive，或由 `GoldenMailer` 通过 Outlook/Office365 SMTP（587 端口）以伪装时政简报主题发送至攻击者邮箱（单封仅附带 1 个分卷附件）。
* **真实诱骗原话 / 界面文案**：

> **【GoldenMailer 外传窃密邮件伪装主题与正文】**
> * 邮件主题：`"Press realese"`（含拼写错误）
> * 邮件正文：`"Daily News about Israel-Hamas war"`（以色列-哈马斯战争每日新闻）

---

### 真实样本静态逆向与代码对抗特征

* **`JackalControl` C2 伪装 HTTP 404 响应体与 DES+GZIP 协议**：
  - 节点通过 `multipart/form-data` POST 至被入侵 WordPress 站点路径（如 `/wp-includes/class-wp-network-statistics.php`）；服务端返回 HTTP `200 OK` 但正文伪装为标准 Apache `404 Not Found` 页面，并在大量 `\r\n` 换行后隐藏指令块 `<!-- DEBUGDATA::%ENCODED_DATA% -->`（双层 Base64 + DES + GZIP，密钥派生自基于 `win32_computersystemproduct` UUID、`MachineGuid` 与 `PHYSICALDRIVE0` 序列号计算得到的 `BOT_ID`）。
  - 其 UID 生成函数 `md5_plus_xor` 与 Turla 团伙 `Kazuar` 后门存在明显代码结构相似性：
    ```csharp
    public static Guid md5_plus_xor(string string_0) {
        byte[] bytes = BitConverter.GetBytes(parameter_class.unique_pc_identifier);
        byte[] array = MD5.Create().ComputeHash(get_bytes_wrapper(string_0));
        for (int i = 0; i < array.Length; i++) {
            byte[] array2 = array;
            int num = i;
            array2[num] ^= bytes[i % bytes.Length];
        }
        return new Guid(array);
    }
    ```
* **`JackalWorm` WMI USB 监听查询与 `GoldenAce` 摆渡清理脚本**：
  - USB 设备插入 WQL 监听（每 5 秒轮询 `DriveType = 2` 可移动磁盘）：
    ```sql
    select * from __InstanceCreationEvent within 5 where TargetInstance ISA 'Win32_LogicalDisk' and TargetInstance.DriveType = 2
    ```
  - 轻量版 `JackalWorm`（`upgrade`）在打开隐藏文件夹后释放并执行 `update.bat`（运行后自清理）：
    ```bat
    @echo off
    copy "<drive_letter>:\\trash\\update" "C:\\Users\\%username%\\AppData\\Local\\update.exe"
    "C:\\Users\\%username%\\AppData\\Local\\update.exe" "<drive_letter>:\\trash"
    :check1
    @tasklist | findstr /i /b "update.exe" >nul
    @if %errorlevel%==0 goto check1
    @del /f /q /a h "C:\\Users\\%username%\\AppData\\Local\\update.exe"
    @del /f /q "C:\\Users\\<username>\\AppData\\Local\\update.bat"
    ```
* **物理隔离网双向握手与模块化分工特征**：
  - `GoldenDealer` 通过篡改 U 盘 MBR 内 `BOOTMGR` 两个字母 `O` 为 `0` 分别标记「联网机写入」与「隔离机读取」，避免同侧重复覆盖。
  - `GoldenUsbCopy` 采用动态随机 AES-CFB 密钥 + 硬编码 RSA 公钥封装加密容器（`outputCipherFilename`）；`GoldenUsbGo` 改为硬编码 AES 密钥 `Fn$@-fR_*+!13bN5` 与固定路径 `SquirrelCache.dat`；`GoldenBlacklist` 调用合法 `openssl.exe`（密钥 `k9ksbu9Q34HBKJuzHIuGTfHL9xCzMl53vguheOYA8SiNoh6Jqe62F7APtQ9pE`）并在打包后连同自身携带的 OpenSSL DLL 一并销毁。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GoldenJackal APT group: quietly stalking government and diplomatic entities - Kaspersky Securelist](https://securelist.com/goldenjackal-apt-group/109677)
  * [Mind the (air) gap: GoldenJackal gooses government guardrails - ESET Research](https://www.eset.com/blog/en/research/mind-air-gap-goldenjackal-gooses-government-guardrails)
