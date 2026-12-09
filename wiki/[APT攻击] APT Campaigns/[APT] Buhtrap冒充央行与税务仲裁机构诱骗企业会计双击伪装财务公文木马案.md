# [APT] Buhtrap冒充央行与税务仲裁机构诱骗企业会计双击伪装财务公文木马案

* **攻击类型**：面向企业财务与会计部门的 APT 级定向网络银行木马攻击（RTF 漏洞财务诱饵文档 + 欺诈签名自解压模块包 + 合法输入法 DLL 侧加载与智能卡/网银盗转）
* **活跃时间与地区**：截至 2015 年 4 月已持续活跃逾一年（2014 年底起被 ESET 重点追踪；欺诈性代码签名证书有效期集中于 2014 年 9 月—2015 年 12 月；最新银行木马模块编译时间为 2015 年 1 月 18 日） · 俄罗斯（ESET 遥测显示检测高度集中于俄罗斯，样本严格校验默认 Windows 区域语言为俄语 `1049` 方执行安装；进程检测清单亦含个别乌克兰网银客户端） · 针对俄罗斯企业会计部门（`Buhtrap` 源自俄语“会计师”`Buhgalter` 与“陷阱”`trap`），内置 **22 类**网银 URL 匹配模式与 **120 余个**俄语区银行/智能卡/财务客户端进程监控列表，动用 **4 张**莫斯科公司名下欺诈性获取的合法代码签名证书（原文未披露公开总涉案金额）
* **涉事软件与样本**：
  * **威胁行动**：Operation Buhtrap（战术与工具链近似 Anunak / Carbanak）
  * **诱饵公文与漏洞**：Word RTF 文档附件（利用 `CVE-2012-0158`），包括 `Счет № 522375-ФЛОРЛ-14-115.doc`（伪造发票）、`kontrakt87.doc`（伪造俄罗斯移动运营商 MegaFon `ОАО «МегаФон»` 通信服务合同）
  * **恶意模块与被滥用软件**：NSIS 打包木马下载器、加密 `7z` 自解压可执行包（内置 `install.cmd`）、`l1.exe` 与 `cc1.exe`（Carberp 变种 `cryptbase.dll` + `wusa.exe` 提权）及 `CVE-2013-3660` 提权工具、`mimi.exe`（无交互修改版 Mimikatz 32/64 位）、`xtm.exe`（开启远程桌面与并发多用户登录）、`lmpack.exe`（静默部署第三方远控 `LiteManager`）、`pn_pack.exe`（安装 Yandex `Punto` 输入法并通过 DLL 侧加载注入加密间谍 DLL）；沙箱反制良性替代包（Windows Live Toolbar）
  * **欺诈性代码签名证书（4 张莫斯科注册公司证书，均已通报吊销）**：
    * `Stroi-Tekh-Sever`（2014-09-25 至 2015-09-26，Serial: `07 ac 7c a0 d1 69 d7 d3 86 ee 08 01 19 95 99 f2`，Thumbprint: `cf5a43d14c6ad0c7fdbcbe632ab7c789e39443ee`）
    * `Flash`（2014-12-18 至 2015-12-19，Serial: `57 a8 f7 1c 7e 2b 97 8c 71 60 ba 07 5e ca b4 6c`，Thumbprint: `e9af1f9af597a9330c52a7686bf70b0094ad7616`）
    * `OOO "Techcom"`（2014-12-22 至 2015-12-23，Serial: `00 e9 fb cb 1b c3 8b 66 8d 9e ba a4 73 11 76 01 41`，Thumbprint: `3e1a6e52a1756017dd8f03ff85ec353273b20c66`）
    * `Torg-Group`（2014-10-30 至 2015-10-31，Serial: `13 01 47 51 84 46 19 e6 b5 7f de ca 34 e6 04 aa`，Thumbprint: `efad94fc87b2b3a652f1a98901204ea8fbeef474`）
  * **C2 域名（伪装俄罗斯会计论坛与财务软件网站）与 IP**：`store.kontur-expres.com`、`balans2w.balans2.com`、`forum.buhonline.info`、`rss.mercurynews.biz`、`topic.buhgalter-info.com`、`help.b-kontur.org`；硬编码 IP：`91.218.231.79`
  * **7z 自解压包分发 URL**：`hXXp://playback.savefrom.biz/video/video1.cab`、`hXXp://playback.savefrom.biz/video/video_1.cab`、`hXXp://download.sendspace.biz/file/install.cab`、`hXXp://download.sendspace.biz/file/l.cab`、`hXXp://library.source-forge.info/cab/cabinstal.cab`、`hXXp://library.source-forge.info/cab/cabinstal3.cab`、`hXXp://new.pikabu-story.com/file/file1.cab`、`hXXp://new.pikabu-story.com/file/mega.cab`、`hXXp://getdownloadsfile.com/file/new1.cab`
  * **SHA-1 哈希（ESET 披露）**：
    * `64b79c92388244a8145bb786ba5f6b7d168fe620`（RTF 漏洞文档，`Win32/Exploit.CVE-2012-0158.II`）
    * `cac0b41ef7eedcd3a8a5f83f7424c426ca05925c`（RTF 漏洞文档，`Win32/Exploit.CVE-2012-0158.JW`）
    * `9d081716e83c3075b2c80bb8806a257eed35929c`（NSIS 下载器，`NSIS/TrojanDownloader.Agent.NQP`）
    * `b29e9611f081197f273c475c5d185d774b2ca3d2`（NSIS 下载器，`Win32/RA-based.AB`）
    * `81b15a774c2fe146aeebaf9c10a5b907e38cdd26`（7z 自解压 exe，`Win32/RA-based.AB`）
    * `3a643be0cea73084c6e4e6fe5dd3626e7f54e9ce`（7z 自解压 exe，`Win32/RA-based.NBM`）
    * `ba8168c0b69d345098ebc1c3b7c90ca28097e4ff`（解密后的银行木马 DLL，`Win32/Spy.Agent.ONE`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：向俄罗斯企业财务部门发送商业发票与通信合同钓鱼邮件

