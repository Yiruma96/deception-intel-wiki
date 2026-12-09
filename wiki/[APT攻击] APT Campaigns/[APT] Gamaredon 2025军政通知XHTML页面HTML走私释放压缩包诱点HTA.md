# [APT] Gamaredon 2025军政通知XHTML页面HTML走私释放压缩包诱点HTA

* **攻击类型**：国家级 APT 鱼叉钓鱼与多阶段脚本载荷投递（军政通知主题鱼叉邮件 + `.xhtml` HTML 走私释放恶意归档 + 恶意 HTA / LNK 诱导执行 + WinRAR `CVE-2025-8088` 启动项落盘 + 合法平台 Dead-drop 与隧道隐蔽 C2 + S3 云存储窃密外传）
* **活跃时间与地区**：2025 年全年持续活跃（1 月短暂休整后上半年密集迭代工具链，多数代码更新集中于俄罗斯及克里米亚主要节假日前夕；下半年鱼叉钓鱼频次与规模显著扩大；9 月 26 日起新增 `CVE-2025-8088` 漏洞利用；本地捕获 VBS 实样为 2025-12-20） · 乌克兰政府与军事机构（2025 年专一针对乌克兰政军目标） · 关键定量指标：ESET 全年监测到 **35** 起针对新目标的独立鱼叉钓鱼活动，新增 **6** 款 PowerShell 工具并重启 `PteroSetup`
* **涉事软件与样本**：
  * **归因组织与协作方**：俄罗斯联邦安全局（FSB）第 18 信息安全中心关联组织 **Gamaredon**（又名 `Aqua Blizzard`、`Primitive Bear`、`Trident Ursa`、`UAC-0010`，据称驻于被占领的克里米亚；2025 年初与同属 FSB 关联的 **Turla** 开展工具协作，历史亦曾与 **InvisiMole** 协作）
  * **恶意家族与 2025 工具链**：
    * 投递与下载器：`HTA downloader`、`PteroSand`（VBScript 下载器）、`PteroDee`（内存执行 PowerShell）、`PteroCache`（内存执行 PowerShell）、`PteroDum`（临时落盘并删除执行 VBScript）、`PteroOdd`（经 `Telegra.ph` API 拉取载荷，见于与 Turla 协作案例）、`PteroEffigy`（经 `GoFile` 解析下一阶段 C2）、`PteroPaste`（集下载器、USB 武器化与持久化调度于一体）、`PteroPSLoad`
    * 横向武器化工具：`PteroLNK`、`PteroSetup`（重启的老牌 VBScript 武器化工具，将驱动器上的安装程序 `.exe` 替换为捆绑恶意 VBScript 的自解压包 SFX）
    * 窃密载荷：`PteroPSDoor`、`PteroVDoor`、`PteroBox`（部分新变体调用 `rclone` 上传至 Dropbox）
  * **利用漏洞与投递载体**：`.xhtml` HTML 走私页面、归档附件（压缩包）、恶意超链接、`.hta` / `.lnk`、WinRAR 路径遍历漏洞 `CVE-2025-8088`（将 HTA 直接释放至 Windows `Startup` 启动目录）
  * **隧道、Worker、DDNS、PaaS 与 Dead-drop 基础设施**：
    * 隧道与无服务器平台：`trycloudflare.com`（Cloudflare Tunnels）、`workers.dev`（Cloudflare Workers，2025 年 5 月起）、`devtunnels.ms`（Microsoft，2025 年 6 月起）、`loophole.site`（Loophole，2025 年 6 月起），偶见测试 `loca.lt`、`bore.pub`
    * DDNS 与 PaaS：`No-IP` 动态域名（重返用于鱼叉 HTA 下载器）、Clever Cloud（`cleverapps.io`）、Supabase（`supabase.co`）
    * 合法 Dead-drop 服务：Telegram 频道短链（`t.me`）、`telegra.ph`、`teletype.in`、`rentry.co`、`write.as`、Dropbox、GoFile、`dev.to`、`mastodon.social`、`lesma.eu`、`nopaste.net`、Paste.ee（`pastee.dev`）
    * 外传云存储（S3 API 兼容）：`Wasabi`（`wasabisys.com`）→ `Tebi`（`tebi.io`）→ `Intercolo`（`de-fra.i3storage.com`，至 2025 年 12 月成为主要外传目的地）
  * **本地关联样本哈希与总库路径**：
    * `Gamaredon-Pterodo`（`pterodo.vbs`，SHA-256 `7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc`）| 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon-Pterodo_7e370c8d16a9_7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon-Pterodo_7e370c8d16a92098.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：政军主题鱼叉投递与 `.xhtml` HTML 走私释放归档

