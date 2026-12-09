# [APT] ValleyRAT（Winos 4.0 / 银狐）假税务稽查与单字节篡改签名内核Rootkit

* **攻击类型**：政企财税钓鱼（冒充税务机关发送“税务稽查抽查”附件与钓鱼网站）＋SEO 投毒/恶意广告/Telegram 仿冒办公与 VPN 软件引流＋BYOVD（自带漏洞驱动）强杀受保护安全进程＋单字节篡改 Authenticode 未认证时间戳绕过驱动黑名单＋商业化/泄漏构建器衍生内核 Rootkit 远控木马
* **活跃时间与地区**：
  * **时间线**：2022 年起（银狐最初开展逐利型网络犯罪）→ 2023 年初（首个 ValleyRAT 公开分析报告发布，同年构建器源码/程序开始流出；驱动编译时间戳可追溯至 2023-04-23）→ 2024 年（转向兼具经济勒索/欺诈与 APT 式间谍窃密的混合模式；2024-06 GitHub 现身 `Rat-winos4.0-gh0st` 开发目录结构；2024-11 通过恶意 MSI 安装包、CleverSoar、Nidhogg rootkit 针对中越用户）→ 2025 年 1 月（第一波税务波次：紧随台湾财政部 2025-01-08 营利事业 CFC 稽查选案公告，冒充国税局向企业财务发送税务稽查 PDF）→ 2025 年 3 月 25–26 日（GitHub 公开泄漏 `winos4.0` 完整构建器/控台 `Quick.exe`，PE 编译时间 2025-03-26 04:10:15 UTC）→ 2025 年 4 月（扩展至日本目标）→ 2025 年 5 月末起（Check Point 观测到“一体式加载器”在野爆发，滥用未入黑名单的微软签名驱动 `amsdk.sys` v1.0.600；厂商发布补丁 `wamsdk.sys` v1.1.100 后，攻击者迅速对其时间戳单字节篡改绕过哈希黑名单）→ 2025 年 8 月 28 日（Check Point 发布驱动滥用专题披露）→ 2025 年 10 月（协同投递 Gh0st RAT 变体 `HoldingHands`）→ 2025 年 12 月 10 日（Check Point 发布构建器与 Rootkit 插件全量逆向报告）→ 2025 年 12 月中旬（第二波：扩散至东南亚多国，利用假税务网站投递合法签名 RMM 工具 `ClientSetup.exe`）→ 2026 年 2 月（第三波：通过马来语假税务网站投递伪装成 WhatsApp 备份工具的 Python 窃密木马）。
  * **地区与定量指标**：重点面向**中国大陆、中国台湾地区**财务税务与政企人员，并逐步波及**日本、马来西亚、菲律宾、泰国、印度尼西亚、新加坡、印度**等东亚与南亚多国，整体呈现全球化扩散。2024 年 11 月至 2025 年 11 月期间，Check Point 在野共捕获约 **6,000 个** ValleyRAT 相关样本，其中约 **85%** 集中出现于近 6 个月（与构建器公开泄漏时间吻合）；在野样本涵盖 **30 个** 不同构建器变体与 **12 个** Rootkit 驱动变体（其中 **7 个** 驱动在调查时仍持有未吊销且符合微软 2015-07-29 前交叉签名例外规则的过期证书，可在全量开启 HVCI 与 Secure Boot 的最新 Windows 11 上直接加载）；构建器内含 **19 个** 编译好的“主插件”（32/64 位共 **38 个** DLL），VS 工程结构中另列有 **27 个** “辅助插件”；一体式加载器约 **75%** 未加壳，内置 `TERMINATE_PROCESS_LIST` 硬编码 **192 个** 安全软件进程名；Rootkit `ForceDeleteFile()` 自动针对 **54 个** 360、火绒、腾讯、金山、卡巴斯基内核驱动路径执行强力删除。
