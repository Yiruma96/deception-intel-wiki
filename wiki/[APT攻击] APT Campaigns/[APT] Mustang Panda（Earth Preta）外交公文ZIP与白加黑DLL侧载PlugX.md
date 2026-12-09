# [APT] Mustang Panda（Earth Preta）外交公文ZIP与白加黑DLL侧载PlugX

* **攻击类型**：国家级鱼叉式网络钓鱼与白加黑 DLL 侧加载攻击（涉政/外交诱饵文档内嵌 Google Drive 加密压缩包链接、伪造 `.docx` 藏匿 XOR 加密 PE 载荷、合法白程序多级 DLL 侧加载、Setup Factory + MAVInject 反杀软进程注入、植入 PlugX / TONESHELL / PUBLOAD / ShadowPad / COOLCLIENT / TROCLIENT 后门及定制外传工具）
* **活跃时间与地区**：2021 年第 2 季度—2025 年 3 月持续活跃（本地关联最新实样捕获于 2026 年 6 月；Trend Micro 统计自 2022 年起针对行政机构的攻击受害案例已超过 200 起） · 东南亚政府机构、缅甸、泰国、越南、马来西亚、中国台湾以及欧洲/北约外交机构与智库
* **涉事软件与样本**：
  * **威胁组织与别名**：Mustang Panda（别名 Earth Preta、Stately Taurus、RedDelta、BRONZE PRESIDENT、TA416；Unit 42 追踪活动集群编号 `CL-STA-0044`）
  * **诱饵文档与加密压缩包**：
    * 含密码及 Google Drive 链接的诱饵文档：`Letter Head.docx`（缅甸语，冒充缅甸联邦共和国政府公文，对应含密 RAR 包 `List of terrorist personnel at the border.rar`）、`Invitation letter from the US embassy.docx`（PUBLOAD 诱饵）、`Notic(20221010)(final).docx`（压缩包解压密码均采用 `DD-MM-YYYY` 日期格式）
    * 2023 年 GitHub 仓库（`YanNaingOo0072022`）托管诱饵包：`Documents.rar`（内含 `Documents members of delegation diplomatic from Germany.Exe` 实为 MQTT 协议后门 `MQsTTang` / `QMAGENT`）、`CVs Amb.rar`（内含 `CVs Amb Office PASSPORT Ministry Of Foreign Affairs.exe`）
    * 2025 年 Setup Factory 诱饵包：`IRSetup.exe` 前台弹出泰语“打击犯罪平台电话号码白名单项目”PDF 诱饵文档
    * 2026 年本地实样：`MNE_Readout_Alice_Rufo_Briefing_Ankara_Summit_22Jun2026.lnk`（冒充 2026 年 6 月 22 日法国国防部高官 Alice Rufo 安卡拉峰会简报，SHA-256：`2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7`）
  * **被滥用合法白程序与恶意侧加载组件**：
    * `List of terrorist personnel at the border.exe`（原为 Adobe 合法程序 `adobe_licensing_wf_helper.exe`）侧加载 `libcef.dll`（`Trojan.Win32.TONEINS`，SHA-256：`8b98e8669d1ba49b66c07199638ae6012adf7d5d93c1ca3bf31d6329506da58a` 等）；`~$Evidence information.docx`（伪装白程序）侧加载 `~$List of terrorist personnel at the border.docx`（`Backdoor.Win32.TONESHELL`）；`IntelCpHDCPSvc.exe` 侧加载 `coreclr.dll`
    * 三段式 TONESHELL（Unit 42 `CL-STA-0044`）：Trend Micro 密码管理器 `PwmTower.exe` 侧加载 `nw.dll` / `nw_elf.dll`（持久化组件）→ Embarcadero `Brcc32.exe` 侧加载 `rw32core.dll`（网络通信组件）→ Windows `Consent.exe` 侧加载 `secur32.dll`（功能执行组件）
    * 2025 年 Setup Factory 链：Electronic Arts `OriginLegacyCLI.exe` 侧加载 `EACore.dll`（TONESHELL 改変亚种）→ `regsvr32.exe` → `waitfor.exe` + `MAVInject.exe`
    * 其他白加黑宿主：Notepad++ `GUP.exe` 侧加载 `libcurl.dll`（Cobalt Strike，SHA-256：`8129bd45466c2676b248c08bb0efcd9ccc8b684abf3435e290fcf4739c0a439f`）、Bitdefender `BDReinit.exe`（重命名为 `net.exe`）侧加载 `log.dll`（ShadowPad，SHA-256：`1874b20e3e802406c594341699c5863a2c07c4c79cf762888ee28142af83547f` + 同目录加密文件 `log.dll.dat`）、`googleupdate.exe` 侧加载 `loader.ja`（`Backdoor.Win32.COOLCLIENT`，注入 `winver.exe`）、`C:\programdata\netsky\netsky.exe`（`Backdoor.Win32.TROCLIENT`，注入 `dllhost.exe`）、`USB Driver.exe` 侧加载 `u2ec.dll`（`Worm.Win32.HIUPAN`）与 `rzlog4cpp.dll`（`Backdoor.Win32.ACNSHELL`）
    * 其余家族与工具：PlugX、`Trojan.Win32.PUBLOAD`、`Backdoor.Win32.CLEXEC`（`SensorAware.dll`）、`HackTool.Win32.ABPASS`、`HackTool.Win32.CCPASS`、`HackTool.Win32.NUPAKAGE`、`HackTool.Win32.ZPAKAGE`、`LadonGo`、`NBTScan`、`AdFind`（重命名 `a.logs`）、`Impacket`、`Hdump.exe`（重命名 `h64.exe`）、`Mimikatz`（重命名 `l.doc`）、`RemCom`、China Chopper WebShell
  * **C&C 与外传基础设施**：`www[.]militarytc[.]com:443`、`www.uvfr4ep[.]com`、`Feed-5613.coderformylife[.]info`、`closed[.]theworkpc[.]com`、`38[.]54[.]33[.]228`、`103[.]159[.]132[.]91`、`103[.]159[.]132[.]181`、`45.64.184[.]189`、`43.254.132[.]242`、`103.27.202[.]68`、`67.53.148[.]77`、`207.246.89[.]250`；外传云盘 `ftp.1fichier[.]com`、Dropbox、Google Drive

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（涉政外交文件内嵌加密压缩包链接的迂回投递）

