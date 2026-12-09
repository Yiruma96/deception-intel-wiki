# [APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载

* **攻击类型**：APT 鱼叉式网络钓鱼与武器化快捷方式/文档投递（Spear-Phishing LNK & EPS Exploit Documents）— 滥用原生 LOLBAS（`Pester.bat` / PowerShell 空引号拆词混淆）、合法签名程序 DLL 侧载（`vlc.exe` / `VMwareCplLauncher.exe` / `SystemSettings.exe` / `dpapimig.exe`）、计划任务分钟级持久化及定制远控木马（BADNEWS / Dropping Elephant x86 RAT）
* **活跃时间与地区**：2015 年 12 月首次被披露并持续活跃至 2025–2026 年（2018 年 1–3 月针对南亚巴基斯坦军政与核能机构；2025 年 6 月筹备域名基础设施、2025 年 7 月定向攻击土耳其精确制导导弹与国防工业；2025–2026 年持续出现仿冒巴基斯坦政府/警务部门与内部审查诱饵的 LNK 变体） · 印度次大陆（巴基斯坦、南亚）、中国及全球外交/经济关联机构（东南亚、欧洲、美国）与土耳其国防工业 · 涉及国防、能源、金融、政府、IT、航空、NGO、智库与制药行业；土耳其占据全球 65% 无人机出口市场且与巴基斯坦深化防务合作期间遭定点侦察；单次行动至少投递 5 个载荷组件并注册高频驻留任务
* **涉事软件与样本**：
  * **威胁组织别名**：Patchwork / Dropping Elephant / Quilted Tiger / Monsoon
  * **仿冒身份与诱饵载体**：仿冒 WASET 国际无人机学术会议（`ICUVS 2025: 19. International Conference on Unmanned Vehicle Systems`）邀请快捷方式 `Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.lnk`（本地实样名亦见 `.pdf.lnk`）；仿冒土耳其国家 Linux 发行版项目 Pardus（`Pardus – TÜBİTAK`，官网 `pardus.org.tr`）与土耳其阿纳多卢通讯社（Anadolu Agency）；仿冒巴基斯坦陆军晋升、巴基斯坦原子能委员会（PAEC）、巴基斯坦内政部公文（Word EPS 漏洞文档）；仿冒内部舞弊调查文档 `Suspected_Internal_Fraud.lnk`、巴基斯坦旁遮普省平安城市局（`psca.gop.pk`）年度报告 `Report_2026.lnk` 及图像文档 `PICT.lnk`
  * **滥用白程序与侧载组件**：合法签名 `vlc.exe`（VideoLAN）+ 恶意 `libvlc.dll`（内部项目名 `newdll.dll`）、合法微软计划任务工具 `schtasks.exe`（重命名为 `Winver.exe`）、微软 Pester 测试框架批处理 `Pester.bat`、合法签名 `VMwareCplLauncher.exe` + 恶意 `vmtools.dll` + 伪装为 `MSBuild.exe` 的 BADNEWS 后门、`SystemSettings.exe` + `SystemSettings.dll`、`dpapimig.exe` + 恶意 `SAMLIB.dll`
  * **恶意域名、Dead Drop 与 C2 基础设施**：载荷投递域 `expouav[.]org`（2025-06-25 注册，仿冒 `waset.org`）、C2 域 `roseserve[.]org`（2025-06-23 注册，指向 `2.56.127[.]187`，AS35913 DEDIPATH-LLC / AS44477 STARK-INDUSTRIES，PTR 记录 `tk99671283030[.]avanetco[.]com`）；仿冒政务/投递域 `cabinetdivisionpakgov[.]org`、`psca-gop[.]org`、`pakdigital[.]org`；历史 BADNEWS Dead Drop 解析源（`feed43[.]com/8166706728852850.xml`、`feed43[.]com/3210021137734622.xml`、`www.webrss[.]com/createfeed.php?feedid=49966`、`feeds.rapidfeeds[.]com/88604/`）与 C2 IP（`185.203.118[.]115`、`94.156.35[.]204`）
  * **核心样本 SHA-256 与本地归档**：
    * `341f27419becc456b52d6fbe2d223e8598065ac596fa8dec23cc722726a28f62`（土耳其无人机大会诱饵 `.lnk`，`5,231` 字节，已入库 `样本总库_All_Samples`）
    * `588021b5553838fae5498de40172d045b5168c8e608b8929a7309fd08abfaa93`（掩护文档 `Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.pdf`）
    * `4cc729b554326ccc62205d46b95353dcb34cadf095b904e941814e902e0925b2`（下载名 `lama` → `vlc.exe`）
    * `2cd2a4f1fc7e4b621b29d41e42789c1365e5689b4e3e8686b80f80268e2c0d8d`（下载名 `lake` → `libvlc.dll`）
    * `013c013e0efd13c9380fad58418b7aca8356e591a5cceffdb910f7d8b0ad28ef`（下载名 `dalai` → `Winver.exe`）
    * `89ec9f19958a442e9e3dd5c96562c61229132f3acb539a6b919c15830f403553`（加密 Shellcode `vlc.log`）
    * `8b6acc087e403b913254dd7d99f09136dc54fa45cf3029a8566151120d34d1c2`（解密后 x86 PE RAT，139.37 KB，编译时间戳伪造为 `2024-07-26`；2024 年 11 月旧版 x64 DLL：`01a635a11a140aef906efe9db22fb66b0d6510e1e702870c4c728099fd5ab455`）
    * `79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7`（`Suspected_Internal_Fraud.lnk`，`4,240` 字节，已入库 `样本总库_All_Samples`）
    * `045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd`（`Report_2026.lnk`，`3,762` 字节，已入库 `样本总库_All_Samples`）
    * `67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f`（`PICT.lnk`，`3,706` 字节，已入库 `样本总库_All_Samples`）
    * Unit 42 披露之恶意 Word 文档：`a67220bcf289af6a99a9760c05d197d09502c2119f62762f78523aa7cbc96ef1`、`07d5509988b1aa6f8d5203bc4b75e6d7be6acf5055831cc961a51d3e921f96bd`、`fd8394b2ff9cd00380dc2b5a870e15183f1dc3bd82ca6ee58f055b44074c7fd4`、`b8abf94017b159f8c1f0746dca24b4eeaf7e27d2ffa83ca053a87deb7560a571`、`d486ed118a425d902044fb7a84267e92b49169c24051ee9de41327ee5e6ac7c2`；BADNEWS 载荷：`290ac98de80154705794e96d0c6d657c948b7dff7abf25ea817585e4c923adb2`（MD5 `79ad2084b057847ce2ec2e48fda64073`）、`ab4f86a3144642346a3a40e500ace71badc06a962758522ca13801b40e9e7f4a`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标研判与高仿军政/学术诱饵定向投递