* **行为序列与强迫交互**：
  1. **高频大规模鱼叉钓鱼**：2025 年（特别是下半年起规模和频率显著提升），Gamaredon 专一瞄准乌克兰政府与军事机构发动了 **35** 起针对新目标的独立鱼叉钓鱼活动。
  2. **HTML 走私绕过邮件网关**：绝大多数活动投递压缩包附件或附带 `.xhtml` 文件——当受害者在浏览器打开 `.xhtml` 页面时，页面内的 HTML 走私（HTML smuggling）脚本在本地动态重组并触发释放恶意压缩包；部分活动亦采用邮件内恶意超链接替代附件。
  3. **内网安装包替换诱饵**：在已失陷节点上，`PteroSetup` 扫描固定磁盘、可移动磁盘与映射网络驱动器上的安装程序 `.exe`，将其替换为外观与原安装程序一致的自解压包（SFX），同时捆绑合法安装程序与恶意 VBScript 下载器。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（ESET 2025 报告对投递机制的描述）】**
> * 绝大多数 2025 年鱼叉活动使用压缩包附件或采用 HTML 走私的 `.xhtml` 文件来投递恶意 HTA 下载器，部分活动直接采用恶意超链接。（原文：`"most campaigns used archive attachments or XHTML files employing HTML smuggling to deliver malicious HTA downloaders, which in turn fetched the VBScript downloader PteroSand and additional payloads. We also observed campaigns that probably used malicious hyperlinks instead of attachments."`）

#### 阶段 2：诱导双击 HTA / LNK 与 `CVE-2025-8088` 零交互启动项落盘

* **行为序列与强迫交互**：
  1. **诱导执行恶意 HTA / LNK**：受害者解压浏览器走私释放或邮件附带的压缩包后，受诱饵文件名误导双击运行其中的恶意 `.hta` 下载器（或启动 `mshta.exe` 的 `.lnk` 快捷方式），或运行被 `PteroSetup` 替换的伪装软件安装程序（运行后同时启动合法安装程序作为掩护与恶意 VBScript）。
  2. **`CVE-2025-8088` 持久化升级（2025 年 9 月 26 日起）**：为减少对受害者多次交互点击的依赖，Gamaredon 自 2025 年 9 月 26 日起在鱼叉压缩包中利用 WinRAR 漏洞 `CVE-2025-8088`，在解压瞬间将恶意 HTA 下载器静默释放至受害者的 Windows 启动目录（`Startup`），确保受害者下次登录系统时自动触发执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗文案。

#### 阶段 3：多态 VBScript / PowerShell 接力与 Dead-drop / 隧道隐蔽解析