* **行为序列与强迫交互**：
  1. **规避邮件网关策略演变（2022 年 10 月起）**：早期 Earth Preta 直接在鱼叉邮件中附带恶意压缩包或 Google Drive 下载链接；自 2022 年 10—11 月起，攻击者改为发送看似无害的涉政/外交 Word 诱饵文档（如缅甸语政府公文 `Letter Head.docx`、美使馆邀请函 `Invitation letter from the US embassy.docx`、`Notic(20221010)(final).docx`），将 Google Drive 下载链接与**压缩包解压密码**直接写进 Word 文档正文中，使邮件安全扫描引擎无法直接扫描云盘中的加密归档。
  2. **多地区政务与外交主题投递**：
     * 针对缅甸与东南亚政府：使用“缅甸可持续发展计划（Myanmar Sustainable Development Plan）”、“边境恐怖分子人员名单（`List of terrorist personnel at the border.rar`）”及德国外交代表团成员名录（`Documents members of delegation diplomatic from Germany.Exe`）、外交部大使馆护照与简历（`CVs Amb Office PASSPORT Ministry Of Foreign Affairs.exe`）。
     * 针对泰国行政与民众（2025 年 3 月 Trend Micro 披露）：使用泰语“各行政机构联合推进的反犯罪平台电话号码白名单项目”PDF 文件作诱饵。
     * 针对欧洲/北约外交与智库（2026 年 6 月本地实样）：次日级响应 2026 年 6 月 22 日北约安卡拉峰会热点，于 6 月 23 日投递 `MNE_Readout_Alice_Rufo_Briefing_Ankara_Summit_22Jun2026.lnk`。
* **真实诱骗原话 / 界面文案**：