* **行为序列与强迫交互**：
  1. 攻击者通过定向垃圾/钓鱼邮件（spam）向俄罗斯企业（尤其是财会部门 `Buhgalter`）投递伪装为日常商业票据或电信服务合同的 Microsoft Word（RTF）附件，诱骗会计人员在办公终端打开附件。
  2. 样本命名高度贴近企业日常财务往来，包括 `Счет № 522375-ФЛОРЛ-14-115.doc`（账单/发票）与 `kontrakt87.doc`（俄罗斯大型移动运营商 MegaFon 通用通信服务合同）。
* **真实诱骗原话 / 界面文案**：原文未披露钓鱼邮件正文话术，具体文档命名与界面文案内涵见阶段 2 实景诱饵。

#### 阶段 2：展示逼真财务公文诱饵并利用 RTF 漏洞静默执行下载器

* **行为序列与强迫交互**：
  1. 会计人员打开附件后，前台正常展示极具迷惑性的俄语财务公文：
     * 发票诱饵文档载有收款方 `ООО НПП "Стройинжиниринг"`、付款方 `ООО "Теле МИГ"`、银行账号（БИК/К/сч/Р/сч）、36,000 卢布电工培训服务明细以及伪造公章和副总签字；
     * 合同诱饵文档则仿冒 `ОАО «МегаФон»`（MegaFon）政府通信服务合同模板。
  2. 若受害者办公软件未修补存在三年的 `CVE-2012-0158` 漏洞，打开文档同时即触发漏洞利用代码，静默释放并运行经过 NSIS 打包的木马下载器。
* **真实诱骗原话 / 界面文案**：

