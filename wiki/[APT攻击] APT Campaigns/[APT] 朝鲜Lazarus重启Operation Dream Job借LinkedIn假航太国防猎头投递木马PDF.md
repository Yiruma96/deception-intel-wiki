# [APT] 朝鲜Lazarus重启Operation Dream Job借LinkedIn假航太国防猎头投递木马PDF

* **攻击类型**：APT 假招聘定向社工诱骗与双轨端侧渗透（LinkedIn/社交平台假猎头投递加密载荷包、DLL 侧载 + 木马化 PDF 阅读器触发零日内核提权 `CVE-2026-68820` 与无文件后门；关联朝鲜假雇主投毒 NPM 包行动 Contagious Interview `CL-STA-0240` 及假求职渗透行动 Wagemole `CL-STA-0241`）
* **活跃时间与地区**：
  * **Operation Dream Job 新波次（Check Point 披露）**：2026 年初起持续活跃；其中 Windows 零日漏洞 `CVE-2026-68820` 由 Check Point Research 于 2026 年 7 月 28 日向微软报告，3 日后获微软确认，2026 年 8 月 5 日分配编号，2026 年 8 月 11 日在 Patch Tuesday 发布修复。主要针对欧洲、亚洲与南美洲的国防、航空航天及航空业机构（已确认波及法国、德国、巴西与印度）。
  * **Contagious Interview（`CL-STA-0240`）与 Wagemole（`CL-STA-0241`）（Unit 42 披露）**：`CL-STA-0240` 基础设施最早建于 2022 年 12 月、遥测活动始于 2023 年 3 月并持续活跃；`CL-STA-0241` 文件时间戳最早为 2022 年 8 月至 2022 年 12 月初并持续构成威胁，覆盖美国及非洲等全球远程 IT 与自由职业市场。
* **涉事软件与样本**：
  * **归因组织与行动代号**：朝鲜关联组织 **Lazarus Group**（Operation Dream Job）；朝鲜国家级威胁活动 **CL-STA-0240（Contagious Interview）** 与 **CL-STA-0241（Wagemole）**。
  * **诱饵载体与伪装品牌**：冒充 **Lockheed Martin - Brazil Branch**（洛克希德·马丁巴西分公司）职位描述 PDF、冒充隐私增强技术公司 **Enveil** 官网及职位文档 `Envil_Senior_Software_Enginee.pdf`、木马化 PDF 阅读器 **SecurityPDF**（`SecurityPDF.exe`，界面与缓存特征显示基于 SumatraPDF 改造，同目录含 `sumatrapdfcache`、`SumatraPDF-settings.txt`）；Contagious Interview 滥用 GitHub 免费账号（如 `brainjobs35` 的 `react-ecommerce` 仓库及 `ServiceWorker.js`）与 VS Code / Git / Node.js / NPM 生态，Wagemole 冒用被盗美国永久居民卡、美国 VoIP 电话与高贡献 GitHub 账号（如 1,108 次贡献记录）。
  * **恶意家族与漏洞利用**：`MISTPEN`（内存加载器，经 Microsoft Graph API 与 OneDrive 通信）、`ForestTiger`（Lazarus 长期后门）、Windows `AFD.sys` 内核零日提权漏洞 **`CVE-2026-68820`**（外形初似 2025 年 11 月修复的 `CVE-2025-60719`，已在全补丁 Windows 11 验证为新漏洞）、`Rootkit v3.1`（隐藏进程、禁用日志并篡改 Windows 软件可信校验机制）、`Troy`（单 DLL 模块化后门，支持 17 项指令）、`RelayShell`（未公开 PHP Webshell，植入被攻陷的 Roundcube 网页邮箱及 CMS 服务器，常利用 `CVE-2025-49113` 与暗网泄露凭证）；以及 `BeaverTail`（混淆 JS 窃密器与加载器）、`InvisibleFerret`（跨平台 Python 后门）与恶意下载的 `AnyDesk`。
  * **C2 与样本哈希**：详见下文“真实样本静态逆向与代码对抗特征”完整枚举（含 54 个 SHA-256 哈希、1 个域名与 9 个 IP）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充顶级航太防务猎头与在线面试引流

