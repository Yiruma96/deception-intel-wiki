# [APT] InvisiMole针对东欧军政外交部门投递伪装公文图标木马化自解压包案

* **攻击类型**：高级持续性威胁（APT）间谍活动 · 木马化组织内部公文与软件安装器自解压包（Trojanized SFX Archives）诱骗执行 + 协同打点升级与多链无文件/BYOVD/BYOVS 驻留
* **活跃时间与地区**：最早可追溯至 2013 年；本轮新活动自 2019 年末持续至 2020 年 6 月（2020 年 2 月观测到 Gamaredon 协同投递）· 东欧地区（目标集中于少数军事机构与外交使团）· 原文披露定量指标：高度定向且仅波及约数十台计算机，但在受害网络内共检出近 30 款被木马化的合法应用安装程序及涉密 PDF 公文
* **涉事软件与样本**：
  * **协同初始投递链（Gamaredon -> InvisiMole）**：Gamaredon `.NET` 下载器 `MSIL/Pterodo`（SHA-1：`857EEB37DB2B666981779005DD5E55CEA7A53233`）、7-Zip 自解压包（SHA-1：`303A63CE12AD42900DA257428E2FD4DE4F9829DC`、`4B8E11E0734D3109627FF8871EF7DB14C0DE9C41`）、`winapiexec` 工具（`intel_log64.exe`，SHA-1：`4A6DC6A32A777DC5DD47221BF79604BC0258A987`）、批处理脚本 `api64.cmd`（SHA-1：`6F98B12C98DA1FCFF078256970E9B8EF12139640`）与 `intel_log64.cmd`（SHA-1：`76FC2E29524C6AD58B0AF05251C419BB942CCED0`）
  * **木马化自解压伪装载体（SFX 捆绑窃取的组织内部公文与安装器，均为 SHA-1）**：
    * 组织内部窃取之 PDF 公文（未披露具体涉密文件名）
    * 常见合法软件安装器（部分代表样本）：`WebComponents.exe`（Hikvision，`125FCA6EBD82682E51364CF93C9FFA8EB4F6CA5F`）、`AIDA64.exe`（`3B923FA1E5DCB4F65DAA138BECEB123D7C431D1B`）、`poweriso6-full.exe`（`3BB2C05DEA077835A79499A0BB81410D27EEBFAF`）、`SamsungUniversalPrintDriver3.exe`（`4C13AD9AD9C134DE15F3AE5E2F0D2EC1E290DEE8`）、`Daemon.Tools.Lite.v5.0.1.0407.exe`（`728386C6D6EAF43148FE25F86E6AF248019D9842`）、`adberdr11000_ru_ru.exe`（Adobe Reader，`793F4DD2B765ECD962A053246646ED0D6144D249`）、`UltraVNC_1_2_24_X86_Setup.exe`（`8147E85E13B3624FA290F1F218647A0D1FD70204`）与 `X64`（`9B48090704C3F62D6B768780845E2D04862F5219`）、`7-Zip.exe`（`8C5F463FA79601DE38D0A77808226B1A8E67459A`）、`lanscope_setup.exe`（LanScope 员工监控，`9B1E0A22DEB124FF36FCF7ED2EA82E799B49B070`）、`epson373260eu.exe`（`CD3419B4B3958BE5BE1CAEA60A4EE98E4D427A6D`）、`putty.exe`（`D5D3A01A5944D55E5DDF1F915E88043691BE6F58`）、`WinSetupFromUSB-1-6.exe`（`D8EB2429253E82729F34373068EC350D1B2DA8AB`）、`BDUSBImmunizerLauncher.exe`（Bitdefender USB Immunizer，`DDB871AD5823BE31F5176F2B0CE149D4B6E44F24`）、`DMMultiView.exe`（Geovision，`E936E857A812690178ED049FD4A1766E281B9F1D`）
  * **四类执行链组件与伪装名**：
    * 控制面板误用链：`%STARTUP%\Control Panel.lnk`、`%APPDATA%\Control\Control.js`（SHA-1：`2402765EA67E04F151D32BF2B749B150BBD3993E`）、`%APPDATA%\Microsoft\AddIns\infocardadd.cpl`（仿冒 `infocard.cpl`，SHA-1：`9F64FEC50D4447175459AAB33BC9126F9A3370D8`）、`imageapplet.dat`
    * SMInit 利用链：Total Video Player 组件 `SMInit.exe`（`2161A471B598EA002FC2A1CC4B65DBB8DA14A88E`）、`hskin.dll`、`TVPSkin.dll`、`Settings.ini`（`E85D7F0564771C9396FDCDB9877DB0FF61C1D515`），计划任务 `MSST`
    * Speedfan 利用链：`C:\Windows\system32\mscorscvs.exe`（`srvany-ng`，`9987C0B97CB6A0239D3AF6E5A70B552E1C38810F`，注册服务 `clr_optimization_v2.0.51527_X86`）、`NGEN.exe`（`winapiexec`，`4A6DC6A32A777DC5DD47221BF79604BC0258A987`）、`NGEN.cab`、`speedfan.sys`（CVE-2007-5633）
    * Wdigest 利用链：Windows XP 版 `Rundll32.exe`（`B61A277719359582071DB4CD448D3E9D0A460B1D`）、`wdigest.dll`（`7752BD1C02E5DC7B0975FC6A1C73145A2A83D079`）、`setupSNK.exe`（`EE7D06FC93D3C608B48823D1444148327330015A`），服务 `CsPower`（拉起 `FXSCOMPOSE.dll`），计划任务 `\Microsoft\Windows\Autochk\Scheduled`
  * **最终恶意家族与 C2 基础设施**：RC2CL 后门（最多支持 87 条指令，SHA-1 如 `00EA86AAB3D616A24A5E13D592FABC26416DFDBD`）、RC2FM 后门（最多支持 19 条指令，SHA-1 如 `27FC1DCB1B3DCA3E496F799A2944E4FB070AF39C`）、TCP 下载器、DNS 隧道下载器；C2 IP：`46.165.220[.]228`、`80.255.3[.]66`、`85.17.26[.]174`、`185.193.38[.]55`、`194.187.249[.]157`、`195.154.255[.]211`；C2 域名：`153[.]re`、`adstat[.]red`、`adtrax[.]net`、`akamai.sytes[.]net`、`amz-eu401[.]com`、`blabla234342.sytes[.]net`、`mx1[.]be`、`statad[.]de`、`time.servehttp[.]com`、`upd[.]re`、`update[.]xn--6frz82g`（`update[.]移动`）、`updatecloud.sytes[.]net`、`updchecking.sytes[.]net`、`wlsts[.]net`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：先期渗透与诱饵素材窃取（协同筛选高价值内网）

