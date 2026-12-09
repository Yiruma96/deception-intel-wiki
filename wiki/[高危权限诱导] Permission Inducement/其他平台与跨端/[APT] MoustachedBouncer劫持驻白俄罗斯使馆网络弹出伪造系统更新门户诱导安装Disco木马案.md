# [APT] MoustachedBouncer劫持驻白俄罗斯使馆网络弹出伪造系统更新门户诱导安装Disco木马案

* **攻击类型**：国家背景网络间谍行动（APT）· ISP 级中间人流量劫持（AitM）触发 Windows 强制门户（Captive Portal）机制、弹出高仿系统更新页面诱导手动下载执行木马，结合伪造 SMB 共享及邮件/DNS 隧道多通道远控
* **活跃时间与地区**：至少自 2014 年（2014-11-19 发现最早 `NightClub` 样本）持续活跃至 2022 年 7 月（2023 年 8 月 10 日由 ESET 首次公开披露）；2020 年起在白俄罗斯境内启用 ISP 级 AitM 劫持与 `Disco` 工具集 · 专门针对**驻白俄罗斯外国使馆与外交人员**（在两家白俄罗斯运营商 `Unitary Enterprise A1` 与 `Beltelecom` 网络中观测到定向劫持，仅作用于特定使馆 IP 段而非全国范围），已确认波及 **4 个国家**驻白外交人员：南亚某国（Victim A，2017）、东北非某国（Victim B，2020-2022）、欧洲某国（Victim C，2020-11 及 2022-07 两次沦陷）及东欧某国（Victim D，2022-02）
* **涉事软件与样本**：
  * **伪装更新与诱饵载体**：伪造 Windows 更新门户 `http://updates.microsoft[.]com/`（`index.html`、`jdrop.js`，DNS 劫持解析至停放 IP `5.45.121[.]106`）、压缩包 `MicrosoftUpdate845255.zip` 内含 Go 释放器 `MicrosoftUpdate845255.exe`（页面文本诱骗执行 `"MicrosoftUpdate845255.msi"`）；2020 年 1 月变体 `SharpDisco` 从 `https://mail.mfa.gov.<redacted>/EdgeUpdate.exe`（`kb4480959_EdgeUpdate.exe`）下载并弹出伪造 Microsoft Edge 更新窗；2014 年 `NightClub` 释放器伪装为 `EsetUpdate-0117583943.exe`
  * **恶意家族与插件**：
    * `Disco`（Go）：`MicrosoftUpdate845255.exe`、`OfficeBroker.exe`、`aact.exe` / `outlooksync.exe` / `oracleTelemetry.exe`（Themida 加壳截图插件）、`driverpackUpdate.exe` / `DPU.exe`（PowerShell 执行器）、`sdrive.exe`（利用 `CVE-2021-1732` 本地提权）、`officetelemetry.exe` / `nod32update.exe`（基于 `revsocks` 反向代理）
    * `SharpDisco`（C#/.NET）及互通组件：`kb4480959_EdgeUpdate.exe`、`WINCMDA.EXE` / `WINCMDB.EXE`（反向 Shell 计划任务）、`WinTN.exe`（合法 Python 解释器）、`It11.exe` / `WinSrcNT.exe`（近期 `.lnk` 文件窃密）、`It3.exe`（可移动 USB 驱动器 NTFS 原始卷转储）
    * `NightClub`（C++ 模块化框架，用于启用端到端跨境 VPN 而无法在 ISP 层劫持的目标）：`creh.dll`（2014）、`metamn.dll`（2017，导出名 `DownloaderService.dll`）、`et2z7q0FREZ.cr`（键盘记录）、`sTUlsWa1.cr`（文件窃密）、`svhvost.exe` / `schvost.exe`（2020-2022 仿冒 `svchost.exe`）、`NotifyLoggers.dll` / `sysleg.ini`（录音）、`MicroServiceRun.dll` / `oreonion.ini`（截图）、`JobTesterDll.dll` / `soccix.ini`（键盘记录）、`ParametersParserer.dll` / `nullnat.ini`（DNS 隧道后门）；持久化 Windows 服务名 `WmdmPmSp`、`vAwast`
  * **网络与 C2 基础设施**：
    * AitM 虚假探测/信标域名：`updates.microsoft[.]com`、`windows.system.update[.]com`、`edgeupdate-security-windows[.]com`、`windows.network.troubleshooter[.]com`
    * AitM 链路劫持的“伪造”SMB 共享 IP（实为外网无关路由 IP，响应在出境前被 ISP 级设备注入）：`\\35.214.56[.]2`（`OfficeBroker\OfficeBroker.exe`）、`\\209.19.37[.]184`、`\\38.9.8[.]78`、`\\59.6.8[.]25`、`\\52.3.8[.]25`、`\\24.9.51[.]94`
    * `NightClub` C2 域名/IP：`centrocspupdate[.]com`（`185.87.148[.]86`）、`ocsp-atomsecure[.]com`（`185.87.151[.]130`）、`securityocspdev[.]com`（`45.136.199[.]67`）、`dervasopssec[.]com`（`45.136.199[.]129`）；DNS 隧道域名 `11.1.1.cid` / `12.1.1.cid`
    * `NightClub` 邮件 C2 账号：`smtp.seznam.cz`（`glen.morriss75@seznam[.]cz` -> `SunyaF@seznam[.]cz`）、`smtp.mail.ru`（`fhtgbbwi@mail[.]ru` -> `nvjfnvjfnjf@mail[.]ru`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标 IP 段测绘与 ISP 级联网探测劫持