* **行为序列与强迫交互**：
  1. **Operation Dream Job（Check Point 披露）**：自 2026 年初起，Lazarus 威胁行动者在 LinkedIn 或即时通讯应用上冒充目标工程师熟知的知名企业（尤其是国防、航空航天与航空业公司）招聘官，向法国、德国、巴西、印度等地的专业技术人员抛出高薪职位机会。至少存在一起案例中，攻击者直接利用已沦陷的真实组织邮箱向新目标发送钓鱼消息，借用真实机构的信誉提高可信度。
  2. **Contagious Interview（`CL-STA-0240`，Unit 42 披露）**：攻击者在求职平台发布匿名或刻意模糊的招聘广告（或冒充 AI、加密货币、NFT 企业及猎头机构），亦通过邮件、社交媒体或开发者社区聊天频道联系软件开发者，邀请其参加在线视频面试。
  3. **Wagemole（`CL-STA-0241` 反向假求职渗透）**：朝鲜背景行动者反过来使用伪造或窃取的美国及多国身份（含被盗美国永久居民卡扫描件、美国 VoIP 号码、长期维护的 GitHub 仓库及话术脚本）应聘美国企业远程 IT 与招聘岗位及全球自由职业平台任务，并在地下市场求购或租借高信誉自由职业平台账号。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Check Point 报告：假招聘官建联）】**
> * 攻击者冒充知名国防与航空航天企业招聘人员，通过 LinkedIn 或即时通讯软件向目标提供极具吸引力的职业岗位，并附上详尽逼真的职位描述 PDF 或引导访问特定下载站点（Check Point 原文："an approach from a recruiter offering a role at a company the target would recognize, accompanied by a PDF describing the position in convincing detail"）。
>
> **【Wagemole（`CL-STA-0241`）面试准备脚本原话】**
> * `"I flied to [redacted] several week..."`（Unit 42 披露的电话面试准备脚本片段：求职者声称自己常驻美国，因疫情出国探亲暂在海外，但可立即开始远程工作，以此规避需部分现场办公的岗位核验。）
>
> **【Wagemole（`CL-STA-0241`）自由职业平台接单信息原话】**
> * `"Dear client. I have checked your job d..."`（Unit 42 披露的自由职业平台竞标消息开头截图。）

#### 阶段 2：投递加密职位压缩包 / 仿冒官网木马化 PDF 阅读器 / GitHub 恶意 NPM 包

* **行为序列与强迫交互**：
  1. **感染链一（DLL 侧载链路）**：在通过社工建立信任后，攻击者引导受害者下载一个加密压缩包，内含：一个合法且带数字签名的 PDF 阅读器可执行文件、一个恶意 DLL，以及一个伪装成 PDF 文档的加密载荷。
  2. **感染链二（木马化阅读器链路）**：在更近期的链条（与 ESET 2025 年披露的针对无人机行业攻击相似）中，受害者被指示从多个仿冒合法隐私技术公司 **Enveil** 的钓鱼网站下载名为 **`SecurityPDF`** 的木马化 PDF 阅读器（`SecurityPDF.exe`），并配合打开配套的招聘 PDF 文档（如 `Envil_Senior_Software_Enginee.pdf`）。
  3. **Contagious Interview 平行分支（恶意 NPM 面试审阅包）**：在线面试期间，开发者被要求在本地配置好 Visual Studio Code（含 Code Helper 等插件）、Git 与 Node.js/NPM 环境，随后应面试官要求从 GitHub 克隆并运行一个伪装成待审阅/待分析项目（如 `brainjobs35/react-ecommerce`）的恶意 NPM 包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Unit 42：在线面试诱导安装 NPM 包）】**