* **涉事软件与样本**：
  * **威胁组织与关联家族**：银狐（Silver Fox / Void Arachne），主力模块化远控 `ValleyRAT`（又称 `Winos` / `Winos 4.0`）；关联载荷 `HoldingHands`（Gh0st RAT 变体）、`Blackmoon`、同源商业工具 `Sun-RAT`（`https://www.sun-rat.com/`）；第二波滥用合法商业 RMM 工具（数字签名：`SyncFutureTec Company Limited`，证书指纹：`F9EAAB0F05BD38A251427A05F95386CA7CEDDCE8`，命名格式 `[ipv4]ClientSetup.exe`）；第三波伪装 `WhatsAppBackup` 的 Python 窃密木马。
  * **诱骗载体、钓鱼域名与投递通道**：
    * 假冒税务/政务文书：发件人伪装 `National Tax Administration`（借用被盗泄露的台湾新竹清华大学邮箱账号发信），附件 `List of Companies Involved in Tax Inspection.pdf`（SHA-256: `e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc`）；腾讯云 COS 存储投递链接 `https://6-1321729461.cos.ap-guangzhou.myqcloud[.]com/lnstaller.msi` 与 `https://00-1321729461.cos.ap-guangzhou.myqcloud[.]com/2024.7z`（压缩包内含 `python311.dll` 侧载载荷与 `查看10.exe`）。
    * 假冒税务与仿冒软件钓鱼域名（Sekoia 披露 40 余个）：`googlevip[.]icu`、`oytdwzz[.]shop`、`yvxyngw[.]cn`、`gov[.]incometax[.]click`、`wgooglegoogle[.]com`、`ksdfuefagfrukayhfka[.]eu[.]cc`、`rdhrse[.]qpon`、`cocdex[.]cn`、`nao[.]nnnwin[.]vip`、`googlehfgj[.]cyou`、`fhauifhyileydhfl[.]com`、`megamovielord[.]com`、`fzdoor[.]vip`、`amvcoins[.]vip`、`peyvz[.]com`、`sdyteq[.]shop`、`ksudeu[.]nanguanglu[.]com`、`domainct[.]com`、`host-hunter[.]com`、`domainca[.]top`、`fghs[.]shlowcarbon[.]com`、`jinmai[.]vip`、`opkllasyy[.]shop`、`fdfhddfss[.]top`、`udste[.]xidyuyedg[.]qpon`、`swy[.]juanseguros[.]com`、`primetechstocks[.]com`、`juanseguros[.]com`、`mohaazon[.]com`、`fkfjrvfa[.]cn`、`zibenbang[.]vip`、`zptsgryw[.]cn`、`betooo[.]vip`、`czxfdz[.]com`、`sgeshex[.]vip`、`eaxwwyr[.]cn`、`wwfygid[.]biz[.]id`、`sgegdvip[.]vip`、`morecoworking[.]com`、`yigushengjin[.]com`、`gofjasj[.]help`、`isyraw[.]quidoaehse[.]icu`、`xueshirencai[.]com`、`gfmqvip[.]vip`。
  * **滥用驱动与 Rootkit 样本（SHA-256）**：
    * 旧版 Zemana 驱动 `ZAM.exe` v3.0.0.000（Windows 7 等旧系统兼容）：`9c394dcab9f711e2bf585edf0d22d2210843885917d409ee56f22a4c24ad225e`
    * 微软签名 WatchDog Antimalware 驱动 `amsdk.sys` v1.0.600（Windows 10/11 绕过黑名单）：`12b3d8bc5cc1ea6e2acd741d8a80f56cf2a0a7ebfa0998e3f0743fcf83fabb9e`
    * WatchDog 补丁驱动原版 `wamsdk.sys` v1.1.100：`5af1dae21425dda8311a2044209c308525135e1733eeff5dd20649946c6e054c`
    * **单字节篡改签名时间戳变体** `wamsdk.sys` v1.1.100：`0be8483c2ea42f1ce4c90e84ac474a4e7017bc6d682e06f96dc1e31922a07b10`
    * `Driver Plugin.dll` 内嵌 64 位 Rootkit `KernelQuick_Hidden.sys`（设备名 `HiddenGate`，服务名 `kernelquick`）：`2aa029088c04eb10b056c18fcc39395936e6f01ee9ebdeed2558e4899116ee86`
  * **代表性一体式加载器、构建器与载荷哈希（SHA-256）**：
    * 构建器/控台 `Quick.exe`（32 位 PE）：`9e82fe6322585d613c8409fa445394e2e38f24ef85733b8dafcfa3ce8dc23517`
    * 驱动插件 `Driver Plugin.dll`：32 位 `79daa001c67dc83bdd6189417ccf4bf83ea5da4c6211bbac91c1d7d55f76fa5f` / 64 位 `14b85b07bfdd134e709ff973871d75d33ecca964457373b76b34a70183c2b1d0`
    * `上线模块.dll`（Online Module）：32 位 `9f456f3125d7f6ce907e13ec637b9b8c6e4a43b1c9f352d233cfebbc2d0fff32` / 64 位 `93e75eada1b8f155bdb41c1af0f7d7ea390b280c6f49c8834c11af2e8f6c3a1c`
    * `登录模块.dll`（Login Module）：32 位 `90f24d6175e1b5fac4e2844e77554ff03dec2174f18c07c008699af540fe2788` / 64 位 `6f79ee17dbb75d1ed7e0535a7b498c2249d538c0836d6ecee16fec491b200ce9`；在野捕获 `登录模块.dll`：`9b31557a9783ddf903c07be098fb553f627f79e1f855aca7a344cd9dac06ba28`
    * 一体式加载器代表样本：`57f37bc0519557cf3f4c375fd04900a4d5afb82e3b723c6b9d0f96dc08eea84d`、`b26aecc21da159c0073ecde31cc292d87c8674af8c312776d2cc9827e5c1ad6a`、`d24fffc34e45c168ea4498f51a7d9f7f074d469c8d4317e8e2205c33a99b5364`、`fc97ad46767a45f4e59923f96d15ec5b680a33f580af7cc4e320fb9963933f26`（伪装内部名 `Runtime Broker`）、`35c3d28468c397673704f744e4622ebe42393d59c0bbf54a2cf5a79e35a3b420`（滥用单字节篡改版 `wamsdk.sys`）等
  * **C2 节点**：
    * ValleyRAT C2（Check Point 披露，主控节点集中于中国香港与内地云商）：`47.239.197.97:52116/52117`（阿里云香港）、`8.217.38.238:8888`（阿里云香港）、`156.234.58.194:52110/52111`（Yancy Limited 香港）、`156.241.144.66:52139/52160`（AROSS-AS 香港）、`1.13.249.217:9527/9528`（深圳腾讯）
    * Sekoia 披露第一波 C2：`9010.360sdgg[.]com`（配置落地 `c:\users\public\download\bb.jpg`）；第二波 RMM 文件名 C2 示例：`45.119.55[.]66ClientSetup.exe`；第三波 Python Stealer C2：`xqwmwru[.]top`（`154.201.87[.]124`，`/upload_large.php`、`/upload_status.php`、`/admin/login.php`，钓鱼站同网段 `154.201.87[.]75`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假税务稽查通知、SEO 投毒与仿冒软件精准引流

