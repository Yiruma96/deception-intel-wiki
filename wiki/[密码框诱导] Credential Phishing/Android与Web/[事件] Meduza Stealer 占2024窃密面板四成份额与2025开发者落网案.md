# [事件] Meduza Stealer 占2024窃密面板四成份额与2025开发者落网案

* **攻击类型**：Windows 信息窃密木马（Infostealer-as-a-Service）· Windows SmartScreen 安全机制绕过漏洞利用（`CVE-2024-21412`）+ 诱饵文档掩护的多阶段内存注入（HTA / HijackLoader / Steganography）+ 钓鱼邮件与虚假 Telegram 技术支持机器人诱导投递
* **活跃时间与地区**：2023 年首次出现，2024 年 7 月披露大规模漏洞利用活动，2024 年 10 月与 2025 年持续活跃，2025 年 10 月 30 日披露开发者落网 · 全球多地区（涵盖北美、西班牙、泰国，以及乌克兰、波兰与俄罗斯阿斯特拉罕州等） · 3 名疑似核心开发者在莫斯科及周边地区被捕，涉案人员若定罪最高面临 4 年监禁；FortiGuard 披露载荷可收割 4 款主流密码管理器、39 款桌面加密钱包、37 类浏览器及逾百个 Chrome 浏览器扩展数据
* **涉事软件与样本**：
  * **恶意家族**：Meduza Stealer（含 v2.9 版本，2023 年起在俄语黑客论坛及 Telegram 频道以付费服务形式售卖）、ACR Stealer、HijackLoader
  * **伪装载体与诱饵**：伪装为工业自动化公司的钓鱼邮件（2023 年）、冒充乌克兰政府动员应用的虚假 Telegram“技术支持（technical support）”机器人（2024 年 10 月）、针对特定地区的清洁诱饵 PDF 文档（北美、西班牙、泰国）、隐写载荷图像（`hxxps://i.imghippo[.]com/files/0hVAM1719847927[.]png`）
  * **受针对应用与凭证目标**：密码管理器（Bitwarden、NordPass、1Password、RoboForm）、桌面加密钱包与认证器（Bitcoin、Binance、Electrum、Ethereum、Exodus、Ledger Live、Authy Desktop、Monero、Coinomi 等 39 款）、浏览器（Google Chrome 各分支、Microsoft Edge、Brave-Browser、Mozilla Firefox、Opera 等 37 类）、即时通讯（Telegram、Signal、WhatsApp、Pidgin 等 7 款）、FTP/邮件/VPN 客户端（FileZilla、Thunderbird、NordVPN、AnyDesk 等）及 100 余个 Chrome 钱包/插件扩展（含 MetaMask `nkbihfbeogaeaoehlefnkodbefgpgknn` 等）
  * **C2 与基础设施**：Meduza Stealer 面板 `hxxp://5[.]42[.]107[.]78/auth/login`；投递域名 `21centuryart[.]com`；Dead Drop Resolver 托管页面 `hxxps://steamcommunity[.]com/profiles/76561199679420718`；配置下发地址 `hxxps://pcvcf[.]xyz/ujs/a4347708-adfb-411c-8f57-c2c166fcbe1d`；其余关联域名与 IP 包括 `62[.]133[.]61[.]26`、`62[.]133[.]61[.]43`、`scratchedcards[.]com`、`proffyrobharborye[.]xyz`、`answerrsdo[.]shop`、`pcvvf[.]xyz`、`pdddk[.]xyz`、`pdddj[.]xyz`、`pddbj[.]xyz`、`pbpbj[.]xyz`、`pbdbj[.]xyz`、`ptdrf[.]xyz`、`pqdrf[.]xyz`
  * **样本 SHA-256 哈希**：
    * `e15b200048fdddaedb24a84e99d6d7b950be020692c02b46902bf5af8fb50949`
    * `547b6e08b0142b4f8d024bac78eb1ff399198a8d8505ce365b352e181fc4a544`
    * `bd823f525c128149d70f633e524a06a0c5dc1ca14dd56ca7d2a8404e5a573078`
    * `982338768465b79cc8acd873a1be2793fccbaa4f28933bcdf56b1d8aa6919b47`
    * `bc6933a8fc324b907e6cf3ded3f76adc27a6ad2445b4f5db1723ac3ec86ed10d`
    * `59d2c2ca389ab1ba1fefa4a06b14ae18a8f5b70644158d5ec4fb7a7eac4c0a08`
    * `8568226767ac2748eccc7b9832fac33e8aa6bfdc03eafa6a34fb5d81e5992497`
    * `4043aa37b5ba577dd99f6ca35c644246094f4f579415652895e6750fb9823bd9`
    * `0604e7f0b4f7790053991c33359ad427c9bf74c62bec3e2d16984956d0fb9c19`
    * `8c6d355a987bb09307e0af6ac8c3373c1c4cbfbceeeb1159a96a75f19230ede6`
    * `de6960d51247844587a21cc0685276f966747e324eb444e6e975b0791556f34f`
    * `6c779e427b8d861896eacdeb812f9f388ebd43f587c84a243c7dab9ef65d151c`
    * `08c75c6a9582d49ea3fe780509b6f0c9371cfcd0be130bc561fae658b055a671`
    * `abc54ff9f6823359071d755b151233c08bc2ed1996148ac61cfb99c7e8392bfe`
    * `643dde3f461907a94f145b3cd8fe37dbad63aec85a4e5ed759fe843b9214a8d2`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触、社交伪装与 SmartScreen 漏洞引流