> * 面试官要求候选人在本地开发环境下载并安装托管在 GitHub 上的 NPM 软件包，将其包装为需要审阅或分析的测试项目（Unit 42 原文："The threat actor likely presents the package to the victim as software to review or analyze, but it actually contains malicious JavaScript designed to infect the victim’s host with backdoor malware."）。

#### 阶段 3：端内打开诱饵职位 PDF / 执行侧载或标记触发内存解密

* **行为序列与强迫交互**：
  1. **链一触发（DLL 侧载 + 诱饵展示）**：当受害者启动加密压缩包内的合法签名 PDF 阅读器时，同目录下的恶意 DLL 被侧载执行。一方面，它向受害者正常展示仿冒洛克希德·马丁巴西分公司（Lockheed Martin - Brazil Branch）“业务发展总监”职位的诱饵 PDF 以打消疑虑；另一方面，在内存中解密并运行轻量级下载器 **`MISTPEN`**。
  2. **链二触发（隐蔽标记检测）**：受害者安装并运行木马化阅读器 `SecurityPDF.exe` 打开仿冒 Enveil“高级软件工程师”的招聘文档 `Envil_Senior_Software_Enginee.pdf`。被改造的阅读器会检查通过其打开的任意 PDF 是否包含隐藏标记（hidden marker）；一旦检测到该标记，程序随即解密并启动内嵌载荷，将 **`Troy`** 后门直接加载至内存。
  3. **Contagious Interview 触发**：受害者在 Node.js 运行时下启动 NPM 包，触发高度混淆的 `BeaverTail` JavaScript 载荷。由于其依赖 Node.js 环境且需人工交互执行，在 VirusTotal 等传统静动态检测引擎中检出率极低或为零。
* **真实诱骗原话 / 界面文案**：

> **【恶意诱饵 PDF 文案（链一：仿冒 Lockheed Martin 招聘简章）】**
> * `"DIRECTOR, BUSINESS DEVELOPMENT"`（“业务发展总监”）
> * `"Lockheed Martin - Brazil Branch"`（“洛克希德·马丁 - 巴西分公司”）
> * `"Location: Brazil (Hybrid Options Available) | Report To: Vice President, Business Development | Travel: Regular travel to customer and company locations required"`（“地点：巴西（提供混合办公选项）| 汇报对象：业务发展副总裁 | 出差：需定期前往客户及公司地点出差”）
> * `"Lockheed Martin is seeking a Business Development (BD) Director to lead our strategic efforts within the Brazil market. This pivotal role serves as the primary liaison between the Brazilian Government, Ministry of Defense (MoD), and Lockheed Martin, providing critical insight into customer mission objectives and aligning them with Lockheed Martin’s world-class capabilities."`（“洛克希德·马丁正招聘一名业务发展总监，领导我们在巴西市场的战略工作。该关键职位将作为巴西政府、国防部与洛克希德·马丁之间的主要联络人，提供客户任务目标的关键洞察，并与洛克希德·马丁的世界级能力对齐。”）
>
> **【恶意诱饵 PDF 文案（链二：`SecurityPDF.exe` 打开的仿冒 Enveil 招聘简章）】**
> * `"Enveil - Senior Software Engineer"`（“Enveil - 高级软件工程师”）
> * `"Employment Overview | Employment Type: Full-Time | Location: Remote / Hybrid | Compensation: $25.00 per hour"`（“职位概览 | 雇佣类型：全职 | 地点：远程/混合 | 薪酬：每小时 25.00 美元”）
> * `"About Enveil: Enveil is a pioneering Privacy Enhancing Technology (PET) company transforming how organizations leverage sensitive data. Our solutions enable secure data usage, collaboration, and AI without exposing underlying information, helping enterprises unlock value while maintaining privacy and control."`（“关于 Enveil：Enveil 是一家领先的隐私增强技术公司，正在改变组织利用敏感数据的方式……”）
> * `"Position Overview: Seeking a highly motivated Senior Software Engineer to design, develop, and maintain scalable software systems supporting privacy-enhancing technologies, secure collaboration platforms, and AI-driven systems."`（“职位概览：招聘一名充满动力的资深软件工程师，负责设计、开发和维护支持隐私增强技术、安全协作平台及 AI 驱动系统的可扩展软件系统。”）

