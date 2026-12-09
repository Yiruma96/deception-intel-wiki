# [APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密

* **攻击类型**：APT 鱼叉邮件社会工程学攻击（假冒韩文权威媒体约稿审阅 + 加密压缩包投递恶意 CHM 编译帮助文件 + ActiveX Shortcut 控件触发 VBScript 侦察载荷 `RandomQuery`）
* **活跃时间与地区**：2023 年 5 月起持续活跃（本轮恶意基础设施集群自 2023-05-05 起注册使用；关联本地在野 CHM/PS1 实样延续捕获至 2023-09 及 2026-05/06） · 韩国及海外涉朝信息服务机构、人权活动组织、脱北者支持机构、金融情报与学术智库目标 · SentinelOne 披露本轮包含 6 组关联样本 SHA-1 哈希与 16 个仿 `.com` 结构的恶意 C2 域名
* **涉事软件与样本**：
  * **攻击组织与家族**：朝鲜 APT 组织 Kimsuky（又称 Emerald Sleet / Velvet Chollima / APT43）；载荷为纯 VBScript 实现的 `RandomQuery` 侦察变体
  * **冒充身份与发件通道**：冒充韩国知名涉朝网络媒体 Daily NK 首席执行官李光白（Lee Kwang-baek / 이광백）及其相关联系人（署名「이도건 드림」），利用韩国门户邮箱 Daum 发信（如 `bandi00413[@]daum.net`）
  * **恶意载体与系统组件**：加密压缩包内含武器化 `.chm` 编译帮助文件（由 Windows `hh.exe` 解析，内含 `Click` 事件触发的 `Shortcut` ActiveX 控件）；落地 `%USERPROFILE%\Links\mini.dat`（Base64 编码）并调用 `certutil` 解码为 `%USERPROFILE%\Links\mini.vbs`；配合 WMI、`Microsoft.XMLHTTP` 与注册表持久化
  * **C2 基础设施与模仿域名**：注册于日本域名商 Onamae、托管于 ABLENET VPS Hosting，滥用 `.space`、`.asia`、`.click`、`.online` 等冷门顶级域并构造 `com-*` / `kr-*` 仿冒前缀：`com-port[.]space`（如 `http[://]file.com-port.space/indeed/show[.]php?query=50` 与 `query=97`）、`com-pow[.]click`、`com-def[.]asia`、`com-www[.]click`、`com-otp[.]click`、`com-price[.]space`、`de-file[.]online`、`com-people[.]click`、`kr-angry[.]click`、`kr-me[.]click`、`cf-health[.]click`、`com-hwp[.]space`、`com-view[.]online`、`com-in[.]asia`、`ko-asia[.]click`、`db-online[.]space`
  * **披露哈希（SHA-1）**：`96d29a2d554b36d6fb7373ae52765850c17b68df`、`84398dcd52348eec37738b27af9682a3a1a08492`、`912f875899dd989fbfd64b515060f271546ef94c`、`49c70c292a634e822300c57305698b56c6275b1c`、`8f2e6719ce0f29c2c6dbabe5a7bda5906a99481c`、`0288140be88bc3156b692db2516e38f1f2e3f494`
  * **关联本地样本（SHA-256）**：`b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a`（`1.chm`，`ScarCruft-APT37-CHM`）、`bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653`（`BN_FIU_2026.chm`，`Kimsuky-FIU-CHM`）、`0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4`（`Review.chm`，`Kimsuky-CHM-Spearphish`）、`c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43`（PS1 过渡加载器，`Kimsuky (Emerald Sleet)`），均归档于 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（冒充 Daily NK 发送韩文审稿鱼叉邮件）

* **行为序列与强迫交互**：
  1. Kimsuky 使用韩国本地免费邮箱服务商 Daum 注册账号（如 `bandi00413[@]daum.net`）向涉朝信息服务机构、人权活动组织及脱北者支持机构定向投递韩文鱼叉邮件。
  2. 邮件正文声称附件系韩国知名涉朝网络媒体 Daily NK 首席执行官李光白（Lee Kwang-baek）针对朝鲜问题撰写的文稿，礼貌请求收件人拨冗审阅并提供建议与指教。
  3. 攻击者以「请特别注意资料保密」为由，将恶意 `.chm` 文件封装于加密压缩包中，并在邮件正文直接提供解压密码 `DailyNK2023@`，借此规避邮件网关对压缩包内可执行帮助文件的静态查杀并提升心理可信度。