> **【原始权威报告披露诱饵文档与文件名称】**
> * 缅甸政府公文及配套密档名：`"Letter Head.docx"`（含 Google Drive 链接与密码，内容涉缅甸联邦共和国政府及“Myanmar Sustainable Development Plan”）、`"List of terrorist personnel at the border.rar"`（直译：边境恐怖分子人员名单.rar）、`"Internal Letter.docx"`、`"~$Evidence information.docx"`
> * 驻外使领馆与外交外事诱饵：`"Invitation letter from the US embassy.docx"`（直译：美国大使馆邀请函.docx）、`"Documents members of delegation diplomatic from Germany.Exe"`（直译：德国外交代表团成员文件.Exe）、`"CVs Amb Office PASSPORT Ministry Of Foreign Affairs.exe"`（直译：外交部大使办公室简历与护照.exe）
> * 2025 年泰国政府项目诱饵 PDF（Trend Micro 原文转述）：冒充各行政机关针对反犯罪平台推进的「電話番号のホワイトリスト作成を呼びかける内容」（呼吁建立电话号码白名单项目说明）
> * 2026 年北约外交峰会本地实样诱饵名：`"MNE_Readout_Alice_Rufo_Briefing_Ankara_Summit_22Jun2026.lnk"`（冒充法国国防部高官 Alice Rufo 在安卡拉峰会上的外交简报）

#### 阶段 2：诱导点击网盘下载并输入密码解压伪装压缩包