![阶段 3 实景（报告原图）：仿冒洛克希德·马丁巴西分公司“业务发展总监”职位的诱饵 PDF 内容](../assets/report_screenshots/p5_apt/blog-checkpoint-com-8debc3ca8f_0fa5e850.png)

![阶段 3 实景（报告原图）：木马化阅读器 SecurityPDF.exe 打开的仿冒 Enveil“高级软件工程师”诱饵 PDF 及同目录 SumatraPDF 配置与缓存文件](../assets/report_screenshots/p5_apt/blog-checkpoint-com-8debc3ca8f_9b44f2e3.png)

#### 阶段 4：零日内核提权 `CVE-2026-68820`、Rootkit v3.1 致盲 EDR 与长期驻留窃密

* **行为序列与强迫交互**：
  1. **`MISTPEN` 与 `AFD.sys` 零日提权**：`MISTPEN` 通过 Microsoft Graph API 与 OneDrive 与攻击者基础设施通信，运行侦察与持久化模块后，利用 Windows 网络连接核心组件 `AFD.sys` 中的未公开零日漏洞（**`CVE-2026-68820`**），从受限权限提升至操作系统内核级完全控制权限。
  2. **`Rootkit v3.1` 致盲与软件可信篡改**：取得内核控制权后，攻击者部署指定为 `v3.1` 的高能力 Rootkit（基于 Gen Digital 2024 年报告工具演进），向安全软件隐藏自身存在、关闭系统日志记录，并新增篡改 Windows 软件可信度校验机制的功能以规避 EDR 监控。
  3. **后门驻留与劫持第三方中继 C2**：提权成功后，`MISTPEN` 投递 Lazarus 经典长期后门 **`ForestTiger`**；而在链二中，**`Troy`** 单 DLL 后门通过一致的任务下发与响应框架执行文件枚举、上传下载、打包回传、交互式 Shell、终止进程、内存 DLL 注入与配置更新等 17 项指令。攻击者不自建专用 C2 服务器，而是利用暗网泄露凭证与 `CVE-2025-49113` 漏洞攻陷第三方 Roundcube 网页邮箱及 CMS 服务器，植入名为 **`RelayShell`** 的 PHP Webshell 作为纯文本文件中转站，并经商用 VPN 连接（已识别至少 17 个独立中继服务器标识符）。
  4. **Contagious Interview 窃密链路**：`BeaverTail` 在本地窃取浏览器中的加密钱包扩展数据、信用卡信息与 Solana 钱包密钥（`~/.config/solana/id.json`）后，回传至 1224 端口 C2 并拉取跨平台 Python 后门 `InvisibleFerret`，进而启动键盘/剪贴板记录、浏览器凭据解密回传、目录递归打包 FTP 外传及下载部署 `AnyDesk` 远控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Operation Dream Job 双感染链与 `Troy` / `RelayShell` 特征（Check Point）**：
  * **链一内存加载**：合法数字签名 PDF 阅读器侧载恶意 DLL，内存解密 `MISTPEN`（借 Microsoft Graph API / OneDrive 通信）→ 利用 `AFD.sys` 零日提权漏洞 `CVE-2026-68820`（全补丁 Windows 11 可复现）→ 运行 `Rootkit v3.1` 篡改 Windows 软件可信校验并禁用日志 → 部署 `ForestTiger` 后门。
  * **链二阅读器触发与 `Troy` 后门**：`SecurityPDF.exe` 在打开 PDF 时扫描隐藏标记（hidden marker），命中后在内存解密加载单 DLL 植入物 `Troy`（名称源于二进制中嵌入的 PDB 路径，此前 ESET 2025 年报告亦曾记录类似路径）。`Troy` 支持 **17 项操作员命令**，覆盖文件枚举、上传/下载、归档与外传、交互式 Shell、进程终止、内存 DLL 注入及配置更新。
  * **中继式 C2 架构**：攻陷存在 `CVE-2025-49113` 漏洞或凭证泄露的 Roundcube 网页邮箱与 CMS 服务器，部署 `RelayShell` PHP Webshell，通过简单文本文件在受感染终端与攻击者间中继命令与回执，已发现至少 17 个唯一服务器标识符。
