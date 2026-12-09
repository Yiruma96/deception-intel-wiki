# [事件] Latrodectus加载器借版权投诉云链接投递初始访问木马

* **攻击类型**：初始访问加载器（Loader/Downloader）投递 · 网站联系表单虚假版权侵权（DMCA）法律威胁 / 钓鱼邮件 + Google Firebase 云存储分发恶意 JS 经 WMI/WebDAV 拉取远程 MSI 侧载 DLL
* **活跃时间与地区**：2023 年 7 月起搭建开发基础设施、8 月部署 Tier 2 代理，2023 年 10 月首次在野披露；2023 年 11 月底至 12 月中旬活跃（TA577 至少 3 起活动，TA578 于 2023-12-15 首次借 DanaBot 投递），2024 年 1 月进入邮件沉寂期但 C2 保持在线，2024 年 2 月至 3 月投递量大幅反弹（Proofpoint 观测近十余起活动，Elastic 在 3 月初观测到显著激增） · 欧美及全球企业目标 · C2 生命周期遥测显示 2024 年 1–3 月新建频率翻倍至每 1.18 天 1 个（平均寿命由 15 天缩至 9 天），威胁文本援引美国 DMCA 法定最高 140,000 美元赔偿
* **涉事软件与样本**：
  * **恶意家族与团伙**：`Latrodectus`（疑似 IcedID 原班开发者编写，并与 IcedID 共享后端跳转机及与 2021 年 BazarLoader 关联的 X.509 证书主题）；分发团伙 `TA577` 与 `TA578`（相关活动字符串标识 `"Supted"`、`"Littlehw"`）
  * **伪装载体与系统痕迹**：样本文件版本信息伪装为 Bitdefender 内核驱动组件（`TRUFOS.SYS` / `TRUFOS.DLL`）；落地路径 `%AppData%\Roaming\Custom_update\Update_<卷序列号派生>.dll` 及配置文件 `update_data.dat`；COM 计划任务名 `Updater`；互斥量 `runnung`
  * **投递与 WebDAV 载荷 URL**：TA578 定制联系表单链接 `https://jiwypiy9.org/.../court/public/.../downloads/document?...`（跳转后经 Google Firebase 下发 JS）；WebDAV MSI 节点 `hxxp://178[.]23[.]190[.]199:80/share/gsm[.]msi`、`hxxp://5[.]252[.]21[.]207@80/share/escape[.]msi`、`hxxp://5[.]252[.]21[.]207/share/escape[.]msi`、`hxxp://95[.]164[.]3[.]171/share/cisa[.]msi`、`hxxp://sokingscrosshotel[.]com/share/upd[.]msi`；早期 JS/DLL URL `hxxps://hukosafaris[.]com/elearning/f/q/daas-area/chief/index[.]php`、`hxxp://162[.]55[.]217[.]30/gRMS/0[.]6395541546258323[.]dat`、`hxxp://157[.]90[.]166[.]88/O3ZlYNW/0[.]7797109211833805[.]dat`、`hxxp://128[.]140[.]36[.]37/cQtDIo/0[.]43650426987684443[.]dat`、`hxxp://superior-coin[.]com/ga/index[.]php`、`hxxp://superior-coin[.]com/ga/m/6[.]dll`
  * **C2 与更新服务器（隐匿于 Cloudflare 后）**：`hxxps://mazdakrichest[.]com/live/`、`hxxps://riverhasus[.]com/live/`、`hxxps://peermangoz[.]me/live/`、`hxxps://aprettopizza[.]world/live/`、`hxxps://nimeklroboti[.]info/live/`、`hxxps://frotneels[.]shop/live/`、`hxxps://arsimonopa[.]com/live`、`hxxps://lemonimonakio[.]com/live`、`hxxps://fluraresto[.]me/live/`、`hxxps://mastralakkot[.]live/live/`、`hxxps://postolwepok[.]tech/live/`（Update）、`hxxps://trasenanoyr[.]best/live/`（Update）、`hxxps://miistoria[.]com/live`、`hxxps://plwskoret[.]top/live`、`hxxps://sluitionsbad[.]tech/live/`、`hxxps://grebiunti[.]top/live/`、`hxxps://zumkoshapsret[.]com/live/`、`hxxps://jertacco[.]com/live/`、`hxxps://scifimond[.]com/live/`、`hxxps://aytobusesre[.]com/live/`、`hxxps://popfealt[.]one/live/`、`hxxps://ginzbargatey[.]tech/live/`、`hxxps://minndarespo[.]icu/live/`、`hxxps://drifajizo[.]fun/live/`、`hxxps://titnovacrion[.]top/live/`；关联 DanaBot C2 `77[.]91[.]73[.]187:443`、`74[.]119[.]193[.]200:443`
  * **关键 SHA-256 哈希**：
    * JavaScript：`f9c69e79e7799df31d6516df70148d7832b121d330beebe52cff6606f0724c62`、`bb525dc6b7a7ebefd040e01fd48d7d4e178f8d9e5dec9033078ced4e9aa4e241`、`10c129e2310342a55df5fa88331f338452835790a379d5230ee8de7d5f28ea1a`、`0ac5030e2171914f43e0769cb10b602683ccc9da09369bcd4b80da6edb8be80e`、`e7ff6a7ac5bfb0bb29547d413591abc7628c7d5576a3b43f6d8e5d95769e553a`、`edeacd49aff3cfea35d593e455f7caca35ac877ad6dc19054458d41021e0e13a`、`856dfa74e0f3b5b7d6f79491a94560dbf3eacacc4a8d8a3238696fa38a4883ea`、`60c4b6c230a40c80381ce283f64603cac08d3a69ceea91e257c17282f66ceddc`、`a189963ff252f547fddfc394c81f6e9d49eac403c32154eebe06f4cddb5a2a22`、`4416b8c36cb9d7cc261ff6612e105463eb2ccd4681930ca8e277a6387cb98794`、`090f2c5abb85a7b115dc25ae070153e4e958ae4e1bc2310226c05cd3e9429446`、`6904d382bc045eb9a4899a403a8ba8a417d9ccb764f6e0b462bc0232d3b7e7ea`
    * MSI：`781c63cf4981fa6aff002188307b278fac9785ca66f0b6dfcf68adbe7512e491`、`0e96cf6166b7cc279f99d6977ab0f45e9f47e827b8a24d6665ac4c29e18b5ce0`、`dedbc21afc768d749405de535f9b415baaf96f7664ded55d54829a425fc61d7e`、`9c27405cf926d36ed8e247c17e6743ac00912789efe0c530914d7495de1e21ec`、`88573297f17589963706d9da6ced7893eacbdc7d6bc43780e4c509b88ccd2aef`、`ee1e5b80a1d3d47c7703ea2b6b64ee96283ab3628ee4fa1fef6d35d1d9051e9f`
    * LNK / EXE：`db03a34684feab7475862080f59d4d99b32c74d3a152a53b257fd1a443e8ee77`（LNK）、`47d66c576393a4256d94f5ed1e77adc28426dea027f7a23e2dbf41b93b87bd78`（EXE）
    * DLL：`d9471b038c44619739176381815bfa9a13b5ff77021007a4ede9b146ed2e04ec`、`e99f3517a36a9f7a55335699cfb4d84d08b042d47146119156f7f3bab580b4d7`、`97e093f2e0bf6dec8392618722dd6b4411088fe752bedece910d11fffe0288a2`、`d98cd810d568f338f16c4637e8a9cb01ff69ee1967f4cfc004de3f283d61ba81`、`5d881d14d2336273e531b1b3d6f2d907539fe8489cbe80533280c9c72efa2273`、`aa29a8af8d615b1dd9f52fd49d42563fbeafa35ff0ab1b4afc4cb2b2fa54a119`、`77270e13d01b2318a3f27a9a477b8386f1a0ebc6d44a2c7e185cfbe55aac8017`、`378d220bc863a527c2bca204daba36f10358e058df49ef088f8b1045604d9d05`、`9a8847168fa869331faf08db71690f24e567c5cdf1f01cc5e2a8d08c93d282c9`、`97e08d1c7970c1c12284c4644e2321ce41e40cdaac941e451db4d334cb9c5492`、`aee22a35cbdac3f16c3ed742c0b1bfe9739a13469cf43b36fb2c63565111028c`、`3b63ea8b6f9b2aa847faa11f6cd3eb281abd9b9cceedb570713c4d78a47de567`、`71fb25cc4c05ce9dd94614ed781d85a50dccf69042521abc6782d48df85e6de9`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（网站联系表单版权投诉与会话劫持邮件）