* **行为序列与强迫交互**：
  1. 受害者打开诱饵 `.docx`（例如 `Letter Head.docx`），阅读正文中的公文说明后，点击文档内嵌的 Google Drive 链接下载受密码保护的 `.rar` 归档（Trend Micro 观察到测试环境中 Internet Explorer 在弹出保存提示前即会将文件预缓存至 `INetCache`；另外在部分样本中解压密码统一设置为 `DD-MM-YYYY` 格式日期字符串，如与通知日期一致）。
  2. 受害者依据文档内附的密码手动解压 RAR 归档，目录下立即出现多份极具迷惑性的文件：既有正常的掩护 Word 文档（`Internal Letter.docx`、`Letter Head.docx`），也有图标或文件名伪装成文档的合法可执行程序（如将合法的 `adobe_licensing_wf_helper.exe` 重命名为 `List of terrorist personnel at the border.exe`），以及前缀带有 Office 临时锁文件符号 `~$` 的伪装文档（`~$Evidence information.docx`、`~$List of terrorist personnel at the border.docx`）。
  3. 而在 2025 年 Setup Factory 变种中，受害者点击运行安装包 `IRSetup.exe` 后，程序立刻在 `%ProgramData%\session\` 下混合释放合法组件与恶意文件，同时在前台直接打开泰语项目诱饵 PDF 吸引目标注意力。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Google Drive 加密压缩包引导与前台 PDF 分散注意力机制）】**
> * The document lures users into downloading a malicious password-protected archive with the embedded link. The files can then be extracted inside via the password provided in the document.（该文档诱导用户通过内嵌链接下载受密码保护的恶意归档，随后使用文档中提供的密码解压内部文件。）
> * また、IRSetup.exeは、タイ人向けに作成されたPDF文書を画面上に表示させます。これは、標的ユーザの関心を引き付け、背後で不正なペイロードが動いていることに気づかれないようにする作戦です。（此外，IRSetup.exe 会在屏幕上展示一份面向泰国受众制作的反犯罪电话白名单 PDF 文档，以此吸引目标用户的注意力，使其察觉不到后台正在运行的恶意载荷。）

#### 阶段 3：白加黑 DLL 侧加载、伪装文档解密与反杀软注入

* **行为序列与强迫交互**：
  1. **两级连续白加黑侧加载（`TONEINS` → `TONESHELL`）**：
     * 受害者双击看似报告实为合法 Adobe 二进制的 `List of terrorist personnel at the border.exe`，该白程序立即侧加载同目录恶意 `libcef.dll`（`TONEINS`）。
     * `libcef.dll` 读取同包内伪装成 Open XML 文档的 `~$Evidence information.docx`（内含隐藏在 `ZIPFILERECORD` 结构体 `frData` 成员中的 PE 文件），以单字节 XOR 解密出第二阶段白程序并调用执行，再次侧加载伪装成临时文件的 `~$List of terrorist personnel at the border.docx`（`TONESHELL`），部分变种进一步由 `IntelCpHDCPSvc.exe` 侧加载 `coreclr.dll` 连向 C&C。
  2. **三组件管道协同侧加载（Unit 42 东南亚政府案）**：
     * `PwmTower.exe`（Trend Micro 密码管理器合法组件）侧加载 `nw.dll` / `nw_elf.dll`（持久化组件），按当前权限创建服务 `DISMsrv` 或计划任务/注册表项 `TabletPCInputServices` / `TabletInputServices`，随后释放并拉起下一级；
     * Embarcadero `Brcc32.exe` 侧加载 `rw32core.dll`（网络通信组件），连接 `www.uvfr4ep[.]com` 并通过命名管道（Pipes）向功能组件下发指令；
     * Windows 系统程序 `Consent.exe` 侧加载 `secur32.dll`（功能组件），执行命令、文件读写、键盘记录与屏幕截取。
  3. **2025 年 ESET 环境感知 + `MAVInject` 注入 `waitfor.exe`**：
     * `IRSetup.exe` 启动 EA 合法程序 `OriginLegacyCLI.exe` 侧加载 `EACore.dll`（TONESHELL 变体）。
     * `EACore.dll` 检测系统是否运行 ESET 进程 `ekrn.exe` 和 `egui.exe`：若检测到 ESET 存在，则调用 `regsvr32.exe` 注册自身触发 `DLLRegisterServer`，先拉起 Windows 原生工具 `waitfor.exe`，再滥用 Windows 合法工具 `MAVInject.exe <PID> /INJECTRUNNING <DLL>` 将恶意代码注入 `waitfor.exe` 间接执行；若未检测到 ESET，则通过自定义**异常处理器**直接调用 `WriteProcessMemory` 与 `CreateRemoteThreadEx` 注入 `waitfor.exe`。
  4. **UAC 提权绕过与白程序遮罩**：
     * 针对 Windows 10 UAC，依次动用开源 UACME 改造工具 `ABPASS`（劫持 `ms-settings` ProgID 到 `aaabbb32` 后拉起 `fodhelper.exe` / `computerDefaults.exe`）、`CCPASS`（写入 `ApplicationAssociationToasts` 屏蔽弹窗提醒，调用未公开 API `UserAssocSet` 劫持 `ms-windows-store` 并通过 `WSReset.exe` 触发）以及劫持 `%windir%` 环境变量滥用 `SilentCleanup` 服务执行 `c:\users\public\1.exe`。
     * `COOLCLIENT` 与 `TROCLIENT` 还会专门检查 `avp.exe`（卡巴斯基）是否存在，无 `avp.exe` 则走 `CMSTPLUA` COM 接口绕过 UAC，存在则切换为 `AppInfo RPC` 服务或令牌操纵（Token manipulation）；其中 `COOLCLIENT` 若检测到自身进程名含 `.pdf` 或 `.jpg` 后缀，还会自动打开掩护文档 `work.pdf`。
* **真实诱骗原话 / 界面文案**：

> **【样本调试弹窗及掩护文档原话（Trend Micro 逆向还原）】**
> * TONESHELL 样本（SHA-256：`d950d7d9402dcf014d6e77d30ddd81f994b70f7b0c6931ff1e705abe122a481a`）导出函数调试消息框文本：`"Tao"`、`"zhang!"`（与 C&C 主机用户名 `"TaoZongjie"` 及事件名 `"By:Taozongjie"` / `"taozongjie"` 呼应）

![阶段 3 实景（报告原图）：Earth Preta 新型投递链攻击流程图（Trend Micro 原图 Figure 3），展示含密码加密 RAR 通过白程序连续两级 DLL 侧加载与伪装 DOCX/PDF 掩护过程](../assets/report_screenshots/p5_apt/www-trendmicro-com-8592bd2244_24ee9116.png)

#### 阶段 4：内网侦察、凭据窃取、USB 蠕虫扩散与滥用合法软件运维

* **行为序列与强迫交互**：
  1. **内网测绘与安全工具滥用**：利用 `LadonGo`（`smbscan`、`pingscan`、`sshscan`）、`NBTScan`、`AdFind`（重命名 `a.logs` 输出 `Domain_users_light.txt` 等）、`Impacket` 收集域内用户与机器信息；甚至反过来滥用目标机构内网已部署的 **ESET 远程管理代理 `ERAAgent.exe`** 下发 `C:\Windows\Temp\ra-run-command-<uuid>.bat` 批量执行侦察并投递更多后门。
  2. **域控与高价值人员锁定**：使用 `Hdump.exe`（`h64.exe`）`-a` 参数、`Mimikatz`（重命名 `l.doc`）读取 `lsass.exe` 及执行 `DCSync`（导出至 `log.txt`），并通过 `Vssadmin` 创建卷影副本窃取域控 `Ntds.dit` 与 `SYSTEM` 启动密钥；同时调用系统 `wevtutil` 检索 Windows 安全日志 **Event ID 4624**（成功登录）与 **4672**（特权登录），精准定位特定政府人员的常用终端并重点渗透。
  3. **多家族后门冗余驻留**：除 PlugX、TONESHELL、PUBLOAD（伪装正常域名 HTTP 头与 TLS `17 03 03` 魔数通信）、CLEXEC（清除事件日志）外，还部署 Bitdefender `BDReinit.exe`（`net.exe`）侧载 `ShadowPad`（注入 `wmplayer.exe` → `dllhost.exe`，注册服务 `DataCollectionPublisingService` / `DapSvc`）；当主后门异常崩溃时，攻击者通过已植入的 `China Chopper` WebShell 接入，临时利用 Notepad++ `GUP.exe` 侧载 `libcurl.dll` 启动 Cobalt Strike 排查修复后迅速删除以隐藏踪迹。
  4. **可移动介质摆渡（USB 蠕虫）**：运行 `USB Driver.exe` 侧加载 `u2ec.dll`（`Worm.Win32.HIUPAN`，含中文 PDB 路径 `G:\project\APT\U盘劫持\new\u2ec\Release\u2ec.pdb`）与 `rzlog4cpp.dll`（`ACNSHELL`），感染接入的 U 盘并生成 `autorun.inf` 目录实现物理隔离网络扩散，同时通过 `ncat.exe` 向 `closed[.]theworkpc[.]com` 建立反向 Shell。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前端诱骗对话（属内网横向与后渗透阶段）。

#### 阶段 5：自定义加密打包与持久化自动化外传收割

* **行为序列与强迫交互**：
  1. **常规工具与启动项持久化采集**：利用系统已安装的 WinRAR / `rar.exe`（或通过 `certutil.exe` 从 `103[.]159[.]132[.]91` 下载伪装为 `rar1.exe` 的 WinRAR，再从 `103[.]159[.]132[.]181` 拉取工具）按特定扩展名或整目录压缩机密文件，并在启动目录写入持久化脚本 `autorun.vbs`，在每次开机时自动归档新增敏感文件，随后经伪装为 `log.log` 的合法 `curl` 或 FTP 上传至控制端 FTP 服务器、`ftp.1fichier[.]com` 或 Dropbox。
  2. **定制加密外传工具 `NUPAKAGE` 与 `ZPAKAGE`**：
     * 必须携带正确口令参数（如 `notebook`、`comeon`、`update`、`start`）方可执行；默认只搜刮 `.doc`、`.docx`、`.xls`、`.xlsx`、`.ppt`、`.pptx`、`.pdf`，并**刻意跳过文件名以 `$` 或 `~` 开头的文件**（避开系统临时文件以及攻击者自己投放的伪装诱饵 PE 文件）。
     * 运行后生成伪造 ZIP 头（前 `0x100` 字节）单字节 XOR 加密的日志 `xxx.zip` 与自定义二进制打包文件 `xxx.z`（`NUPAKAGE` 用分隔符 `55 55 55 55 AA AA AA AA FF FF FF FF 99 99 99 99` 切分文件块；`ZPAKAGE` 以 zlib 压缩后用密钥 `qwerasdf` 执行 XOR 加密），确保外传数据全程脱离标准压缩格式特征。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗提示文案。

---

### 真实样本静态逆向与代码对抗特征

1. **伪装 `.docx` 隐藏 PE 载荷与 PUBLOAD 多层解密（Trend Micro 披露）**：
   * `~$Evidence information.docx` 等伪装文件具备合法 Open XML 轮廓，实则将下一阶段 PE 文件藏匿于归档最后一个 `ZIPFILERECORD` 结构体的 `frData` 成员中，由 `libcef.dll`（TONEINS）单字节 XOR 解密并定位 PE 头释放落地。
   * **PUBLOAD HTTP 变体协议与解密链**：外层伪装标准 HTTP 请求头 + 合法主机名，Body 前 3 字节固定为 TLS 应用数据魔数 `17 03 03` 后跟 2 字节长度，先以硬编码 RC4 密钥 `78 5A 12 4D 75 14 14 11 6C 02 71 15 5A 73 05 08 70 14 65 3B 64 42 22 23 20 00 00 00 00 00 00 00` 解密并校验首字节 `0x06`，再以 9 字节 XOR 密钥 `23 BE 84 E1 6C D6 AE 52 90` 解出最终支持命令执行（如 `0x1B` 上传、`0x1E` 命令启动）的后门。
2. **2025 年 Setup Factory + `MAVInject` 注入对抗链（Trend Micro 2025 披露）**：
   * `EACore.dll`（TONESHELL 变体）将所有导出函数指向同一恶意入口，检测 `ekrn.exe`/`egui.exe` 后经 `regsvr32.exe` 调用 `DLLRegisterServer`，并执行：
   ```text
   Mavinject.exe <目标进程 PID> /INJECTRUNNING <恶意 DLL 名称>
   ```
   * 猎捕命令特征：`processFilePath:*ProgramData\session\OriginLegacyCLI.exe AND objectCmd:*Windows\SysWOW64\waitfor.exe" "Event19030000000"`；使用 `CoCreateGuid` 生成受害者唯一 ID 并保存于 `current_directory\CompressShaders` 实现持久化跟踪。