* **Contagious Interview（`BeaverTail` + `InvisibleFerret`）技术特征（Unit 42）**：
  * **1. `BeaverTail` 搜寻的加密钱包浏览器扩展与本地路径**：
    * Chrome 扩展 ID：`fhbohimaelbohpjbbldcngcnapndodjp`（Binance Wallet）、`aeachknmefphepccionboohckonoeemg`（Coin98 Wallet）、`hnfanknocfeofbddgcijnmhnfnkdnaad`（Coinbase Wallet）、`hifafgmccdpekplomjjkcfgodnhcellj`（Crypto.com Wallet）、`nkbihfbeogaeaoehlefnkodbefgpgknn`（Metamask Wallet）、`bfnaelmomeimhlpmgjnjophhpkkoljpa`（Phantom Wallet）、`fnjhmkhhmkbjkkabndcnnogagogbneec`（Ronin Wallet）、`ibnejdfjmmkpcnlpebklmnkoeoihofec`（TRON Wallet）。
    * Microsoft Edge 扩展 ID：`ejbalbakoplchlghecdalmeeeajnimhm`（MetaMask Wallet）。
    * 本地钱包文件：`~/.config/solana/id.json`。
  * **2. `BeaverTail` 网络请求与落盘路径（端口 `1224`）**：
    * `POST hxxp://<c2_server>:1224/keys`：回传采集的系统与浏览器数据。
    * `POST hxxp://<c2_server>:1224/uploads`：回传 Solana 钱包等文件数据。
    * `GET hxxp://<c2_server>:1224/node/<node_js_runtime_environment_version>` → 保存为 `%USERPROFILE%\store.node`（用于解密 Chrome 凭据的辅助 DLL）。
    * `GET hxxp://<c2_server>:1224/pdown` → 保存为 `%TEMP%\p.zi` 或 `%HOMEPATH%\.pyp\`（Python 运行时及库）。
    * `GET hxxp://<c2_server>:1224/client/<campaign_id>` → 保存为 `%HOMEPATH%\.npl` 或 `~/.npl`（`InvisibleFerret` 初始脚本，Windows 执行命令为 `C:\Users\$USER$\.pyp\python.exe C:\Users\$USER$\.npl`）。
  * **3. `InvisibleFerret` 解码逻辑、子模块与 8 项 JSON C2 指令**：
    * **脚本通用解码例程**：`temp` 字符串前 8 个字符作为解码密钥，剩余部分经 Base64 解码后，使用该 8 字符密钥执行 XOR 循环解密。
    * **子模块拉取**：`hxxp://<c2_server>:1224/payload/<campaign_id>` 存为 `.n2/pay`（系统指纹采集：内网 IP、IP 地理定位、OS 版本/主机/用户名，JSON 上报）；`http://<c2_server>:1224/bow/<campaign_id>` 存为 `.n2/bow`（仅在非 macOS 系统下载，自动通过 `pip` 安装 `pyWinhook`、`pyperclip`、`psutil`、`pywin32`）；`ssh_any` 触发拉取 `http://<c2_server>:1224/adc/<campaign_id>`（服务端名 `any_<campaign_id>.py`）存为 `.n2/adc` 以部署并重启配置 `AnyDesk`。
    * **TCP/JSON C2 心跳与指令集**：心跳采用 `{"code": 0, "args": ...}` 携带 `sType`（campaign ID）与 `sHost`（主机名）；支持 8 项命令：
      * `ssh_cmd`：`args == "delete"` 时关闭会话并发送 `[close]`。
      * `ssh_obj`：执行 `args['cmd']` 并以 `code=1` 返回结果。
      * `ssh_clip`：回传键盘记录缓冲区与剪贴板数据（`code=3`）。
      * `ssh_run`：下载并运行浏览器窃密组件（`code=4`）。
      * `ssh_upload`：使用参数 `hn`（FTP 主机）、`un`（用户名）、`pw`（密码）向攻击者 FTP 上传指定目录/文件或递归匹配文件（含 `.xls`、`.doc` 及 `metamask`、`wallet` 等加密路径，过程发送 `code=5`）。
      * `ssh_kill`：终止 Chrome 与 Brave 浏览器进程（`code=6`）。
      * `ssh_any`：先发送 `code=7` 上报系统 OS，再下载运行恶意 AnyDesk 二进制。
      * `ssh_env`：采集 Windows `Documents` / `Downloads` 或其他系统 `/home` / `/Volumes` 目录上传至 FTP。