* **行为序列与强迫交互**：
  1. **TA577 早期变体（2023 年 11 月 24 日、28 日）**：攻击者使用多样主题的钓鱼邮件或劫持既有邮件往来线程（Thread Hijacking），在正文中附带恶意链接，诱导企业员工下载 ZIP 打包的 JavaScript 或 ISO 磁盘镜像文件。
  2. **TA578 主流变体（2024 年 2 月 20 日起）**：攻击者冒充外部企业法务专员（Legal Officer）批量填写多家目标企业官网上的“联系我们”表单，使目标企业内部信箱收到主题为 `Submission Confirmation` 的合法系统转发通知。
  3. 投诉表单正文同时在嵌入的 URL 参数中写入受害企业自身域名与被冒充公司的名称以增强逼真度，并援引美国 DMCA 条款声称对方盗用图片、要求立即下架并威胁提起诉讼。
* **真实诱骗原话 / 界面文案**：

> **【TA578 联系表单版权侵权索赔信逐字原文（2024-02-21 样本截图）】**
> * `"Subject: Submission Confirmation"`（主题：提交确认）
> * `"You are infringing on a copyright-protected images owned by our company ([redacted])."`（你方正在侵犯我司拥有的受版权保护图片。）
> * `"Take a look at this document with the URLs to our images you utilized at [redacted] and our previous publications to get the proof of our copyrights."`（请查看此文档，其中包含你方在[目标站点]使用的我司图片 URL 及我司过往出版物，以获取我司版权证明。）
> * `"Download it and see for yourself: https://jiwypiy9.org/q09243562r31576444w7028573892/casest42245706b1358/court/public/290295526772/downloads/document?164613a46=2638395781&i=hh&dmc=[redacted]&5884620u5&cmp=[redacted]&9609474m5"`（请自行下载查看：……）
> * `"I believe that you willfully infringed our rights under 17 U.S.C. Section 101 et seq. and can be liable for statutory damages of up to $140,000 as set forth in Section 504 (c) (2) of the Digital Millennium Copyright Act (DMCA) therein."`（本人确信你方故意侵犯了《美国法典》第 17 编第 101 条及后续条款赋予我方的权利，依据《数字千年版权法案》（DMCA）第 504(c)(2) 条规定，你方可能须承担最高 140,000 美元的法定损害赔偿责任。）
> * `"This letter is official notification. I demand the elimination of the infringing materials described above. Take note as a company, the Dmca requires you to remove and deactivate access to the copyrighted materials upon receipt of this notification letter. In case you do not cease the use of the aforementioned infringing materials a law suit will likely be commenced against you."`（本函为正式通知。我方要求移除上述侵权材料。请注意，作为企业，DMCA 要求贵司在收到本通知函后立即移除并停用对受版权保护材料的访问。若贵司不停止使用上述侵权材料，我方极可能对贵司提起诉讼。）
> * `"I swear, under consequence of perjury, that the information in this letter is correct and hereby affirm that I am permitted to act on behalf of the proprietor of an exclusive right that is presumably violated."`（本人愿承担伪证罪后果宣誓，本函所述信息真实无误，并确认本人有权代表据称遭侵犯的排他性权利所有人行事。）
> * `"Best regards, [redacted] Legal Officer [redacted] 02/21/2024"`（谨上，[已脱敏] 法务专员 [已脱敏] 2024-02-21）