* **行为序列与强迫交互**：
  1. **第一波（2025 年 1 月，台湾/日本税务稽查附件诱骗）**：攻击者踩准台湾地区财政部 2025 年 1 月 8 日发布“营利事业 CFC 稽查选案即将开始”的政务时间窗口，利用泄露后被盗用的台湾新竹清华大学邮箱账号，向企业收件人发送冒充“国税局（National Tax Administration）”的简短钓鱼邮件，要求转交公司财务人员查收涉税稽查企业名单 PDF 附件。
  2. **第二/三波（2025 年 12 月–2026 年 2 月，东南亚与马来西亚假税务网站）**：攻击者在钓鱼邮件中改用贴合当地税务机关公文口吻的文案，嵌入仿冒印尼、马来西亚等国税务门户的钓鱼链接（如 `gov[.]incometax[.]click`、`154.201.87[.]75`），诱导受害者点击跳转假冒官网下载“稽查通知”压缩包（`.zip` / `.rar`）。
  3. **日常黑产分发（2022–2026 年持续并行）**：同步通过搜索引擎优化投毒（SEO Poisoning）、恶意搜索广告及 Telegram 频道，伪装成热门游戏、AI 工具、翻墙 VPN、WPS/办公软件及加密聊天工具安装包，诱骗个人及企业财务办公人员主动下载运行。