> **【伪造发票诱饵文档文件名与表头原话】**
> * `"Счет № 522375-ФЛОРЛ-14-115.doc"`（账单第 522375-FLORL-14-115 号）
> * `"СЧЕТ № 21 от 20.03.2014 г."`（2014 年 3 月 20 日第 21 号账单——“Оказание услуг по организации повышения квалификации ИТР по договору №18 от 13.03.2014 г. по теме: «Электроснабжение» / Всего к оплате: 36 000,00”〔按 2014 年 3 月 13 日第 18 号合同提供“供电”专题工程技术人员培训服务 / 应付总额：36,000.00 卢布〕）
>
> **【伪造电信服务合同诱饵文档文件名与表头原话】**
> * `"kontrakt87.doc"`（第 87 号合同）
> * `"ГОСУДАРСТВЕННЫЙ КОНТРАКТ № ___ НА ОКАЗАНИЕ УСЛУГ СВЯЗИ"`（通信服务提供政府合同第 ___ 号——“Открытое акционерное общество «МегаФон»”〔MegaFon 开放式股份公司〕）

![阶段 2 实景（报告原图）：Buhtrap 伪造俄语商业发票诱饵文档（抬头「СЧЕТ № 21 от 20.03.2014 г.」，开票金额 36,000 卢布并附伪造公章与签字）](../assets/report_screenshots/p5_apt/www-welivesecurity-com-2c1cd3379a_d628b025.png)

![阶段 2 实景（报告原图）：Buhtrap 仿冒俄罗斯运营商 MegaFon 拟定的通信服务合同诱饵文档（抬头「ГОСУДАРСТВЕННЫЙ КОНТРАКТ № ___ НА ОКАЗАНИЕ УСЛУГ СВЯЗИ」）](../assets/report_screenshots/p5_apt/www-welivesecurity-com-2c1cd3379a_7782bc5f.png)

#### 阶段 3：俄语环境与网银终端精准校验、欺诈签名模块化投递及输入法侧加载

* **行为序列与强迫交互**：
  1. **沙箱反制与良性诱饵混淆**：NSIS 下载器启动后首先检测恶意软件分析工具与虚拟机环境，发现即退出；在早期版本中，若环境未通过筛选，C2 甚至会下发一个**良性**压缩包安装 `Windows Live Toolbar`，以此欺骗自动化沙箱分析系统误判为无害。
  2. **俄语区域与网银/智能卡环境筛查**：确认默认 Windows 区域语言为俄罗斯（`1049`）后，通过 `FindFirst/NextUrlCacheEntry` 与注册表 `Software\Microsoft\Internet Explorer\TypedURLs` 检索是否访问过 `*ICPortalSSL`、`*ibank`、`*clbank.minbank.ru`、`*sberweb.zubsb.ru` 等 22 类网银 URL 模式，并扫描主机是否运行 `scardsvr.exe`（微软智能卡读卡器服务）或 120 余款俄罗斯银行客户端（如 `CliBank.exe`、`Bankline.EXE`、`ClientBank.exe`、`Zvit1DF.exe`、`nlnotes.exe` 等）。
  3. **欺诈证书签名包与本地提权**：通过校验后，从 C2 拉取带密码保护的 7z 自解压可执行总包（多数模块使用从 4 家莫斯科公司欺诈获取的有效代码签名证书签名），解压后执行 `install.cmd` 判断系统版本与当前权限；若为受限账户，则依次尝试两种提权方式：释放 `l1.exe` 与 `cc1.exe`（将打补丁的 `cryptbase.dll` 打包为 `.msu` 并调用 `wusa.exe` 注入系统目录，源自 Carberp 泄露源码），或利用 `CVE-2013-3660`（自带 32/64 位载荷）。
  4. **后门部署与 Yandex Punto DLL 侧加载**：不同目标会收到差异化模块组合，核心包括：
     * `mimi.exe`：去除交互界面的 Mimikatz，自动连续执行 `privilege::debug` 与 `sekurlsa:logonPasswords` 转储当前账户明文密码；
     * `xtm.exe`：在 WinXP 等系统开启远程桌面服务、修改注册表/策略允许**多用户并发 RDP 登录**并创建新控制账号；
     * `lmpack.exe`：利用命令行参数静默安装第三方远控软件 `LiteManager`、自动配置防火墙放行规则并静默启动；
     * `pn_pack.exe`：先安装俄罗斯用户常用的合法自动切换键盘语言工具 **Yandex `Punto`**，随后滥用其加载机制通过 **DLL 侧加载（DLL side-loading）**在内存中解密运行核心银行木马 DLL（`Win32/Spy.Agent.ONE`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面交互文案。