* **Unit 42 披露完整 IOC 清单**：
  * **BeaverTail 相关样本 SHA-256（39 个）**：
    `09a508e99b905330a3ebb7682c0dd5712e8eaa01a154b45a861ca12b6af29f86`、`0ce264819c7af1c485878ce795fd4727952157af7ffdea5f78bfd5b9d7806db1`、`104926c2c937b4597ea3493bccb7683ae812ef3c62c93a8fb008cfd64e05df59`、`1123fea9d3a52989ec34041f791045c216d19db69d71e62aa6b24a22d3278ef9`、`121ca625f582add0527f888bb84b31920183e78c7476228091ff2199ec5d796b`、`12c0f44a931b9d0d74a2892565363bedfa13bec8e48ff5cd2352dec968f407ee`、`1b21556fc8ecb9f8169ba0482de857b1f8a5cb120b2f1ac7729febe76f1eea83`、`1c905fa3a108f4c9bc0578882ce7af9682760b80af5232f130aa4f6463156b25`、`1f9169492d18bffacebe951a22495d5dec81f35b0929da7783b5f094efef7b48`、`2618a067e976f35f65aee95fecc9a8f52abea2fffd01e001f9865850435694cf`、`40645f9052e03fed3a33a7e0f58bc2c263eeae02cbc855b9308511f5dc134797`、`41a912d72ba9d5db95094be333f79b60cae943a2bd113e20cc171f86ebcb86cf`、`4c465e6c8f43f7d13a1b887ff26d9a30f77cf65dd3b6f2e9f7fe36c8b6e83003`、`4c605c6ef280b4ed5657fe97ba5b6106b10c4de02a40ae8c8907683129156efd`、`592769457001374fac7a44379282ddf28c2219020c88150e32853f7517896c34`、`61dff5cbad45b4fe0852ac95b96b62918742b9c90dd47c672cbe0d1dafccb6c5`、`6465f7ddc9cf8ab6714cbbd49e1fd472e19818a0babbaf3764e96552e179c9af`、`6b3fce8f2dad7e803418edd8dfc807b0252705c11ec77114498b01766102e849`、`700a582408cbda7ee79723b3969b8d10d67871ea31bb17c8ca3c0d94b481aa8c`、`709820850127201a17caab273e01bb36ce185b4c4f68cd1099110bb193c84c42`、`72ebfe69c69d2dd173bb92013ab44d895a3367f91f09e3f8d18acab44e37b26d`、`75f9f99295f86de85a8a2e4d73ed569bdb14a56a33d8240c72084f11752b207e`、`785f65f1853a08b0e86db5638fbd76e8cad5fe1359655716166a76035261c0be`、`7b718a46ae4de09ed4f2513df6e989afe1fbb1a0f59511a4689fac5e1745547d`、`7f8bb754f84a06b3e3617dd1138f07a918d11717cc63acaef8eb5c6d10101377`、`845d7978682fa19161281a35b62f4c447c477082a765d6fedb219877d0c90f31`、`9867f99a66e64f6bce0cfca18b124194a683b8e4cb0ced44f7cb09386e1b528d`、`9ae24a1912e4b0bab76ae97484b62ea22bdc27b7ea3e6472f18bf04ca66c87de`、`a2f8de3c5f5f6ecbf29c15afd43a7c13a5bf60023ecb371d39bcca6ceef1d2b7`、`b5f151f0a4288e148fd10e19c78399f5b7bdff2ad66940fadd20d6eae4b7518b`、`b833f40b2f3439f317cf95980b29bddd2245d2acc2d5c11e9690dd2fa4289585`、`c8c11f9b308ea5983eebd8a414684021cc4cc1f67e7398ff967a18ae202fb457`、`ceb59dbaf58a8de02f9d5e9b497321db0a19b7db4affd5b8d1a7e40d62775f96`、`d8f065d264b1112d6ee3cf34979289e89d9dcb30d2a3bd78cc797a81d3d56f56`、`db6e75987cabdbfc21d0fdcb1cdae9887c492cab2b2ff1e529601a34a2abfd99`、`de42155e14a3c9c4d919316d6ba830229533de5063fcd110f53e2395ef3aa77a`、`e2a940c7d19409e960427749519dc02293abe58a1bef78404a8390f818e40d08`、`fc9bb03998a89524ce5a0f859feb45806983aa4feb5f4d436107198ca869ff6f`、`ff620bd560485c13a58a0de941bd3e52943036e6a05306e928f7c626998822fb`。
  * **BeaverTail 下载的 DLL 文件 SHA-256（3 个）**：
    `da6d9c837c7c2531f0dbb7ce92bfceba4a9979953b6d49ed0862551d4b465adc`、`2d8a5b637a95de3b709780898b7c3957f93d72806e87302f50c40fe850471a44`、`c5a73896dc628c23a0b6210f50019445e2b8bfc9770f4c81e1fed097f02dfade`。
  * **InvisibleFerret 相关文件 SHA-256（12 个）**：
    `35434e903bc3be183fa07b9e99d49c0b0b3d8cf6cbd383518e9a9d753d25b672`、`305de20b24e2662d47f06f16a5998ef933a5f8e92f9ecadf82129b484769bbac`、`39e7f94684129efce4d070d89e27508709f95fa55d9721f7b5d52f8b66b95ceb`、`ab198c5a79cd9dedb271bd8a56ab568fbd91984f269f075d8b65173e749a8fde`、`444f56157dfcf9fc2347911a00fe9f3e3cb7971dccf67e1359d2f99a35aed88e`、`4f50051ae3cb57f10506c6d69d7c9739c90ef21bfb82b14da6f4b407b6febac0`、`276863ee7b250419411b39c8539c31857752e54b53b072dffd0d3669f2914216`、`617c62da1c228ec6d264f89e375e9a594a72a714a9701ed3268aa4742925112b`、`c547b80e1026d562ac851be007792ae98ddc1f3f8776741a72035aca3f18d277`、`03185038cad7126663550d2290a14a166494fdd7ab0978b98667d64bda6e27cc`、`2d300410a3edb77b5f1f0ff2aa2d378425d984f15028c35dfad20fc750a6671a`、`92aeea4c32013b935cd8550a082aff1014d0cd2c2b7d861b43a344de83b68129`。
  * **Contagious Interview 关联域名与 C2 IP**：
    `blocktestingto[.]com`、`144.172.74[.]48`、`144.172.79[.]23`、`167.88.168[.]152`、`167.88.168[.]24`、`172.86.123[.]35`、`45.61.129[.]255`、`45.61.130[.]0`、`45.61.160[.]14`、`45.61.169[.]187`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point: Fake Job Offers Deliver Zero-Day Exploit (Dream Job)](https://blog.checkpoint.com/research/state-sponsored-hackers-use-fake-job-offers-to-deliver-new-zero-day-exploit)
  * [Unit 42: North Korea Campaigns Targeting Job Hunters](https://unit42.paloaltonetworks.com/two-campaigns-by-north-korea-bad-actors-target-job-hunters)