* **真实诱骗原话 / 界面文案**：

> **【第一波税务稽查钓鱼邮件（Sekoia 英文还原版）】**
> * 发件人：`"National Tax Administration"`（国税局）
> * 收件人：`"Official Website External Use"`（官方网站对外专用）
> * 主题：`"List of Companies Suspected in Tax Audit"`（税务稽查疑涉企业名单）
> * 附件名：`"List of Companies Involved in Tax Inspection.pdf"`（税务检查涉及企业名单.pdf）
> * 邮件正文：`"Please forward this to your company’s finance officer to collect the documents."`（请转发给贵公司财务负责人以领取相关文件。）
>
> **【仿冒财政部《113 年度税务稽查随机选案结果公告》PDF 原文（Sekoia 英文还原版）】**
> * 标题：`"Ministry of Finance, R.O.C. 【Year 113】1260 — Year 113 Tax Audit Random Selection Results Announcement"`（财政部 【113年】1260 — 113 年度税务稽查随机选案结果公告）
> * 正文节选：`"The selected audit indicators are based on situations from Year 112 to Year 113, including suspected legal violations or irregularities. For serious legal cases, investigations may be extended retroactively and relevant parties will be notified. ... The list of enterprises selected for tax audit in Year 113 is announced as follows: All enterprises are advised to conduct self-checks"`（本次选案稽查指标依据 112 至 113 年度涉嫌违法或异常情形选定；重大违法案件将追溯调查并通知相关单位……113 年度税务稽查中选企业名单公告如下：请各企业先行开展自查）

#### 阶段 2：恶意 PDF 点击跳转、侧载投递与伪装系统报错反分析

* **行为序列与强迫交互**：
  1. **PDF `/Annot` 隐藏点击区与 DLL 侧载**：受害者打开伪装税务公告 PDF 并点击页面上的隐藏链接区域（`/Annot` 对象）后，浏览器立即从腾讯云 COS 存储桶（`myqcloud[.]com`）下载第二阶段压缩包（`2024.7z` 或 `lnstaller.msi`）；压缩包解压出白加黑侧载组合 `查看10.exe` 与 `python311.dll`，由 `python311.dll` 作为 shellcode 加载器拉起 ValleyRAT 并将配置写入 `c:\users\public\download\bb.jpg`。
  2. **一体式加载器运行与环境反探测**：在 Check Point 分析的一体式加载器攻击流中，受害者解压运行 `.rar` 内的 `.exe` 或侧载 `.dll`（内部伪装名常为 `Runtime Broker`）。程序首先检测虚拟机、沙箱及 Hypervisor（仅放行攻击者开发机名 `DESKTOP-T3N3M3Q`、`DESKTOP-03AMF90`、`WIN-VMHH95J6C26`），部分样本还会请求 `http://ip-api[.]com/json` 核验外网出口 ISP/ORG 是否属于 `Microsoft Corporation`、`Beijing Qihu Technology Company Limited`、`Google LLC` 或 `Google Cloud (asia-northeast1)`。若命中分析环境，程序立即弹出伪装系统报错提示并终止运行。
  3. **多波次变种载荷落地**：在第二波（2025-12）中，压缩包直接释放带 `SyncFutureTec Company Limited` 合法数字签名的中国商业 RMM 客户端 `[ipv4]ClientSetup.exe`，借文件名参数注入 C2 地址而不破坏原厂签名；在第三波（2026-02）中，马来语假税务站点则直接释放伪装为 WhatsApp 备份工具的 Python 窃密器（驻留互斥锁 `%TEMP%\whatsapp_backup.lock` 并打包 `C:\WhatsAppBackup\WhatsAppData.zip`）。
* **真实诱骗原话 / 界面文案**：

> **【反沙箱命中时显示的伪装系统错误弹窗】**
> * `"The program does not support your configuration."`（该程序不支持您的系统配置。）