![阶段 1 实景（报告原图）：TA578 填写目标企业联系表单生成的 Submission Confirmation 版权侵权通知截图，内含定制取证 URL 与 DMCA 14 万美元赔偿威胁](../../assets/report_screenshots/p1_perm/www-proofpoint-com-c79529555a_ee137a71.png)

#### 阶段 2：诱导进入与下载（定制着陆页与 Google Firebase 投递）

* **行为序列与强迫交互**：
  1. 受害者出于法务核查心理点击表单内的取证 URL 后，浏览器跳转至动态生成的定制钓鱼着陆页。
  2. 该着陆页提取 URL 携带参数，在页面正文中同屏显示目标企业自身域名及被冒充的投诉公司名称，随后从 **Google Firebase** 托管 URL 下发恶意 JavaScript 文件（平均体积超 800 KB 并填充大量随机冗余文本以干扰安全扫描）。
  3. 载荷下载既可由受害者点击着陆页内的 `"download"` 按钮触发，也在部分活动中于访问链接时自动触发下载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 定制着陆页在页面中渲染受害方域名与被冒充公司的名称，提供或触发点击 `"download"`（下载）按钮以获取“侵权证明文档”。

#### 阶段 3：端内交互与加载执行（脚本借助 WMI/WebDAV 静默装包侧载）