* **行为序列与强迫交互**：
  1. 攻击者事先收集驻白俄罗斯外国使馆或外交人员办公网络的 IP 地址段，在白俄罗斯境内的互联网服务提供商（已观测到 `Unitary Enterprise A1` 与 `Beltelecom`）链路层实施定向中间人攻击（AitM），ESET 低置信度评估其借助了白俄罗斯法定合法拦截系统 `SORM` 的深度包检测能力。
  2. 当使馆终端接入互联网时，Windows 10 自动发起标准联网状态探测请求 `http://www.msftconnecttest.com/connecttest.txt`。
  3. 攻击者在网络传输途中篡改响应内容，使其不返回正常的 `"Microsoft Connect Test"` 字符串，诱发 Windows 系统判定当前网络位于强制门户（Captive Portal）后方，随即自动弹出浏览器窗口访问 `http://www.msftconnecttest.com/redirect`。
  4. 攻击者再次在链路层劫持 DNS 解析与 HTTP 重定向，将该请求跳转至现实互联网上并不存在的伪造微软更新域名 `http://updates.microsoft[.]com/`（在受害机上被解析至无关停放 IP `5.45.121[.]106`，使用明文 HTTP 而非 HTTPS 避开证书校验）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段在系统网络连接探测层自动完成，用户仅见系统自动弹出的门户浏览器窗口）。

![阶段 1 实景（报告原图）：MoustachedBouncer 2014 年至 2022 年针对白俄罗斯境内 4 国驻外使馆外交人员的攻击时间线](../../assets/report_screenshots/p1_perm/www-eset-com-44d5de446e_efdf507d.png)

#### 阶段 2：伪造微软官方系统更新页面与延迟模态弹窗诱导

* **行为序列与强迫交互**：
  1. 被强制门户弹出的浏览器窗口加载 `http://updates.microsoft[.]com/index.html`，页面在视觉上完整高仿微软官方 Windows Support / Windows 10 更新历史网页（包含顶部 `Microsoft`、`Windows Support`、`Windows 10 update history` 等导航与条目）。
  2. 页面同时加载远程恶意脚本 `http://updates.microsoft[.]com/jdrop.js`。脚本在页面加载完成后等待 1 秒（`setTimeout(..., 1000)`），随即调用 `jdrop()` 函数在页面中央弹出蓝色微软风格模态对话框，阻断背景内容并声称系统必须安装至关重要的安全更新。
  3. **2020 年 1 月变体（SharpDisco）**：攻击者亦曾在微软 Edge 进程从 `https://mail.mfa.gov.<redacted>/EdgeUpdate.exe` 下载载荷后，直接运行伪造的 `"Microsoft Edge Update"` 图形进度窗口掩盖后台安装动作。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Windows 系统安全更新模态弹窗（`jdrop.js` 渲染俄语界面）】**