#### 阶段 3：BYOVD 脆弱驱动强杀安全软件与单字节篡改签名内核 Rootkit 提权隐蔽

* **行为序列与强迫交互**：
  1. **持久化驻留**：一体式加载器创建目录 `C:\Program Files\RunTime`，释放自身副本为 `RuntimeBroker.exe`，创建自启动服务 `Termaintor`（故意拼写错位以致敬开源 PoC `Terminator`）及内核驱动服务 `Amsdk_Service`。
  2. **双版本 BYOVD 强杀 192 个安全进程**：加载器依据受害主机 Windows 版本选择释放驱动至 `Amsdk_Service.sys` 并调用 `NtLoadDriver` 加载——Windows 7 等老系统使用已知漏洞驱动 `ZAM.exe`（v3.0.0.000）；Windows 10/11 现代系统则投递微软签名且未上黑名单的 WatchDog Antimalware 驱动 `amsdk.sys`（v1.0.600）。加载后打开设备 `amsdk`，`KillEDRMain` 遍历 Base64 编码的 **192 个** 安全软件进程列表（涵盖 360、火绒、腾讯电脑管家、金山毒霸、2345 安全卫士、Microsoft Defender、ESET、卡巴斯基等），依次发送 `0x80002010`（注册自身白名单）与 `0x80002048`（任意进程终止）IOCTL，直接强杀带 PP/PPL 内核保护的安全进程。
  3. **单字节篡改补丁驱动绕过哈希封杀**：WatchDog 厂商发布补丁 `wamsdk.sys`（v1.1.100）修复了非特权用户访问命名空间的 LPE 漏洞但仍未校验终止目标的 PP/PPL 属性。银狐迅速捕获该补丁驱动，仅篡改 `WIN_CERTIFICATE` 结构中微软 RFC 3161 时间戳未认证属性里的 **1 个字节**，在完全保留微软有效数字签名链、通过最新 Windows 11 校验的同时生成全新 SHA-256 哈希，直接绕过基于文件哈希的驱动拦截库。
  4. **ValleyRAT `Driver Plugin.dll` 内核 Rootkit 部署与强删 AV 驱动**：当控制端下发 `驱动插件`（`Driver Plugin.dll`）时，其内置基于开源 `Hidden` 改写的 64 位 Rootkit 驱动（使用 2013–2014 过期但满足 2015-07-29 前交叉签名例外规则的被盗证书签名，可在全量开启 HVCI 与 Secure Boot 的 Windows 11 上加载）。除正常加载外，还可启用 **Stealth Mode**：先执行 `ipconfig /release` 与 `ipconfig /renew` 短暂中断网络告警回传，再利用 `MalSeclogon` 技术窃取 `dwm.exe` 令牌并修改 `TEB->ClientId.UniqueProcess` 伪造父进程为 `dwm.exe` 悄然注册服务 `kernelquick`（设备 `HiddenGate`）。Rootkit 初始化后自动调用 `ForceDeleteFile()` 强力删除 360、火绒、腾讯、金山、卡巴斯基 **54 个** 内核驱动文件，屏蔽文件/目录/注册表项，并将攻击者写入 `HKLM\SOFTWARE\IpDates` 的用户态 shellcode 通过 APC 注入 `dwm.exe` 或任意指定 PID。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的交互界面话术（本阶段主要在后台以静默系统服务与内核驱动对抗完成）。

#### 阶段 4：反射加载核心插件上线与全能远控、桌面锁屏交谈及窃密收割