* **真实诱骗原话 / 界面文案**：

> **【韩文鱼叉邮件原文（报告原图实录）】**
> * `"안녕하세요? 첨부한 화일은 DailyNK 이광백 대표님이 북한을 대상으로 작성한 것이예요. 시간이 가능하신지 모르겠는데, 읽어보시고 조언과 가르치심을 주시면 감사하겠습니다...... 자료보안을 특별히 부탁드립니다~ Password: DailyNK2023@ 이도건 드림."`（您好？随信附上的文件是 DailyNK 李光백 代表针对朝鲜撰写的文稿。不知您是否方便抽空阅读，若能给予建议与指教将不胜感激……请特别协助做好资料保密~ 密码：DailyNK2023@ 李道建 敬上。）
>
> **【原文转述话术】**
> * 邮件请求收件人审阅一份声称由 Daily NK 首席执行官李光白撰写的附件文档（`"request the recipient to review an attached document claiming to be authored by Lee Kwang-baek, the CEO of Daily NK"`）。

![阶段 1 实景（报告原图）：Kimsuky 冒充 Daily NK 发送的韩文审稿鱼叉邮件正文及压缩包解压密码](../assets/report_screenshots/p5_apt/www-sentinelone-com-40123d8d1b_53d1c515.png)

#### 阶段 2：诱导解压与打开（输入密码释放并启动 CHM 诱饵文稿）

* **行为序列与强迫交互**：
  1. 受害者使用邮件中的密码 `DailyNK2023@` 解压附件压缩包，提取出主题高度贴合其日常研究工作的 `.chm` 编译帮助文件（同期同源变体亦在 2026 年复用为金融情报合规主题 `BN_FIU_2026.chm` 及学术审稿主题 `Review.chm`）。
  2. 受害者双击打开 `.chm` 文件，Windows 默认帮助查看器 `hh.exe` 启动并渲染出貌似正式政策研究报告的韩文文档页面，标题为「朝鲜人权团体活动的困难与激活方案」，署名「李光白 统一媒体 & DailyNK 代表」，下方列出朝鲜核问题、朝鲜居民自由与权利受侵害问题、韩半岛分裂与统一等提纲正文以稳住受害者注意力。
* **真实诱骗原话 / 界面文案**：

> **【CHM 诱饵文档封面及正文原文（报告原图实录）】**
> * `"북한인권단체 활동의 어려움과 활성화 방안"`（朝鲜人权团体活动的困难与激活方案）
> * `"이광백 통일미디어 & DailyNK 대표"`（李光白 统一媒体 & DailyNK 代表）
> * `"1. 북한 문제"` / `"1) 북한핵 문제 - 한국 사회의 안전보장과 한반도 및 세계 평화 문제"` / `"2) 북한 주민의 자유와 권리 침해 문제 - 전 세계인이 협력해 해결해야할 보편적인 인권 문제"` / `"3) 한반도 분단과 통일, 그리고 남북관계 문제 ."`（1. 朝鲜问题：1）朝核问题——韩国社会安全保障及韩半岛与世界和平问题；2）朝鲜居民自由与权利受侵害问题——全世界人民应共同合作解决的普世人权问题；3）韩半岛分裂与统一，以及南北关系问题。）

![阶段 2 实景（报告原图）：CHM 诱饵文档内嵌的韩文标题、伪冒作者署名及朝鲜人权专题提纲](../assets/report_screenshots/p5_apt/www-sentinelone-com-40123d8d1b_f32002ba.png)

#### 阶段 3：端内强迫交互与触发（点击帮助文档触发 Shortcut 控件释放并持久化 VBS）