* **行为序列与强迫交互**：
  1. 攻击行动分为两个明确协作层级：先由活跃的 Gamaredon 组织通过带恶意宏文档的鱼叉式钓鱼邮件突破目标内网并广泛侦察（探测安全软件、策略配置与管理员权限）。
  2. 当确认受害机构属于高价值军事或外交目标后，Gamaredon 的 `.NET` 下载器（`MSIL/Pterodo`）将目标“升级”投递至更隐蔽的 InvisiMole 工具链（借助 7-Zip SFX 与 `winapiexec` 拉取 InvisiMole TCP 下载器）。
  3. 为在高度隔离或严格管控的组织内网横向扩散，InvisiMole 主动从已失陷主机或共享服务器中窃取组织内部真实正在使用的 PDF 公文、通用工具及行业专用软件安装程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体邮件诱骗文案（先期突破由 Gamaredon 鱼叉钓鱼与恶意宏文档完成）。

#### 阶段 2：原图标元数据置换与自解压包伪装（共享服务器投毒）

* **行为序列与强迫交互**：
  1. 攻击者将窃取到的合法 PDF 公文或软件安装器（如内网软件分发服务器上的 `7-Zip.exe`、`UltraVNC`、员工监控工具 `lanscope_setup.exe` 或特定业务系统安装器）与 InvisiMole 载荷捆绑编译为特制 RAR SFX 自解压安装包。
  2. 随后攻击者使用木马化自解压包直接替换共享目录或原文件位置上的正版文件，并完整保留原文件的名称、文件图标与版本元数据。
  3. 组织内部员工在日常工作、文件流转或从中央服务器获取安装软件时，难以从资源管理器图标与属性中察觉文件已被替换，从而主动双击打开并继续向外分享该文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体文字话术（攻击者直接复用从受害机构窃取的原始合法 PDF 公文与软件安装程序名称、图标及元数据作为界面伪装，未额外构造独立欺诈文案）。

#### 阶段 3：前台正常文档/安装器展示与后台 DPAPI 长链落地

* **行为序列与强迫交互**：
  1. 受害者双击运行木马化 SFX 包后，自解压包立即在前台正常释放并打开原始 PDF 公文或启动原版软件安装界面，掩盖任何异常感知。
  2. 与此同时，内嵌的 InvisiMole 释放器在后台使用 Windows DPAPI（`CryptProtectData`）对后续载荷进行基于当前主机与用户登录凭据的逐机加密，确保安全研究人员即便获取样本也无法在受害主机之外解密。
  3. 释放器依据当前系统权限与 OS 版本部署对应的长链持久化机制（包括注册为控制面板 CPL 项的 `infocardadd.cpl`，或无需管理员权限即可利用的过期播放器 `Total Video Player` / `SMInit.exe` 栈溢出利用链，以及需高权限的 `speedfan.sys` 内核驱动利用链与 `wdigest.dll` 链）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗话术（当用户直接双击非标准 `.cpl` 文件 `infocardadd.cpl` 时仅在 Windows 7 上可能触发系统报错，正常通过 `Control.js` 隐藏窗口拉起控制面板加载则全程静默）。