* **行为序列与强迫交互**：
  1. **土耳其国防工业无人机会议诱饵线（2025 年 6–7 月，Arctic Wolf 披露）**：Patchwork 提前近两个月完成基础设施筹备——2025 年 6 月 12–18 日配置 VPS `2.56.127[.]187`，6 月 23 日注册 C2 域名 `roseserve[.]org`（先后高仿土耳其阿纳多卢通讯社与官方支持的 Pardus Linux 项目页面），6 月 25 日注册载荷域名 `expouav[.]org`，精准仿冒将于 2025 年 7 月 28–29 日在土耳其伊斯坦布尔举办的合法学术会议“ICUVS 2025: 19. International Conference on Unmanned Vehicle Systems”（原站点 `waset.org`）。随后在 2025 年 7 月向土耳其某精确制导导弹与火箭系统制造商研发人员发送鱼叉式钓鱼邮件，投递恶意快捷方式 `Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.lnk`（本地实样 `341f2741` 大小 `5,231` 字节）。
  2. **巴基斯坦政务与内部审计恐吓 LNK 变体线（2025–2026 年本地实样）**：同一工具链持续向南亚巴基斯坦政务与办公人员投递多主题 `.lnk` 诱饵，包括以“涉嫌内部舞弊调查”制造紧迫心理压力的 `Suspected_Internal_Fraud.lnk`（`4,240` 字节，外联仿冒巴基斯坦内阁司域名 `cabinetdivisionpakgov[.]org`）、将巴基斯坦旁遮普省平安城市局官网后缀 `.gop.pk` 替换为 `.org` 的 `Report_2026.lnk`（`3,762` 字节，外联 `psca-gop[.]org`，引用 `msedge.exe` 作为图标来源以伪装年度 PDF 报告），以及以图像文件为幌子的 `PICT.lnk`（`3,706` 字节，外联 `pakdigital[.]org`，同样借 `msedge.exe` 伪装图标）。
  3. **早期南亚军政 Word EPS 文档线（2018 年 1–3 月，Unit 42 披露）**：攻击者向巴基斯坦核能组织（如巴基斯坦原子能委员会）、内政部及陆军相关人员投递武器化合法 Word 文档，文档主题紧贴巴基斯坦陆军近期晋升名单等敏感军政事务，内嵌针对 `CVE-2015-2545` 与 `CVE-2017-0261` 的恶意 EPS（Encapsulated PostScript）漏洞利用载荷。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼投递文件名与真实仿冒学术会议文案】**