* **行为序列与强迫交互**：
  1. 当受害者在 CHM 窗口中浏览或点击文档内容时，页面内嵌的恶意 `Shortcut` ActiveX 控件被 `Click` 事件自动激活。
  2. 该控件在 `%USERPROFILE%\Links\` 目录下写入经 Base64 编码的数据文件（如 `mini.dat`）。
  3. 随后调用系统内置工具 `certutil` 将 `mini.dat` 解码还原为 VBScript 脚本并保存至 `%USERPROFILE%\Links\mini.vbs`。
  4. 通过修改注册表自启动项 `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 建立持久化，确保每次系统启动时均自动执行 `mini.vbs`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（`Shortcut` 控件在用户浏览点击诱饵正文时于后台静默触发，无额外伪装弹窗）。

#### 阶段 4：窃密、侦察与外传（拉取并执行 VBScript 版 `RandomQuery` 收集主机情报）

* **行为序列与强迫交互**：
  1. 第一阶段脚本 `mini.vbs` 向伪装成 `.com` 域名的 C2 服务器发起 HTTP GET 请求（例如 `http[://]file.com-port.space/indeed/show[.]php?query=50`），下载并执行第二阶段纯 VBScript 实现的 `RandomQuery` 侦察载荷。
  2. `RandomQuery` 首先修改注册表项以解除浏览器兼容与跳转干扰：将 `HKCU\Software\Microsoft\Internet Explorer\Main` 下的 `Check_Associations` 设为 `no`、`DisableFirstRunCustomize` 设为 `1`，并将 `HKCU\Software\Microsoft\Edge\IEToEdge\RedirectionMode` 设为 `0`（阻止 IE 自动重定向至 Microsoft Edge）。
  3. 随后使用 `Microsoft.XMLHTTP` 替代早期变体中的 `InternetExplorer.Application` 进行 C2 通信，并按三大模块采集主机情报：
     * **`Basic System`**：通过 WMI 类 `Win32_ComputerSystem`、`Win32_OperatingSystem` 和 `Win32_Processor` 收集计算机名、处理器主频、操作系统版本及可用物理内存。
     * **`Specific Folder`**：利用 Windows `ShellSpecialFolderConstants` 枚举关键用户目录及子目录文件清单，涵盖桌面（ID `0`）、文档（ID `5`）、收藏夹（ID `6`）、最近访问记录（ID `8`）、`Program Files`（ID `38`）、`Program Files (x86)`（ID `42`）及 `%USERPROFILE%\Downloads`（ID `40`），据此掌握受害者已安装软件、文档清单与常访站点。
     * **`Process List`**：通过 `Win32_Process` WMI 类枚举当前运行进程及其会话 ID（Session ID）。
  4. 采集完成后，恶意脚本将结果进行 Base64 编码，并以固定边界字符串 `c2xkanZvaXU4OTA` 分隔 HTTP 请求头与回传数据体，通过 HTTP POST 发送至同源 C2 URL（例如 `http[://]file.com-port.space/indeed/show[.]php?query=97`，仅改变 `query` 参数值），为后续精准定制攻击提供情报支撑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **CHM 武器化与 Shortcut-Certutil 落地链（SentinelOne 报告）**：
  * 载体为内嵌 ActiveX `Shortcut` 对象的编译帮助文件（`.chm`），绑定 `Click` 事件隐蔽执行命令，绕过 Office 宏默认禁用限制。
  * 落地路径固定利用 `%USERPROFILE%\Links\mini.dat` 与 `%USERPROFILE%\Links\mini.vbs`，借助系统签名工具 `certutil` 解码，并写入 `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run`。