> * 弹窗标题：`"Доступны обновления"`（"有可用更新"）
> * 弹窗正文：`"Необходимо установить критически важные обновления безопасности системы"`（"必须安装至关重要的系统安全更新"）
> * 确认按钮：`"Получить обновления"`（"Get updates" / "获取更新"）

![阶段 2 实景（报告原图）：ISP 劫持后自动弹出的伪造微软更新页面及俄语“获取更新（Получить обновления）”模态提示框](../../assets/report_screenshots/p1_perm/www-eset-com-44d5de446e_0e4c0a52.png)

#### 阶段 3：诱导点击下载更新包并手动双击执行木马

* **行为序列与强迫交互**：
  1. 受害外交人员在模态框中点击 `"Получить обновления"` 按钮后，触发 `update()` JavaScript 函数。
  2. 函数向浏览器下发下载请求，从看似官方的 URL `http://updates.microsoft[.]com/MicrosoftUpdate845255.zip` 拉取恶意压缩包，同时在页面中向受害者展示后续手动运行安装程序的引导提示文案。
  3. 受害者打开下载的压缩包并手动双击执行其中的 Go 语言恶意释放器 `MicrosoftUpdate845255.exe`（尽管页面提示中将其描述为 `.msi` 安装包）。
* **真实诱骗原话 / 界面文案**：

> **【点击“获取更新”按钮后页面展示的安装引导文案（`update()` 函数输出）】**
> * `Для установки обновлений, скачайте и запустите "MicrosoftUpdate845255.msi".`（"To install updates, download and run \"MicrosoftUpdate845255.msi\"." / "要安装更新，请下载并运行 \"MicrosoftUpdate845255.msi\"。"）

#### 阶段 4：伪造 SMB 共享持久化、提权与多通道间谍收割

* **行为序列与强迫交互**：
  1. **Disco 计划任务持久化与 SMB AitM 投毒**：`MicrosoftUpdate845255.exe` 运行后创建一个每分钟执行一次的 Windows 计划任务，从 `\\35.214.56[.]2\OfficeBroker\OfficeBroker.exe` 拉取并运行后续下载器（`35.214.56[.]2` 实为谷歌云客户 IP，流量被 ISP 层 AitM 实时截获并注入伪造 SMB 共享响应，使互联网上根本不存在可被查封的真实 C2 服务器），随后向不存在的域名 `windows.system.update[.]com` 发起 DNS 查询作为失陷信标。
  2. **本地提权与 Go 插件集群部署**：通过 `\\209.19.37[.]184`、`\\38.9.8[.]78`、`\\59.6.8[.]25`、`\\52.3.8[.]25` 等“伪造”SMB 共享下发多个 Go 插件并直接回传窃取数据至 SMB 共享目录：
     * `sdrive.exe` 利用 `CVE-2021-1732` 漏洞本地提权后运行 `C:\Users\Public\driverpack\driverpackUpdate.exe`；
     * `driverpackUpdate.exe` 与 `DPU.exe` 从 `.\idata` 读取指令并调用 `powershell.exe -NoProfile -NonInteractive` 执行，输出写入 `.\odata`；
     * `aact.exe`（保存至 `.\AActdata\<d>_<s>.dat`）、`outlooksync.exe`（保存至 `./logs/${DATETIME}.dat`）与 Themida 加壳的 `oracleTelemetry.exe` 每 15 秒截取屏幕；
     * `officetelemetry.exe` 与 `nod32update.exe` 部署基于 `revsocks` 的反向代理。
  3. **SharpDisco（2020 年）反向 Shell 与磁盘窃密**：`kb4480959_EdgeUpdate.exe` 展示伪造 Edge 更新弹窗的同时创建两个每分钟读取 `\\24.9.51[.]94\EDGEUPDATE\EDGEAIN` / `EDGEBIN` 管道给 `cmd.exe`（重命名为 `WINCMDA.EXE` / `WINCMDB.EXE`）并将结果写回 `EDGEAOUT` / `EDGEBOUT` 的 1 秒延迟反向 Shell 任务，并查询 `edgeupdate-security-windows[.]com` 报活；随后投递合法 Python 解释器 `WinTN.exe`、解析 `%APPDATA%\Microsoft\Windows\Recent` 下 `.lnk` 快捷方式窃取近期文件的 `It11.exe`，以及循环扫描可移动磁盘进行原始 NTFS 卷转储的 `It3.exe`。
  4. **NightClub 平行分支（针对启用跨境加密 VPN 的使馆终端）**：当目标启用端到端 VPN 导致 ISP 层无法劫持流量时，攻击者改用 C++ 模块化后门 `NightClub`（2014–2022），通过服务 `WmdmPmSp` / `vAwast` 驻留，使用硬编码或 RSA 解密配置的 `seznam.cz` / `mail.ru` 邮箱（伪装 `X-Mailer: The Bat! (v3.02) Professional` 邮件头贴合东欧客户端特征）经 SMTP/IMAP 收发指令与 AES-CBC 加密插件，包括 `NotifyLoggers.dll`（Lame 库环境录音）、`MicroServiceRun.dll`（按 `app_keywords` 窗口标题过滤截屏）、`JobTesterDll.dll`（`GetKeyState` 键盘记录）以及 `ParametersParserer.dll`（基于 `DnsQuery_A` 与 `DNS_TYPE_TEXT` TXT 记录的变种 Base64 DNS 隧道后门）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为无界面后台驻留与隐蔽窃密）。