3. **UAC 绕过注册表修改与定制外传命令（Trend Micro 披露）**：
   * `ABPASS` 注册表劫持：
     * `HKEY_USERS\<SID>-1001_Classes\aaabbb32\shell\open\command` `(Default)` = `argv[1]`
     * `HKEY_USERS\<SID>-1001_Classes\ms-settings\CurVer` `(Default)` = `aaabbb32`
   * `NUPAKAGE`（PDB：`D:\Project\NEW_PACKAGE_FILE\Release\NEW_PACKAGE_FILE.pdb`）调用格式：`malware.exe passcode start end chunk -s extension_A extension_B ...`（如 `comeon 2022-01-01 2022-12-31 4096`）。
4. **关联本地已归档 Mustang Panda 外交诱饵实样（`2e879dd6`，2026-06-23）**：
   * **原始诱饵文件名**：`MNE_Readout_Alice_Rufo_Briefing_Ankara_Summit_22Jun2026.lnk`（首次捕获于 `2026-06-23`，紧随 6 月 22 日安卡拉峰会次日投递）。
   * **本地二进制实测特征**：标准 Windows Shell Link 文件（魔数 `4c000000`，体积 `2,195` 字节），可打印明文串直接指向 `cmd.exe`（`C:\Windows\System32\cmd.exe`）。
   * **归档记录的同源投递链**：关联情报样本记录显示其采用零外联“反搜父 ZIP 切片”对抗孤立沙箱——由 `cmd /c powershell -w h` 在 `$Home` 下递归搜索同名归档 `MNE_Readout_...zip`，跳过偏移 `1,029` 字节读取载荷并借大小写混淆 `'Writ'+'EAlLb'+'ytEs'` 写出 `$Home\yqbm.np` 触发后续侧载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Earth Preta Updated Stealthy Strategies - Trend Micro](https://www.trendmicro.com/zh_hk/research/23/c/earth-preta-updated-stealthy-strategies.html)
  * [Earth Preta Mixes Legitimate and Malicious Components to Sidestep Detection - Trend Micro (2025)](https://www.trendmicro.com/ja_jp/research/25/c/earth-preta-mixes-legitimate-and-malicious-components-to-sidestep-detection.html)
  * [Cyberespionage Attacks Against Southeast Asian Government Linked to Stately Taurus - Unit 42](https://unit42.paloaltonetworks.com/stately-taurus-attacks-se-asian-government)
* **真实下载样本**：
  * **Mustang Panda (Earth Preta) `MNE_Readout_Alice_Rufo_Briefing_Ankara_Summit_22Jun2026.lnk`**（`2026-06-23` · live_malwarebazaar）：SHA-256 `2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7` | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MustangPanda_(Earth_Preta)_2e879dd65f29_2e879dd65f29a3785e37e1cc4c5dfe66e61c71e7304fc9d4fd1cf70fd660fce7.zip`；解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MustangPanda_(Earth_Preta)_2e879dd65f29a378.lnk`