* **行为序列与强迫交互**：
  1. **黑产服务化与多渠道诱饵投递（2023–2025）**：Meduza Stealer 自 2023 年起在俄语黑客论坛及 Telegram 频道作为付费窃密服务（MaaS）兜售，在多地引发不同形态的社工钓鱼活动：
     * **2023 年波兰与俄罗斯工业钓鱼活动**：攻击者发送冒充工业自动化公司的钓鱼邮件诱导目标点击执行载荷。
     * **2024 年 10 月乌克兰政府动员应用钓鱼活动**：威胁分子部署虚假的 Telegram“技术支持（technical support）”机器人，诱骗乌克兰政府动员应用的用户下载运行 Meduza Stealer，波及军事与政府机构目标。
     * **2024 年 7 月 `CVE-2024-21412` 大规模漏洞利用活动（FortiGuard 披露）**：攻击者构造指向远程服务器的恶意链接，利用 Microsoft Windows SmartScreen 安全绕过漏洞（`CVE-2024-21412`）逃避 SmartScreen 安全警告弹窗拦截，引导受害者点击获取恶意的 `.url` 文件并触发下载 `.lnk` 快捷方式文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字话术（仅披露攻击者使用工业自动化公司钓鱼邮件及冒充乌克兰政府动员应用的 Telegram `"technical support"` 机器人实施社工引导）。

#### 阶段 2：静默 HTA 执行与地区定制诱饵 PDF 掩护

* **行为序列与强迫交互**：
  1. 受害者触发 `.lnk` 文件后，快捷方式调用 `forfiles` 命令启动 PowerShell，随后执行 `mshta` 从远程服务器 `hxxps://21centuryart.com` 拉取一个在叠加层（overlay）中嵌入 HTA 脚本的可执行文件。
  2. 该 HTA 脚本显式设置窗口最小化与任务栏隐藏参数（`WINDOWSTATE="minimize"`、`SHOWTASKBAR="no"`），在不弹出任何可见窗口的前提下于后台静默解密并执行下一阶段 PowerShell 代码。
  3. PowerShell 代码向受害主机的 `%AppData%` 目录同时下载两个文件：其一为针对特定国家/地区（北美、西班牙、泰国）定制的正常清洁诱饵 PDF 文档（Decoy PDF），立即打开以吸引受害者注意力并掩盖后台异常；其二为负责后续内存注入的 Shellcode 注入器可执行文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱饵 PDF 的具体文字内容。

#### 阶段 3：反调试规避、图像隐写解码与跨进程注入

* **行为序列与强迫交互**：
  1. 攻击链中部署了两类 Shellcode 注入器以规避杀毒软件检测：
     * **变体一（图像隐写 + HijackLoader，2024 年 7 月中旬在 VirusTotal 检出率极低）**：注入器先执行反调试检测，随后从 Imghippo 图床下载 PNG/JPG 图像文件（`hxxps://i.imghippo[.]com/files/0hVAM1719847927[.]png`），调用 Windows API `GdipBitmapGetPixel` 读取图像像素并解码还原出 Shellcode 字节。随后跳转至 `dword ptr ss:[ebp-F4]` 执行 Shellcode；Shellcode 通过 CRC32 哈希动态解析 Windows API，在 `%TEMP%` 目录下创建文件夹并释放带有特征加密字节（`\x49\x44\x41\x54\xC6\xA5\x79\xEA`）的 HijackLoader 组件。
     * **变体二（内存映射直接注入）**：直接从 `.data` 节区解密代码，连续调用 `NtCreateSection`、`NtMapViewOfSection`、`NtUnmapViewOfSection`、再次 `NtMapViewOfSection` 及 `NtProtectVirtualMemory` 将 Shellcode 注入合法进程空间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程在后台静默完成）。