---

### 真实样本静态逆向与代码对抗特征

* **Web 诱骗与投递机制（`index.html` / `jdrop.js`）**：
  * `index.html`（SHA-1: `02790DC4B276DFBB26C714F29D19E53129BB6186`）内联加载 `http://updates.microsoft[.]com/jdrop.js`（SHA-1: `6EFF58EDF7AC0FC60F0B8F7E22CFE243566E2A13`），通过 `setTimeout` 延迟 1 秒触发 `jdrop()` 弹窗，点击按钮绑定 `update()` 下载 `MicrosoftUpdate845255.zip`。
* **NightClub 字符串加解密、配置与 DNS 隧道协议细节**：
  * **2014 版 LCG 字符串解密**：采用线性同余生成器 `state_{n+1} = (690069 * state_n + 1) mod 2^32`（初始种子 `state_0` 介于 `0..255`），逐字节从密文减去 `state_n` 还原明文；修改 `creh.dll` 时间戳与 `user32.dll` 一致以躲避时间线审计，并留有明文日志 `C:\Windows\System32\servdll.log`。
  * **2020–2022 版加密与外置配置**：字符串改用逐字节加 `0x01`（例如 `cmd.exe` 编码为 `dne/fyf`）；配置分离至 `%APPDATA%\Microsoft\def\Gfr45.cfg`，由硬编码 2048 位 RSA 私钥调用 `BCryptImportKeyPair` 与 `BCryptDecrypt` 解密为 JSON（含 `transport` 与 `modules` 字段）；模块 DLL 以 `.ini` 伪装后缀明文存盘，统一导出 `Start` 或 `Starts(json_config)` 函数。
  * **DNS 隧道编码（`ParametersParserer.dll`）**：查询域名 `x + <modified_base64(buffer)> + x.11.1.1.cid`（结果回传用 `12.1.1.cid`），变种 Base64 去除 `=` 并将 `/` 替换为 `-s`、`+` 替换为 `-p`；C2 通过 TXT 记录返回 `x + <arg> + x.<cmd_id>.<int>.1.<cmd_name>`，支持 `0x15`（复制目录）至 `0x1B`（`27` 创建进程）等 7 条指令。