* **行为序列与强迫交互**：
  1. **一级上线与反射加载**：一体式加载器将解码后的 `上线模块.dll`（64 位 UPX 压缩 DLL 头部拼接反射加载 shellcode stub）注入 `svchost.exe` 等系统进程，将配置中逆序存储的 IP 与端口还原后，使用 XOR 密钥 `363636003797e4383a36` 加密连回阿里云/腾讯云香港或内地 C2。
  2. **按需投递主控与窃密插件**：操作员研判高价值目标后（通常绕过安全实验室沙箱），下发 `登录模块.dll`（内含 `EnumWindows` 回调 `EnumFunc` 轮询网络分析工具窗口并休眠 20 秒规避动态分析），并依据业务目标（如财务人员微信/企业微信、网银操作或政企敏感数据）从构建器 **19 个主插件** 中按需反射加载：
     * 屏幕与终端接管：`差异屏幕`、`高速屏幕`、`后台屏幕`（支持隐藏桌面浏览器自动化操作）、`娱乐屏幕`（libx264 视频流）、`远程终端`（交互式 `cmd.exe`）、`远程交谈`（**锁屏集成远程对话框**，可用于直接向受害者施压或欺诈沟通）。
     * 敏感信息窃取：`键盘记录`（含剪贴板实时收割）、`文件管理`、`语音监听`/`播放监听`、`视频查看`、`查注册表`、`代理映射`（多路复用反向代理）、以及工程结构中的辅助插件（微信/QQ 数据库解密、`Telegram` 自动打包上传、浏览器存储密码解密等）。
     * 若在第三波 Python 窃密变体中，木马则直接打包本机敏感凭据与数据，以定制请求头 `User-Agent: WhatsAppBackup/1.0` 通过 HTTPS 上传至 `https://xqwmwru[.]top/upload_large.php`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * ValleyRAT 主插件列表包含 `远程交谈（Remote Chat）` 模块，支持在锁定受害者屏幕的同时弹出集成的远程交谈界面。

---


![阶段 1 实景（报告原图）：微信群内转发的伪造“一业一查”税务双随机抽查通知及“仅支持电脑下载查看”话术截图](../../assets/report_screenshots/p1_perm/www-cverc-org-cn-36e32d053e_f3f2107b.png)

![阶段 1 实景（报告原图）：微信群内转发的伪造“税务内参”随机稽查名录公示及“使用电脑下载到桌面解压才能查阅”话术截图](../../assets/report_screenshots/p1_perm/www-cverc-org-cn-36e32d053e_d930570b.png)

![阶段 3 实景（报告原图）：银狐木马注册 UserDataSvc_26a30 / WpnUserService_26a30 系统服务（自动启动、本地系统权限）实现持久驻留](../../assets/report_screenshots/p1_perm/www-cverc-org-cn-36e32d053e_2372ec01.png)


![阶段 3 实景（报告原图）：Detect It Easy 静态分析显示 Silver Fox 64 位 UPX 加壳一体化加载器伪装为系统组件 Runtime Broker](../../assets/report_screenshots/p1_perm/research-checkpoint-com-dcfa536db2_3a3c4058.png)

### 真实样本静态逆向与代码对抗特征

* **ValleyRAT 构建器 / 控台结构与 PE 资源内嵌**：
  * Check Point 对 GitHub 泄漏的 `winos4.0` 构建器（`Quick.exe`，32 位 PE，编译时间 `2025-03-26 04:10:15 UTC`）及 `Rat-winos4.0-gh0st`（2024-06）VS 工程结构比对发现，`Quick.exe` 资源节点 `PLUGINS64` / `PLUGINS` 中直接封装了 19 个主插件的 32 位与 64 位编译产物，包括 `上线模块.dll`、`登录模块.dll`、`驱动插件.dll`、`远程交谈.dll`、`后台屏幕.dll`、`键盘记录.dll`、`代理映射.dll`、`压力测试.dll` 等，且与商业远控官网 `sun-rat.com` 展示的界面高度同源。

![静态逆向实景（报告原图）：GitHub 公开泄漏的 WinOS 4.0 构建器与控台仓库（含中英文《winos4 软件违法使用免责声明》与控台.zip）](../../assets/report_screenshots/p1_perm/research-checkpoint-com-8c8a83f8c1_55615756.png)

![静态逆向实景（报告原图）：ValleyRAT（Silver Fox Winos）Visual Studio 插件工程目录结构（Main plugin 与 Auxiliary plug-ins）](../../assets/report_screenshots/p1_perm/research-checkpoint-com-8c8a83f8c1_ad69225e.png)