> * `Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.lnk`（2025 年伊斯坦布尔无人机系统会议，诱导国防与导弹研发人员双击查看日程）
> * `"ICUVS 2025: 19. International Conference on Unmanned Vehicle Systems"`（直译：“ICUVS 2025：第 19 届国际无人机系统会议” — 直接复制自合法网站 `waset.org` 并包含原会议编号，于 2025 年 7 月 28–29 日召开）
> * `Suspected_Internal_Fraud.lnk` / `Suspected_Internal_Fraud.pdf`（直译：“涉嫌内部舞弊”，利用内部审计恐吓心理迫使目标立即打开核查）
> * `Report_2026.lnk` / `Report_2026.pdf`（以巴基斯坦平安城市局 2026 年度报告名义诱导双击）
> * `PICT.lnk` / `PICT.pdf`（以图片文档名义诱导点击查看）
>
> **【仿冒 C2 站点伪装页面标题】**
> * `"Pardus – TÜBİTAK"`（仿冒土耳其科学技术研究理事会开发的 Pardus 操作系统官网 `pardus.org.tr`，点击“Turkish language”即跳转至真实官网以掩人耳目）

#### 阶段 2：双击触发 LOLBAS 静默下载与真实 PDF 掩护麻痹

* **行为序列与强迫交互**：
  1. **伊斯坦布尔无人机大会线**：目标在资源管理器双击 `.lnk` 快捷方式后，后台直接借助 Windows 原生签名的 PowerShell 测试框架批处理（`Pester.bat`，路径为 `C:\Program Files\WindowsPowerShell\Modules\Pester\3.4.0\bin\Pester.bat`）或直接拉起 `powershell.exe`（相对路径 `..\..\..\..\Windows\System32\WindowsPowerShell\v1.0\powershell.exe`），并传入执行策略绕过与进度静默参数 `-ep 1`、`$ProgressPreference = 'SilentlyContinue'`，屏蔽界面下载进度条。
  2. **同步拉取五件套与假扩展名落地**：PowerShell 经 `Wget`/`iwr` 从 Cloudflare 保护的投递站点 `expouav[.]org` 下载 5 个文件，并采用扩展名混淆规避落地扫描（在文件落地至 `C:\Windows\Tasks\` 后重命名去除多余字符还原可执行扩展名）：
     - 从 `waset.org` 原样复制资产生成的真实外观诱饵手册 `Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.pdf`，立即在前台弹出供受害者浏览，消除异常感知；
     - 合法 VLC 播放器：`lama` → 重命名为 `C:\Windows\Tasks\vlc.exe`；
     - 恶意侧载 DLL：`lake` → 重命名为 `C:\Windows\Tasks\libvlc.dll`；
     - 合法微软任务计划工具 `schtasks.exe`：`dalai` → 重命名为 `C:\Windows\Tasks\Winver.exe`；
     - 加密 Shellcode 数据文件：`vlc.log` 写入 `C:\Windows\Tasks\vlc.log`。
  3. **2025–2026 LNK 变体与空引号拆词执行**：在 `Suspected_Internal_Fraud.lnk`、`Report_2026.lnk` 和 `PICT.lnk` 中，脚本同样先设置 `$ProgressPreference = 'SilentlyContinue'`，使用空单引号拆词（`iw''r`、`s''ap''s`、`r''e''n`、`c''p''i`）分别从 `cabinetdivisionpakgov[.]org`、`psca-gop[.]org/AM/B1`、`pakdigital[.]org/gd/b4` 下载对应的 PDF 诱饵至 `C:\Users\Public\`，调用 `saps`（`Start-Process`）和 `c''p''i` 立即在前台展示 PDF 文档，同时在后台同步写入侧载白程序与恶意 DLL。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Arctic Wolf 指出，攻击者从合法会议站点 `waset.org` 拷贝全套页面素材与会议编号生成几乎一模一样的 `Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.pdf`，在双击 `.lnk` 后立即弹出作为视觉诱饵，以在后台静默下载其余组件时分散目标注意力；同样地，巴基斯坦政务/审计 LNK 样本在前台立即打开 `Suspected_Internal_Fraud.pdf`、`Report_2026.pdf` 或 `PICT.pdf` 令受害者误以为打开了正常公文。

#### 阶段 3：合法程序 DLL 侧载与分钟级计划任务持久化

* **行为序列与强迫交互**：
  1. **伊斯坦布尔无人机大会线（VLC 侧载 + 伪装计划任务）**：LNK 内嵌 PowerShell 调用已落盘并重命名为 `Winver.exe` 的合法 `schtasks.exe`，创建每分钟触发一次的计划任务 `NewErrorReport`，拉起合法签名的 `C:\Windows\Tasks\vlc.exe`；`vlc.exe` 启动时自动侧载同目录的恶意 `libvlc.dll`。
  2. **2025–2026 LNK 变体线**：
     - `Suspected_Internal_Fraud.lnk` 将 `lama` 与 `lake` 重命名为 `C:\Windows\Tasks\vlc.exe` 与 `libvlc.dll`，通过 `&(g''cm sch*) /c''r''e''a''te /Sc minute /tn WindowsErrorReport /tr C:\Windows\Tasks\vlc /f` 注册每分钟执行的假系统报错任务，并附带 `e''r''a''s''e *d.?n?...` 通配符清理指令（实测样本字节在该处被截断）；
     - `Report_2026.lnk` 在 `C:\Users\Public` 释放 `SystemSettings.exe`、`SystemSettings.dll`、`vcruntime140.dll`、`msvcp140.dll` 与 `readme.DAT`，创建每分钟任务 `GoogleReport` 拉起 `$b\SystemSettings`；
     - `PICT.lnk` 在 `C:\Users\Public` 释放合法白文件 `dpapimig.exe` 与恶意 `SAMLIB.dll`、`vcruntime140.dll`、`msvcp140.dll`、`Cisco.lib`，通过 `/''tn GoogleTaskMachineQ /t''r $b\dpapimig /f` 注册每分钟计划任务。
  3. **早期 BADNEWS 线（VMware 侧载）**：Word 文档触发 EPS 漏洞 Shellcode 后，在 `%PROGRAMDATA%\Microsoft\DeviceSync\` 释放合法签名程序 `VMwareCplLauncher.exe`、恶意 `vmtools.dll` 及伪装为 Visual Studio 工具的 BADNEWS 后门 `MSBuild.exe`。执行 `VMwareCplLauncher.exe` 侧载 `vmtools.dll`，由后者创建名为 `BaiduUpdateTask1` 的计划任务，每分钟拉起一次 `MSBuild.exe`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗界面文案（全过程由后台脚本与计划任务静默完成）。

#### 阶段 4：内存解密加载、主机侦察与多渠道 C2 窃密控守

* **行为序列与强迫交互**：
  1. **Dropping Elephant x86 RAT 内存解密与环境侦察（2025 年 7 月）**：恶意 `libvlc.dll` 使用固定密钥 `76bhu93FGRjZX5hj876bhu93FGRjX5` 对 `C:\Windows\Tasks\vlc.log` 进行运行时解密，直接在 `vlc.exe` 进程内存空间加载 139.37 KB 的 x86 PE 载荷（编译时间戳被篡改为 `Fri Jul 26 09:12:19 2024` 以对抗时间线溯源）。载荷创建互斥体 `Sessions\1\BaseNamedObjects\ghjghkj` 防止多开，依次通过 `GetComputerNameW`、`GetUserNameW`、系统固件信息查询、CPU 特征及系统时间/性能计数器检测进行反沙箱与主机画像；随后以 `Mozilla/5.0` UA 访问外部连通性检查站点（`iplocation.net/?cmd=ip-country` 等）获取出口 IP 与地理位置。
  2. **屏幕截图与远程指令执行**：木马通过 `CreateStreamOnHGlobal` 与 `GetSystemMetrics` 截取受害者屏幕并保存为 JPG 上传至 C2 `roseserve[.]org`（通过 `/post` 接口及 `YcKOjLMxiwCZfSS//comrCVPEffFiPvF.php` 路径通信）——针对接入内网远程服务器查阅机密图纸或研发资料而本地不落盘的军工目标尤为致命。木马使用标准 C 函数 `strtok` 以 `$` 为分隔符解析服务器下发指令，并通过 `CreateThread` 并发调度 7 类核心指令：`3Up3`（远程下载文件并附加 `.exe` 运行）、`3gjdfghj6`（经 `cmd.exe` 执行命令并回传结果）、`3ngjfng5`（上传窃密文件）、`3APC3`（读取本地文件并通过 `QueueUserAPC` 向目标进程注入 Shellcode）、`3SC3`（实时截屏回传）以及 `3gnfm9`、`3CRT3`。
  3. **BADNEWS 死信箱解析与窃密回传（2018 年）**：BADNEWS 启动后创建互斥体 `com_mycompany_apps_appname_new`，在 `%TEMP%` 下维护 `9PT568.dat`（受害者 UUID）、`TPX498.dat`（键盘记录）、`edg499.dat`（感兴趣文件清单）及 `TPX499.dat`（屏幕截图暂存）。木马首先访问 `feed43[.]com`、`webrss[.]com`、`rapidfeeds[.]com` 等合法 RSS/Web 服务充当 Dead Drop Resolver，抓取 `[[` 与 `]]` 之间的载荷，经“Base64 解码 → 移位异或自定义解码 → 二次 Base64 解码 → Blowfish ECB 解密”还原出真实 C2 IP（如 `185.203.118[.]115`）。随后按固定格式打包主机指纹（`uuid=...#un=...#cn=...#on=...#lan=...#nop=#ver=1.0`），将敏感文档（`.xls`、`.xlsx`、`.doc`、`.docx`、`.ppt`、`.pptx`、`.pdf`）、键盘记录与截屏经额外插入 `=`/`&` 混淆、Base64 编码及 AES-128 加密后，通过硬编码 URI（常规通信 `//e3e7e71a0b28b5e96cc492e636722f73//4sVKAOvu3D//ABDYot0NxyG.php`；文件上传 `\e3e7e71a0b28b5e96cc492e636722f73\4sVKAOvu3D\UYEfgEpXAOE.php`）回传 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的界面文案（纯后台静默窃密）。