* **关键样本文件与 SHA-1 列表（报告披露全部 27 个样本）**：
  * `02790DC4B276DFBB26C714F29D19E53129BB6186`（`index.html`，伪造 Windows 更新页）
  * `6EFF58EDF7AC0FC60F0B8F7E22CFE243566E2A13`（`jdrop.js`，弹窗与下载脚本）
  * `E65EB4467DDB1C99B09AE87BA0A964C36BAB4C30`（`MicrosoftUpdate845255.exe`，Disco Go 释放器）
  * `3A9B699A25257CBD0476CB1239FF9B25810305FE`（`driverpackUpdate.exe`，Disco PowerShell 插件）
  * `19E3D06FBE276D4AAEA25ABC36CC40EA88435630`（`DPU.exe`，Disco PowerShell 插件）
  * `52BE04C420795B0D9C7CD1A4ACBF8D5953FAFD16`（`sdrive.exe`，Disco CVE-2021-1732 LPE 插件）
  * `0241A01D4B03BD360DD09165B59B63AC2CECEAFB`（`nod32update.exe`，Disco revsocks 代理插件）
  * `A01F1A9336C83FFE1B13410C93C1B04E15E2996C`（`aact.exe`，Disco 截图插件）
  * `C2AA90B441391ADEFAA3A841AA8CE777D6EC7E18`（`officetelemetry.exe`，Disco revsocks 代理插件）
  * `C5B2323EAE5E01A6019931CE35FF7623DF7346BA`（`oracleTelemetry.exe`，Themida 加壳 Disco 截图插件）
  * `C46CB98D0CECCB83EC7DE070B3FA7AFEE7F41189`（`outlooksync.exe`，Disco 截图插件）
  * `A3AE82B19FEE2756D6354E85A094F1A4598314AB`（`kb4480959_EdgeUpdate.exe`，SharpDisco .NET 释放器）
  * `4F1CECF6D05571AE35ED00AC02D5E8E0F878A984`（`WinSrcNT.exe`，近期文件窃密）
  * `0DAEA89F91A55F46D33C294CFE84EF06CE22E393`（`It11.exe`，近期文件窃密）
  * `11CF38D971534D9B619581CEDC19319962F3B996`（`It3.exe`，可移动磁盘原始转储）
  * `F92FE4DD679903F75ADE64DC8A20D46DFBD3B277`（`metamn.dll`，2017 NightClub 编排器）
  * `6999730D0715606D14ACD19329AF0685B8AD0299`（`et2z7q0FREZ.cr`，NightClub 键盘记录插件）
  * `6E729E84C7672F048ED8AE847F20A0219E917FA3`（`sTUlsWa1.cr`，NightClub 文件窃密插件）
  * `0401EE7F3BC384734BF7E352C4C4BC372840C30D`（`EsetUpdate-0117583943.exe`，2014 NightClub 释放器）
  * `5B55250CC0DA407201B5F042322CFDBF56041632`（`creh.dll`，2014 NightClub 编排器）
  * `D14D9118335C9BF6633CB2A41023486DACBEB052`、`92115E21E565440B1A26ECC20D2552A214155669`（`svhvost.exe`，NightClub 编排器）
  * `E6DE72516C1D4338D7E45E028340B54DCDC7A8AC`、`DE0B38E12C0AF0FD63A67B03DD1F8C1BF7FA6128`（`schvost.exe`，NightClub 模块代理）
  * `3AD77281640E7BA754E9B203C8B6ABFD3F6A7BDD`（`nullnat.ini`，NightClub DNS 隧道后门）
  * `142FF0770BC6E3D077FBB64D6F23499D9DEB9093`（`soccix.ini`，NightClub 键盘记录插件）
  * `FE9527277C06D7F986161291CE7854EE79788CB8`、`DF8DED42F9B7DE1F439AEC50F9C2A13CD5EB1DB6`（`oreonion.ini`，NightClub 截图插件）
  * `D2B715A72BBA307CC9BF7690439D34F62EDF1324`（`sysleg.ini`，NightClub 录音插件）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MoustachedBouncer: Espionage against foreign diplomats in Belarus - ESET Research](https://www.eset.com/blog/en/research/moustachedbouncer-espionage-against-foreign-diplomats-in-belarus)