![静态逆向实景（报告原图）：Quick.exe 构建器 PE 资源节点 PLUGINS64 中内嵌的各主插件二进制布局](../../assets/report_screenshots/p1_perm/research-checkpoint-com-8c8a83f8c1_dff5aab8.png)

* **WatchDog `amsdk.sys` 漏洞利用与 PP/PPL 强杀核心代码（Check Point PoC 还原）**：
  * 驱动在调用 `IoCreateDeviceSecure` 时配置了严格 DACL（`D:P(A;;GA;;;SY)(A;;GA;;;BA)`），却遗漏 `FILE_DEVICE_SECURE_OPEN` 标志，导致攻击者打开 `\Device\amsdk\anyfile` 子路径即可绕过 DACL 校验获取完整设备句柄；`TerminateProcessById` 仅检查关键进程（Critical）标志而忽略 PP/PPL，允许先以 `0x80002010` 注册自身再以 `0x80002048` 任意强杀安全进程：

```c
#define IOCTL_REGISTER_PROCESS 0x80002010
#define IOCTL_TERMINATE_PROCESS 0x80002048
// Loading the amsdk.sys driver
DWORD pidTerminate = 1337; // Pid of process to be killed, PP/PPL processes possible
DWORD pidRegister = GetCurrentProcessId();
HANDLE hDevice = CreateFileA("\\\\.\\amsdk\\anyfile", GENERIC_READ | GENERIC_WRITE, NULL, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL);
DeviceIoControl(hDevice, IOCTL_REGISTER_PROCESS, &pidRegister, sizeof(pidRegister), NULL, 0, NULL, NULL);
DeviceIoControl(hDevice, IOCTL_TERMINATE_PROCESS, &pidTerminate, sizeof(pidTerminate), NULL, 0, NULL, NULL);
```

* **单字节篡改签名逃逸（`wamsdk.sys` v1.1.100）**：
  * 攻击者修改补丁驱动 `wamsdk.sys` 的 PE `WIN_CERTIFICATE` 结构内 RFC 3161 计数器时间戳（Counter-signature）未认证属性中的 **1 个字节**。由于该字段不纳入主 Authenticode 摘要计算，Windows 内核仍校验证书链有效并允许加载，而整文件 SHA-256 哈希改变，成功规避静态哈希黑名单。
* **内核 Rootkit（`Driver Plugin.dll` / `KernelQuick_Hidden.sys`）关键对抗函数**：
  * 用户态控制端导出 `DropAndInstallRootkit()`、`GetProcID_dwm()`（通过 `FileProcessIdsUsingFileInformation` 精准定位 `dwm.exe` PID）、`CreateProcessMalseclogon()`（篡改 `TEB->ClientId.UniqueProcess` 并窃取 `dwm.exe` 令牌调用 `CreateProcessWithTokenW`/`CreateProcessWithLogonW` 实现 PPID 欺骗）。
  * 内核驱动基于开源 `Hidden` 改写，移除易引发现代系统 `PatchGuard`（原文作 PageGuard）蓝屏的进程断链隐藏逻辑，保留文件/目录/注册表隐藏与进程句柄降权保护（配置键 `KernelQuick_HideFsFiles`、`KernelQuick_ProtectedImages`、`KernelQuick_StealthMode` 等），并新增三大能力：
    1. `UMInjection()` / `UMInjectionRoutine()` / `UMInject()`：从 `HKLM\SOFTWARE\IpDates` 读取 shellcode，通过 IOCTL `0x222144` 或初始化线程向 `dwm.exe` / 指定 PID 队列内核与用户态 APC 注入；
    2. `ForceDeleteFile()`：通过自定义 `IRP_MJ_CREATE`、`IRP_MJ_SET_INFORMATION`（重置只读等属性）、`FileDispositionInformation` 并临时分离内存映射 Section 对象绕过文件锁，开机或经 IOCTL `0x222140` 强删 54 个 AV/EDR 驱动；
    3. `SetDriverStartType_SystemStart()`：将 `kernelquick` 服务启动类型从按需启动提升为 `SERVICE_SYSTEM_START` 以实现系统级先发驻留。