---

### 真实样本静态逆向与代码对抗特征

1. **LNK 静默启动与混淆命令行（Arctic Wolf 报告 + 本地落盘实样字节核验）**
   * **Arctic Wolf 披露之伊斯坦布尔无人机会议载荷关键命令**：
     ```powershell
     "sleep 1;$ProgressPreference = 'SilentlyContinue'"
     saps "C:\Windows\Tasks\Winver" -a "/Create", '/sc', 'minute', '/tn', 'NewErrorReport', '/tr', "C:\Windows\Tasks\vlc", '/f';
     ```
   * **本地实样 `341f2741`（`5,231` 字节）LNK 实测串表特征**：内部字节串直接指向微软签名批处理 `C:\Program Files\WindowsPowerShell\Modules\Pester\3.4.0\bin\Pester.bat` 并联动 `WindowsPowerShell`，利用原生脚本 LOLBAS 代理执行命令。
   * **本地实样 `79192cba`（`Suspected_Internal_Fraud.lnk`，`4,240` 字节）实测 UTF-16LE 命令行特征**：
     - 采用相对路径 `..\..\..\..\Windows\System32\WindowsPowerShell\v1.0\powershell.exe` 提升跨盘符/环境兼容性；
     - 命令全线采用空单引号拆词对抗静态关键字匹配：`iw''r`（`Invoke-WebRequest`）、`s''ap''s`（`Start-Process`）、`r''e''n`（`Rename-Item`）、`c''p''i`（`Copy-Item`）、`&(g''cm sch*) /c''r''e''a''te`（动态查找 `schtasks`）、`e''r''a''s''e`；
     - 从 `hxxps://cabinetdivisionpakgov[.]org/download/fetch/list8/11712/view/a04fc0f4-...` 下载掩护文档 `C:\Users\Public\Suspected_Internal_Fraud.pdf` 并立即 `saps` 展示，同时下载 `lama`/`lake` 重命名为 `C:\Windows\Tasks\vlc.exe` 与 `libvlc.dll`，注册每分钟任务 `/Sc minute /tn WindowsErrorReport /tr C:\Windows\Tasks\vlc /f`。
   * **本地实样 `045d995d`（`Report_2026.lnk`，`3,762` 字节）实测特征**：
     - 指向 `powershell.exe`，以 `$ProgressPreference = 'SilentlyContinue'` 静默运行，从 `hxxps://psca-gop[.]org/AM/B1` 等路径下载 `Report_2026.pdf`、`SystemSettings.exe`、`SystemSettings.dll`、`vcruntime140.dll`、`msvcp140.dll`、`readme.DAT` 至 `C:\Users\Public`；
     - 通过 `&(g''cm sch*) /c''r''e''a''te /''S''c minute /''tn GoogleReport /t''r $b\SystemSettings /f` 建立持久化，并以 `msedge.exe` 作为图标来源。
   * **本地实样 `67eb386f`（`PICT.lnk`，`3,706` 字节）实测特征**：
     - 以 `powershell.exe -w 1 $ProgressPreference='SilentlyContinue'` 静默执行，从 `hxxps://pakdigital[.]org/gd/b4` 等路径拉取 `PICT.pdf`、合法白文件 `dpapimig.exe`、恶意 `SAMLIB.dll`、`vcruntime140.dll`、`msvcp140.dll` 与 `Cisco.lib` 至 `C:\Users\Public`；
     - 通过 `/''tn GoogleTaskMachineQ /t''r $b\dpapimig /f` 注册每分钟计划任务，同样以 `msedge.exe` 作为图标来源并使用 `iw''r`、`r''en` 等空单引号拆词。