#### 阶段 4：全维度凭据/加密资产窃密与 C2 回传

* **行为序列与强迫交互**：
  1. 注入器与 HijackLoader 最终在内存中拉起 **Meduza Stealer v2.9** 与 **ACR Stealer** 载荷，并将窃密数据回传至 Web 管理面板（如 Meduza Stealer 面板 `hxxp://5[.]42[.]107[.]78/auth/login`）。
  2. 其中 ACR Stealer 采用 Dead Drop Resolver（DDR）隐蔽通信机制，先访问 Steam 社区个人主页（`hxxps://steamcommunity[.]com/profiles/76561199679420718`）并检索含特定标记 `"t6t"` 的 Base64 编码字符串以解析真实 C2 主机名，随后拼接生成 `hxxps://pcvcf[.]xyz/ujs/a4347708-adfb-411c-8f57-c2c166fcbe1d` 获取编码配置参数。
  3. 窃密模块全面扫描并收割本机 `Documents` 与 `Recent` 路径下的文本文件，以及 37 类浏览器（Chrome/Edge/Firefox/Brave/Opera 等保存的密码与会话）、Bitwarden/NordPass/1Password/RoboForm 等 4 款密码管理器、39 款桌面加密钱包（Ledger Live、Exodus、Electrum、Authy Desktop 等）、逾 100 个 Chrome 钱包扩展（含 MetaMask 等）及 Telegram/Signal/WhatsApp/AnyDesk 等高价值凭证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：跨国追查与 2025 年 10 月核心嫌疑人落网

* **行为序列与强迫交互**：
  1. 2025 年初，该团伙还涉嫌利用同类恶意软件窃取俄罗斯阿斯特拉罕州（Astrakhan region）一家机构的数据，并被俄方指控另行开发了用于关闭杀毒软件防护及构建僵尸网络的恶意程序。
  2. 2025 年 10 月 30 日，俄罗斯内务部发言人伊琳娜·沃尔克（Irina Volk）通报称，俄警方在莫斯科及周边地区展开破门突袭抓捕行动，拘留 3 名疑似 Meduza Stealer 开发者与售卖者（官方称之为“年轻 IT 专家”），现场查扣电脑设备、手机及银行卡；若罪名成立，3 人最高面临 4 年监禁。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段涉诈话术。

![阶段 5 实景（报告原图）：俄罗斯内务部发布的抓捕行动视频截图，显示涉案嫌疑人在住所内被警方控制](../../assets/report_screenshots/p2_cred/therecord-media-cf9bb2546f_1adfe8f2.png)

---

### 真实样本静态逆向与代码对抗特征

* **静默 HTA 叠加层与多阶段 Loader 链**：`.lnk` 快捷方式通过 `forfiles` 调用 PowerShell 与 `mshta` 从远端拉取叠加层（overlay）内嵌 HTA 脚本的 EXE，HTA 脚本强制配置 `WINDOWSTATE="minimize"` 与 `SHOWTASKBAR="no"` 实现无窗静默解码，随后落地清洁诱饵 PDF 与隐写/注入器。
* **基于像素的隐写载荷提取与动态 API 解析**：
  * 图像注入器下载远程 PNG 后，调用 `GdipBitmapGetPixel` 从像素中逐字节提取 Shellcode，并在执行前进行反调试检查，通过 `dword ptr ss:[ebp-F4]` 转入 Shellcode 入口。
  * Shellcode 使用 CRC32 哈希表动态解析 Windows API，释放含特征头 `\x49\x44\x41\x54\xC6\xA5\x79\xEA` 的 HijackLoader 文件至 `%TEMP%`；另一变体则直接调用 `NtCreateSection` → `NtMapViewOfSection` → `NtUnmapViewOfSection` → `NtMapViewOfSection` → `NtProtectVirtualMemory` 原生 NT API 序列完成进程镂空/内存节映射注入。
* **基于合法社区页面的 Dead Drop Resolver（DDR）**：ACR Stealer 将 C2 地址经 Base64 编码后隐匿于 Steam 社区页面（标记 `"t6t"`），运行时动态读取并拼接路径获取 JSON/编码配置，从而绕过静态域名/IP 封锁。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Exploiting CVE-2024-21412: Stealer Campaign Unleashed - FortiGuard Labs](https://www.fortinet.com/blog/threat-research/exploiting-cve-2024-21412-stealer-campaign-unleashed)
  * [Meduza Stealer Suspected Developers Arrested in Russia - The Record](https://therecord.media/meduza-stealer-malware-suspected-developers-arrested-russia)