* **Check Point 公开 YARA 检测规则（针对未入黑名单 `amsdk.sys` / 篡改版 `wamsdk.sys`）**：

```yara
import "pe"

rule watchdog_antimalware_driver_64bit_ver11100
{
    meta:
        description = "Detects 64-bit, valid-signed WatchDog Antimalware driver, version 1.1.100"
        author = "Jiri Vinopal @ Check Point Research"
        hash = "5af1dae21425dda8311a2044209c308525135e1733eeff5dd20649946c6e054c"
        hash = "0be8483c2ea42f1ce4c90e84ac474a4e7017bc6d682e06f96dc1e31922a07b10"
    condition:
        // Detect PE
        uint16(0) == 0x5a4d and uint16(uint32(0x3c)) == 0x4550 and
        // Detect 64-bit Windows drivers
        uint16(uint32(0x3C) + 0x5c) == 0x0001 and uint16(uint32(0x3C) + 0x18) == 0x020b and
        // Detect OriginalFilename "wamsdk.sys" and FileVersion "1.1.100"
        pe.version_info["OriginalFilename"] == "wamsdk.sys" and pe.version_info["FileVersion"] == "1.1.100" and
        // Detect only signed drivers, not a real verification
        pe.number_of_signatures > 0 and for all i in (0..pe.number_of_signatures -1):
            (pe.signatures[i].verified)
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cracking ValleyRAT: From Builder Secrets to Kernel Rootkits - Check Point Research](https://research.checkpoint.com/2025/cracking-valleyrat-from-builder-secrets-to-kernel-rootkits)
  * [Chasing the Silver Fox: Cat & Mouse in Kernel Shadows - Check Point Research](https://research.checkpoint.com/2025/silver-fox-apt-vulnerable-drivers)
  * [Silver Fox: The only Tax Audit Where Fine Print Installs Malware - Sekoia](https://www.sekoia.com/blog/silver-fox-the-only-tax-audit-where-the-fine-print-installs-malware)
* 同案合并归档补充哈希（源自合并前同实例条目 `[APT] 银狐SilverFox与ValleyRAT假税务稽查与仿冒办公软件财务U盾盗刷.md`）：`156f31b37ee0d6e7f87cdc94dcd2d3b084b2e15da08bd8588e17d6bdc43159fe`、`1886e9fb95c4b1a62ae192e688f583f9d4c444f02082a7768041603517f52f52`、`35fbedfafa9a2267d8eab711ce0e9db66dca304a4b4379d7a965ce3893b51fc1`、`64ee7a2e6259286311c8ba1c7b6d30e1e52fe78befcfd1b71b291c788f3e3e6a`、`a57dd44b7bc6233496657867cf053199213289f58c1c3c8d4eb565ed3707deb1`
* [CVERC 国家计算机病毒应急处理中心：警惕「银狐」木马利用金税四期/五期名义传播 (2024-11-22)](https://www.cverc.org.cn/head/zhaiyao/news20241122-yinhu.htm)
* [CVERC：关于防范「银狐」木马年末针对财务人员攻击的预警报告 (2024-12-20)](https://www.cverc.org.cn/head/zhaiyao/news20241220-yinhu-2.htm)
* [安全内参·奇安信：仿冒 DeepSeek 官方客户端投递银狐木马分析 (2025-02)](https://www.secrss.com/articles/76358)
* [央视新闻·CVERC：警惕针对财税人员的所得税汇算木马病毒 (2025-04-25)](https://news.cctv.com/2025/04/25/ARTImRQthoBuCLhaQxRyYKZL250425.shtml)
* [Fortinet: Massive Winos 4.0 Campaigns Target Tax & E-Invoice Users (2026-02)](https://www.fortinet.com/blog/threat-research/massive-winos-40-campaigns-target-taiwan)
* [CVERC：关于防范银狐木马利用临时工作群双后缀名单钓鱼的预警 (2026-05-21)](https://www.cverc.org.cn/head/zhaiyao/news20260521-yhyj.htm)
* [安全内参·CNCERT：银狐「镜昙（G02）」专攻金融财税分支深度剖析 (2026-10)](https://www.secrss.com/articles/95000)