* **VBScript `RandomQuery` 侦察与 C2 通信指纹（SentinelOne 报告）**：
  * **浏览器配置篡改注册表键值**：
    * `HKCU\Software\Microsoft\Internet Explorer\Main\Check_Associations` = `no`
    * `HKCU\Software\Microsoft\Internet Explorer\Main\DisableFirstRunCustomize` = `1`
    * `HKCU\Software\Microsoft\Edge\IEToEdge\RedirectionMode` = `0`
  * **WMI 与特殊目录枚举接口**：调用 `Win32_ComputerSystem`、`Win32_OperatingSystem`、`Win32_Processor`、`Win32_Process` 及 `ShellSpecialFolderConstants`（ID `0, 5, 6, 8, 38, 40, 42`）。
  * **HTTP POST 协议边界指纹**：使用 `Microsoft.XMLHTTP` 发送 Base64 编码回传数据，固定采用 `c2xkanZvaXU4OTA` 作为 Header 与外传载荷间的分隔边界字符串。
  * **迷惑性域名构造手法**：大量注册 `.space`、`.asia`、`.click`、`.online` 域，并将 `com-`、`kr-` 作为域名主干前缀（如 `com-def[.]asia`、`com-www[.]click`、`com-otp[.]click`、`com-hwp[.]space`），在完整 URL 中视觉仿冒常规 `.com` 站点。
* **关联本地实样结构与混淆特征（实盘校验）**：
  * **12–16 KB 标准化 ITSF/CHM 兵器库实样**：本地入库的朝鲜 APT CHM 样本均呈高度收敛的精简体积与 `0x49545346`（`ITSF`）文件头魔数，且因 LZX 压缩导致外部可见可打印字符率仅约 `0.161–0.162`：
    * `1.chm`（ScarCruft/APT37，`b31b89e6...`，`12,915` B，静态可见 28 条二进制基础字符串）。
    * `BN_FIU_2026.chm`（Kimsuky，`bc0fe921...`，`15,888` B，冒充金融情报机构 FIU 合规通知，内部暴露 `/wallet.hhc` 与 `/wallet.hhk` 目录条目名）。
    * `Review.chm`（Kimsuky，`0efbd18c...`，`15,686` B，冒充学术审稿诱饵，内部亦检出 `/wallet.hhc` 与 `/wallet.hhk` 目录条目名）。
  * **PowerShell 过渡加载器混淆与拼装特征（`c7a188ab...`，`5,047` B）**：
    * 脚本头部以字符串拼接请求 `hxxp://ryo[.]gamer[.]free/aes[.]js` 并释放至 `%TEMP%\aes.js`（同时包含 ROT13 编码串 `uggc://elb[.]tnzre[.]serr`）。
    * 内置 `Get-RandomName` 动态生成 8 位随机工作文件名规避固定路径特征。
    * 尾部采用凯撒字符位移（`+10`/`+14`，如 `($c-ge65-and$c-le90){[char](65+(($c-65+14)%26))}` 将 `Tuppqz` 解码为 `Hidden`）还原 `-ExecutionPolicy Bypass`、`-WindowStyle Hidden`，并以字符串切片 `'-Encode'+'dComman'+'d'` 隐藏派生下一阶段 PowerShell 进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SentinelOne Labs: Kimsuky Tailored Reconnaissance Toolkit](https://www.sentinelone.com/labs/kimsuky-ongoing-campaign-using-tailored-reconnaissance-toolkit)
* **真实下载样本**：
  * [MalwareBazaar: b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a](https://bazaar.abuse.ch/sample/b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a/) | SHA-256: `b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a` (`1.chm`, `ScarCruft-APT37-CHM`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ScarCruft-APT37-CHM_b31b89e646de_b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ScarCruft-APT37-CHM_b31b89e646de6e9c.chm`
  * [MalwareBazaar: bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653](https://bazaar.abuse.ch/sample/bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653/) | SHA-256: `bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653` (`BN_FIU_2026.chm`, `Kimsuky-FIU-CHM`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-FIU-CHM_bc0fe921f3da_bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-FIU-CHM_bc0fe921f3dae89d.chm`
  * [MalwareBazaar: 0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4](https://bazaar.abuse.ch/sample/0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4/) | SHA-256: `0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4` (`Review.chm`, `Kimsuky-CHM-Spearphish`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-CHM-Spearphish_0efbd18c7747_0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-CHM-Spearphish_0efbd18c77479b45.chm`
  * [MalwareBazaar: c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43](https://bazaar.abuse.ch/sample/c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43/) | SHA-256: `c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43` (`Kimsuky (Emerald Sleet)` PS1 过渡加载器) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_c7a188ab2668_c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_c7a188ab266894b9.ps1`