2. **Dropping Elephant x86 RAT 协议与代码演进（Arctic Wolf 披露）**
   * **架构与减依赖演进**：由 2024 年 11 月的 x64 DLL（`01a635a1...`）转向精简依赖的 x86 PE（`8b6acc08...`），放弃 `memcmp` 等标准库调用而改用原始内存比对循环，C2 响应体使用 `strtok` 按 `$` 分隔后交由 `CreateThread` 分发。
   * **YARA 检测特征串（Arctic Wolf Labs 公开）**：包含 `%s=33up$!!$%s$!!$%s`、`%s=uep$@$%s$@$%s`、`%s=error@$$@%s@$$@%s`、`%s=%s!$$$!%s`、`%s=%s!@!%s!@!%lu` 等结构化 HTTP POST 载荷格式标记。

3. **BADNEWS 通信格式与加密参数（Unit 42 披露）**
   * **Dead Drop 解析算法**：从 `[[...]]` 提取字符串后依次执行 Base64 解码、自定义字节移位/异或（`(val << 4 + next) ^ 0x23` 后循环左移 3 位）、二次 Base64 解码及 Blowfish ECB 解密（静态密钥十六进制 `F0E1D2C3B4A5968778695A4B3C2D1E0F0011223344556677`）。
   * **POST 回传加密与指令集**：先清除数据流中混入的干扰字符 `=` 与 `&`，Base64 解码后使用 AES-128（静态密钥 `DD1876848203D9E10ABCEEC07282FF37`）解密；支持指令 `0`（自毁退出）、`4`（上传文件列表 `edg499.dat` 并重启实例）、`5`（上传指定文件）、`8`（上传键盘记录 `TPX498.dat`）、`13`（复制至 `adbFle.tmp` 并上传）、`23`（截屏至 `TPX499.dat` 并上传）、`33`（下载并执行新进程）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dropping Elephant APT Group Targets Turkish Defense Industry - Arctic Wolf](https://arcticwolf.com/resources/blog/dropping-elephant-apt-group-targets-turkish-defense-industry)
  * [Patchwork Continues to Deliver BADNEWS to the Indian Subcontinent - Unit 42](https://unit42.paloaltonetworks.com/unit42-patchwork-continues-deliver-badnews-indian-subcontinent)
* **真实下载样本**：
  * **样本 1（土耳其无人机大会 LNK）**：SHA-256 `341f27419becc456b52d6fbe2d223e8598065ac596fa8dec23cc722726a28f62`（MalwareBazaar 实样） | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork-PesterBat-UAV-LNK_341f27419bec_341f27419becc456b52d6fbe2d223e8598065ac596fa8dec23cc722726a28f62.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork-PesterBat-UAV-LNK_341f27419becc456.lnk`
  * **样本 2（内部舞弊恐吓 LNK）**：SHA-256 `79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7`（MalwareBazaar 实样） | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork-VLCSideload-LNK_79192cba1c70_79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork-VLCSideload-LNK_79192cba1c7037e1.lnk`
  * **样本 3（仿巴基斯坦平安城市局 Report_2026 LNK）**：SHA-256 `045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd`（MalwareBazaar 实样） | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork_(Dropping_Elephant)_045d995dee9b_045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork_(Dropping_Elephant)_045d995dee9b3fba.lnk`
  * **样本 4（PICT.lnk + dpapimig 侧载）**：SHA-256 `67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f`（MalwareBazaar 实样） | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork-APT_67eb386f9931_67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork-APT_67eb386f99310851.lnk`