* **行为序列与强迫交互**：
  1. **HTA 拉取 `PteroSand` 与多态 VBS**：执行后的 HTA 下载器（大量配置 `No-IP` 动态域名）拉取 VBScript 下载器 `PteroSand` 及后续混淆脚本。例如本地实测的 2025-12-20 载荷 `pterodo.vbs`（`7e370c8d`，26,684 字节）在首行设置 `on error resume next` 静默屏蔽所有脚本报错弹窗，通过高频碎片化字符串拼接与随机死代码规避静态检测。
  2. **6 款新 PowerShell 工具协同投递**：
     * `PteroDee` 与 `PteroCache` 直接从远端拉取并在内存中执行 PowerShell 载荷；
     * `PteroDum` 将 VBScript 载荷临时写入磁盘执行后立即删除；
     * `PteroOdd`（主要见于 Gamaredon 与 Turla 协作案例）经 `Telegra.ph` API 拉取单个 PowerShell 载荷；
     * `PteroEffigy` 访问 `GoFile` 云存储获取下一跳 C2 地址；
     * `PteroPaste` 早期通过 `Rentry` 托管加密载荷，后期改为从 `Dropbox` 读取加密 C2 主机名并在本地解密后连接隧道隐藏的后端。
  3. **多级中间层路由对抗封锁**：不同于 2024 年直接在 Dead-drop 页面明文发布真实 C2 IP，2025 年 Gamaredon 普遍在 Dead-drop 平台（`t.me`、`telegra.ph`、`teletype.in`、`rentry.co`、`write.as`、Dropbox、GoFile、`dev.to`、`mastodon.social`、`lesma.eu`、`nopaste.net`、`pastee.dev`）存放经过隧道或无服务器 Worker 封装的中间地址（`trycloudflare.com`、`workers.dev`、`devtunnels.ms`、`loophole.site`、`cleverapps.io`、`supabase.co`），多个服务互为主备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（相关脚本以静默方式在后台运行）。

#### 阶段 4：驱动器横向扩散与 S3 兼容云存储涉密文件收割

* **行为序列与强迫交互**：
  1. **全介质横向感染**：`PteroPaste`、`PteroLNK` 与 `PteroSetup` 持续扫描并武器化受感染主机接入的 U 盘、可移动介质与映射网络驱动器，向同一政军机构或关联单位内部进一步渗透。
  2. **S3 兼容云存储与 Dropbox 静默外传**：旗舰文件窃密器 `PteroVDoor` 与 `PteroPSDoor` 在 2025 年升级支持 Amazon S3 兼容接口，直接将搜刮到的涉密文件上传至第三方云存储以混入正常云服务流量。其外传存储桶配置在 2025 年内先后从 `Wasabi`（`wasabisys.com`）切换至 `Tebi`（`tebi.io`），并在 12 月迁移至以 `Intercolo`（`de-fra.i3storage.com`）为主力目的地；同时 `PteroBox` 持续使用 Dropbox API（新版引入 `rclone` 工具）外传文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **本地实测多态 VBScript 样本剖析（`7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc`）**：
  * **文件基础属性**：`26,684` 字节明文 `.vbs` 脚本（非加壳/加密二进制），文件头十六进制魔数为 `6f6e206572726f72`（对应 ASCII 字符串 `on error`），首行声明 `on error resume next` 抑制运行时错误弹窗。
  * **碎片化字符串拼接与死代码插花骨架**：脚本正文将核心对象与参数拆分为 2–4 字符极短字符串片段进行逐段变量拼接（如实测头部片段 `grantZMa = grantZMa + "nI"`），同时在拼接语句之间密集穿插大量无实际业务意义的 `dim layingQ86` 变量声明、`Do While` 循环、`Rnd` 随机数生成及尾部 `Randomize`/`Loop` 死代码，并包含 `CreateObject(...).RegRead(...)` 注册表读取调用。
  * **静态边界说明**：受极短片段动态拼接混淆影响，该样本静态文本中未直接暴露明文 `http(s)` URL、域名或诱饵文案，需在运行时还原拼接变量或结合网络行为进行动态关联。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Gamaredon in 2025 - New Alliances](https://www.eset.com/blog/en/research/gamaredon-2025-leveraging-tunnels-workers-dead-drops-new-alliances)
* **真实下载样本**：
  * `Gamaredon-Pterodo`（`pterodo.vbs`）| SHA-256：`7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc` | 来源：`MalwareBazaar` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon-Pterodo_7e370c8d16a9_7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon-Pterodo_7e370c8d16a92098.vbs`