* **行为序列与强迫交互**：
  1. **TA578 链路**：受害者双击运行本地下载的恶意 JavaScript 文件后，脚本通过 WMI 调用 `msiexec.exe` 以静默模式挂载并安装托管在远程 WebDAV 共享路径上的恶意 `.msi` 安装包；MSI 落地伪装成 Bitdefender 驱动（`TRUFOS.SYS`）的 Latrodectus DLL，再借合法辅助程序（如 Advanced Installer 的 `viewer.exe` 或 `rundll32.exe`）调用导出函数 `"fin"` 启动木马。
  2. **TA577 早期链路**：所投递的 JavaScript 通过批处理调用 `curl` 拉取 DLL 并以导出函数 `"scab"` 或 `"nail"` 运行；若通过 ISO 投递，则诱导受害者点击镜像内的 `.lnk` 快捷方式执行内置 DLL（导出函数 `"nail"`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持久化、环境摸底与初始访问权限变现

* **行为序列与强迫交互**：
  1. 样本在通过虚拟化与沙箱检测后，将自身复制至 `%AppData%\Roaming\Custom_update\Update_<ID>.dll` 并利用 Windows COM 注册登录触发的计划任务 `Updater`，同时通过备用数据流（ADS）机制自删除原始运行文件。
  2. 木马将加密后的主机指纹（硬件 ID、系统版本、用户名、计算机名、域成员身份、MAC 地址及 FNV-1a 活动 ID）以 HTTP POST 回传至 C2；随后按 C2 下发指令采集桌面快捷方式、运行进程谱系、域信任关系与终端杀软列表，并下载执行后续 PE、DLL、内存 Shellcode 或 `bp.dat`（IcedID 核心载荷），为下游勒索软件等团伙提供企业内网初始访问通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **动态 API 解析与多层反沙箱检验**：样本运行时遍历进程环境块（PEB）结合 CRC32 校验和动态定位 `kernel32.dll`、`ntdll.dll` 函数，并在系统目录下通配检索 `*.dll` 映射 `user32.dll`、`wininet.dll` 等模块；依次校验 PEB `BeingDebugged` 标志、`IsWow64Process` 架构匹配、`GetAdaptersInfo()` 有效 MAC 地址，以及基于系统版本区分的活跃进程数门槛（Windows 10/11/Server 2016+ 须 ≥75 个进程，旧版系统须 ≥50 个进程），任一不符即主动退出；另创建拼写错误的全局互斥量 `runnung` 防止重复驻留。
* **字符串解密演进与配置管理**：2023 年 11 月初始版本采用 PRNG 迭代状态流解密敏感字符串；2024 年 3 月后样本改为更简洁的滚动异或解码（依据加密头前 6 字节计算偏移并按字节索引增量 XOR），并从配置中解密两个 C2 域名（同时尝试读取本地 `update_data.dat` 覆盖配置），将明文活动标签（如 `Supted`、`Littlehw`）经 FNV-1a 哈希生成通信活动 ID。
* **进程运行态自删除与 COM 持久化**：样本未处于预设 `%AppData%` 目标路径或接收更新指令（Handler #15）时，利用 NTFS 备用数据流（ADS，二进制含特征字符串 `:wtfbbq`）在进程尚处于运行状态时删除原文件并重启至新路径，干扰应急取证采集；持久化通过 Windows COM 组件创建登录触发的计划任务 `Updater`。
* **RC4 加密信道与精简指令架构**：通信请求体以 `&` 拼接主机字段后使用固定密钥 `"12345"` 进行 RC4 加密并 Base64 编码；服务端响应以 `|` 分隔 `CLEARURL`、`URLS`、`COMMAND`、`ERROR` 四类路由对象，内部包含 11 个指令处理器（涵盖桌面文件枚举 `desklinks`、进程父子孙谱系 `proclist`、系统与域发现、PE/DLL/Shellcode 落地或内存执行、进程更新与自终止、基于光标坐标与系统运行时间 `RtlRandomEx` 的信标抖动控制，以及保留对 IcedID `/files/bp.dat` 载荷的拉起能力）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: Latrodectus Spider Bytes Like Ice](https://www.proofpoint.com/us/blog/threat-insight/latrodectus-spider-bytes-ice)
  * [Elastic Security Labs: Spring Cleaning with Latrodectus](https://www.elastic.co/security-labs/threat-command/spring-cleaning-with-latrodectus)