#### 阶段 4：全功能隐蔽监控与多通道密传收割

* **行为序列与强迫交互**：
  1. 最终在系统白名单进程或隐蔽上下文中解密运行核心后门 RC2CL、RC2FM 及长期驻留型 DNS 隧道下载器（利用自定义 Base32 变体将指令编码至 `153[.]re` 等子域名请求，并在检测到 Wireshark/ProcMon/TCPView 等抓包分析工具时自动静默休眠 60 秒）。
  2. RC2CL 与 RC2FM 持续执行全方位间谍收割：开启摄像头与麦克风录音（调用合法 `lame.dll` 压制 MP3）、截取全屏与独立应用窗口截图、记录按键、抓取周边 Wi-Fi 列表（MAC/SSID）用于物理地理定位、监控最近打开文档及外接 U 盘与 MTP 手机照片（通过 WPD 接口），并将窃取数据按文件头魔数分装暂存后经自定义 HTTP 动词（`HIDE`、`ZVVP`、`NOP`）或加密信道外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **非 PE 载荷格式与每机加密护栏（Execution Guardrails）**：
  * 后期阶段彻底弃用标准 PE 文件结构，改用称为 **InvisiMole Blob** 的定制 Shellcode 载荷格式：以固定魔数标识架构（64 位 `64 DA 11 CE`、32 位 `86 DA 11 CE`，早期版本为 `64 FF D0 DE` / `F9 FF D0 DE`），由加载器向固定偏移写入 `GetProcAddress` 与 `LoadLibraryA` 地址后移交执行。
  * 中间及最终载荷结合 Windows DPAPI（`CryptProtectData` / `CryptUnprotectData`）与双密钥 3DES 算法实施单机绑定加密，且 Stage 6 加载器在二进制中仅保存小写文件名与注册表键名的原始二进制 SHA-1 摘要（如 `HKLM\software\microsoft\drm` 下值 `1Extylc8fC5X2PL`、`1Extylc8fC5X3PL` 等），不保留明文路径。
* **四类“自带脆弱软件/驱动（BYOVS / BYOVD）”与白利用执行架构**：
  * **控制面板误用链**：利用 Windows 控制面板加载 `.cpl` 扩展名标准 DLL 时无需导出 `CPlApplet` 接口的特性（与 Vault 7 披露手法一致），由开机启动项 `Control Panel.lnk` 触发 `Control.js` 在隐藏窗口中通过 CLSID 调用控制面板自动加载 `infocardadd.cpl`。
  * **SMInit（BYOVS）利用链**：在无管理员权限主机上携带 2007 年旧版 `E.M. Total Video Player`（`SMInit.exe`）与畸形 `Settings.ini`（利用 256 字节栈缓冲区溢出），并通过 `rundll32.exe shell32.dll,ShellExec_RundDLL` 规避 Sysinternals Autoruns 默认视图检测，以 COM 接口（`ITaskService` 等）静默注册 `MSST` 计划任务。
  * **Speedfan（BYOVD）利用链**：利用合法服务封装工具 `srvany-ng`（`mscorscvs.exe`）注册仿冒 .NET 服务的 `clr_optimization_v2.0.51527_X86`，驱动 `winapiexec` 借 `EnumUILanguagesA` 回调执行加密容器 `NGEN.cab`，利用 `speedfan.sys` 漏洞（CVE-2007-5633）进入内核态并将载荷异步 APC 注入（`KeInsertQueueApc`）至 `svchost.exe`。
  * **Wdigest（BYOVS + 改进型 ListPlanting）利用链**：先可选通过 `fodhelper.exe` / `CompMgmtLauncher.exe` 关联劫持结合共享内存 `XVD21x9DC` 完成无文件 UAC 提权，再利用计划任务创建目录 `C:\SMRTNTKY\MessageB.txt` 触发 `setupSNK.exe` 读取 `FlashConfigEnrollee` 注册表项，向自带的 Windows XP 无 ASLR 版 `wdigest.dll`（`SpInitialize`）传入 119 字节短 Shellcode 利用固定地址代码片段；后续进一步通过 `FXSCOMPOSE.dll` 隐蔽列表控件并改进 ListPlanting 注入手法——摒弃易被监控的 `WriteProcessMemory`，改用成对的 `LVM_SETITEMPOSITION` 与 `LVM_GETITEMPOSITION` 窗口消息每次向受信任进程写入 2 字节载荷，最后由 `LVM_SORTITEMS` 触发执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Digging up InvisiMole's hidden arsenal - ESET Research](https://www.eset.com/blog/en/research/digging-up-invisimole-hidden-arsenal)
  * [InvisiMole: The hidden part of the story - ESET Research White Paper](https://web-assets.esetstatic.com/wls/2020/06/ESET_InvisiMole.pdf)