#### 阶段 4：键盘剪贴板与智能卡窃听、C2 下发载荷及远程盗转对公资金

* **行为序列与强迫交互**：
  1. **三线程隐蔽窃听与智能卡枚举**：被 `Punto` 进程侧加载的加密银行木马 DLL 启动 3 个工作线程，持续记录全部键盘输入、截取剪贴板内容，并主动枚举系统中插入的**银行智能卡（Smart Cards）**。
  2. **RC4 加密信标与按需下发攻击代码**：木马内部字符串与网络通信均使用 RC4 加密（所有分析样本在与 C2 通信时均携带固定标志字符串 `"TEST_BOTNET"`），每隔 **2 分钟**向伪装为俄罗斯会计论坛/财务服务商的 C2 域名（如 `forum.buhonline.info`、`topic.buhgalter-info.com`、`help.b-kontur.org`）上报状态；一旦检测到目标插入智能卡或处于特定网银操作状态，C2 即可响应指令 `MZ`（创建新进程执行下发的可执行文件）或 `LD`（将代码写入可执行内存并起新线程运行）。
  3. **企业内网横向渗透与对公资金盗转**：犯罪团伙在攻陷首台财务电脑后，借助已获取的管理员凭据、`LiteManager` 及并发 RDP 通道向企业内其他主机横向扩散，长期监视财务人员网银操作并伺机发起欺诈性大额对公转账。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段涉诈界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Windows 区域与网银浏览历史侦察特征**：
  * 校验系统 Locale ID 等于 `1049`（Russian）；
  * 调用 IE API `FindFirst/NextUrlCacheEntry` 及读取注册表 `Software\Microsoft\Internet Explorer\TypedURLs` 匹配 22 类网银 URL 特征（`*ICPortalSSL`、`*ibank`、`*i-elba`、`*sib.taatta.net`、`*ibrs`、`*clbank.minbank.ru`、`*isfront.priovtb.com`、`*iclient`、`*chelindbank.ru/online/`、`*ISAPIgate.dll`、`*e-plat.mdmbank.com`、`*uwagb`、`*bsi.dll`、`*sberweb.zubsb.ru`、`*wwwbank`、`*PortalSSL`、`*ibc`、`*dbo`、`*IIS-Gate.dll`、`*elbrus`、`*ib`、`*beta.mcb.ru`）。
* **提权与无交互凭据转储链**：
  * `l1.exe` + `cc1.exe` 复制 `cryptbase.dll` 至 `%USERPROFILE%`，打补丁并封装为 `.msu` 升级包后调用 `wusa.exe` 绕过 UAC 写入系统目录执行；
  * `mimi.exe` 内嵌 32/64 位修改版 Mimikatz，剥离人工交互提示并硬编码依次调用 `privilege::debug` 与 `sekurlsa:logonPasswords`。
* **Yandex Punto DLL 侧加载与 C2 指令集**：
  * `pn_pack.exe` 合法安装 Yandex `Punto` 并劫持加载加密 DLL（`Win32/Spy.Agent.ONE`），所有字符串及每 2 分钟回连通信采用 RC4 加密，报文携带 `"TEST_BOTNET"` 标识；
  * C2 响应指令定义：
    * `MZ`：载荷为 PE 可执行文件，木马调用 `CreateProcess` API 直接启动；
    * `LD`：载荷为裸代码片段，木马将其写入可执行内存页并创建新线程执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Operation Buhtrap, the trap for Russian accountants - ESET Research](https://www.welivesecurity.com/2015/04/09/operation-buhtrap)
  * [Buhtrap: The Evolution of Targeted Attacks Against Financial Institutions - Group-IB](https://www.group-ib.com/resources/research-hub/buhtrap)
