# [APT] Head Mare投递伪装政府采购合同与招标技术规范双扩展名压缩包植入PhantomDL案

* **攻击类型**：定向鱼叉式网络钓鱼（Spear Phishing）· WinRAR 归档路径遍历漏洞利用（CVE-2023-38831）+ 双扩展名商务公文伪装与双阶段勒索部署
* **活跃时间与地区**：2023 年起在社交平台 X（`@head_mare`）公开认领行动（部分关联服务器与工具早于 2022 年 3 月出现，报告披露截至 2024 年 9 月）· 俄罗斯与白俄罗斯 · 原文披露定量指标：截至研究发布时已公开认领 9 家受害组织（覆盖政府机构、交通运输、能源、制造业与娱乐业），且 Kaspersky 遥测显示所有关联样本仅在俄罗斯与白俄罗斯检出
* **涉事软件与样本**：
  * **伪装文件名（商务公文命名 + 空格填充双扩展名）**：`Счет-Фактура.pdf .exe`、`договор_ №367кх_от_29.04.2024_и_доп_соглашение_ртсс 022_контракт.pdf .exe`、`решение №201-5_10вэ_001-24 к пив экран-сои-2.pdf .exe`、`тз на разработку.pdf .exe`、`исходящее письмо от 29.04.2024 n 10677-020-2024.pdf .exe`、`возврат средств реквизиты.pdf .exe`
  * **恶意家族与工具集**：自研载荷 PhantomDL、PhantomCore（经 Go 混淆器 Garble 处理）；开源/现成工具 Sliver C2（`LEGISLATIVE_COUSIN.exe`、`SOFT_KNITTING.exe`、`C:\Windows\system32\SrvLog.exe`）、LockBit（Windows 版，含 `lockbitlite.exe`、`lockbithard.exe`、`OneDrive.exe`、`VLC.exe`、`lb3.exe`、`lock.exe`、`phdays.exe`、`l.exe`）、Babuk（ESXi 64 位版，加密后缀 `*.babyk`）、rsockstun、ngrok、XenAllPasswordPro、Mimikatz、p0wny-shell（`2000×2000.php`）、Sherlock（`sherlock.ps1`）、Meterpreter（`reverse.exe`）、nssm（`servicedll.exe`）、`sysm.elf`
  * **伪装路径与持久化名称**：注册表与计划任务伪装名 `MicrosoftUpdateCore` / `MicrosoftUpdateCoree`；落盘路径 `$appdata\Microsoft\Windows\srvhostt.exe`、`$appdata\Microsoft\Windows\srvhost.exe`、`c:\Users\<user>\AppData\Local\microsoft\windows\srvhosts.exe`、`c:\windows\srvhost.exe`、`c:\ProgramData\OneDrive.exe`、`C:\ProgramData\resolver.exe`
  * **C2 基础设施**：`91.219.151[.]47:80`、`45.11.27[.]232`、`5.252.178[.]92`、`5.252.176[.]47`、`5.252.176[.]77`（`8888`/`45098` 端口）、`188.127.237[.]46`、`45.87.246[.]169`、`45.87.245[.]30`、`185.80.91[.]107`、`188.127.227[.]201`、`194.87.210[.]134`、`94.131.113[.]79`、`45.156.21[.]178`
  * **SHA-256 哈希**：
    * `201F8DD57BCE6FD70A0E1242B07A17F489C5F873278475AF2EAF82A751C24FA8`、`9F5B780C3BD739920716397547A8C0E152F51976229836E7442CF7F83ACFDC69`、`08DC76D561BA2F707DA534C455495A13B52F65427636C771D445DE9B10293470`、`6A889F52AF3D94E3F340AFE63615AF4176AB9B0B248490274B10F96BA4EDB263`、`33786D781D9C492E17C56DC5FAE5350B94E9722830D697C3CBD74098EA891E5A`、`5D924A9AB2774120C4D45A386272287997FD7E6708BE47FB93A4CAD271F32A03`、`9B005340E716C6812A12396BCD4624B8CFB06835F88479FA6CFDE6861015C9E0`、`5A3C5C165D0070304FE2D2A5371F5F6FDD1B5C964EA4F9D41A672382991499C9`、`DC3E4A549E3B95614DEE580F73A63D75272D0FBA8CA1AD6E93D99E44B9F95CAA`、`053BA35452EE2EA5DCA9DF9E337A3F307374462077A731E53E6CC62EB82517BD`、`2F9B3C29ABD674ED8C3411268C35E96B4F5A30FABE1AE2E8765A82291DB8F921`、`015A6855E016E07EE1525BFB6510050443AD5482039143F4986C0E2AB8638343`、`9D056138CFB8FF80B0AA53F187D5A576705BD7954D36066EBBBF34A44326C546`、`22898920DF011F48F81E27546FECE06A4D84BCE9CDE9F8099AA6A067513191F3`、`2F1EE997A75F17303ACC1D5A796C26F939EB63871271F0AD9761CDBD592E7569`、`AF5A650BF2B3A211C39DCDCAB5F6A5E0F3AF72E25252E6C0A66595F4B4377F0F`、`9E9FABBA5790D4843D2E5B027BA7AF148B9F6E7FCDE3FB6BDDC661DBA9CCB836`、`B8447EF3F429DAE0AC69C38C18E8BDBFD82170E396200579B6B0EFF4C8B9A984`、`92804FAAAB2175DC501D73E814663058C78C0A042675A8937266357BCFB96C50`、`664B68F2D9F553CC1ACFB370BCFA2CCF5DE78A11697365CF8646704646E89A38`、`311EDF744C2E90D7BFC550C893478F43D1D7977694D5DCECF219795F3EB99B86`、`4C218953296131D0A8E67D70AEEA8FA5AE04FD52F43F8F917145F2EE19F30271`、`2D3DB0FF10EDD28EE75B7CF39FCF42E9DD51A6867EB5962E8DC1A51D6A5BAC50`、`DC47D49D63737D12D92FBC74907CD3277739C6C4F00AAA7C7EB561E7342ED65E`、`EDA18761F3F6822C13CD7BEAE5AF2ED77A9B4F1DC7A71DF6AB715E7949B8C78B`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（投递商务公文主题钓鱼压缩包）

* **行为序列与强迫交互**：
  1. Head Mare 通过多轮定向钓鱼邮件向俄罗斯和白俄罗斯的政府机关、交通、能源、制造与娱乐企业员工发送特制 RAR 压缩包附件。
  2. 同一套底层恶意样本会被打包进不同主题的诱饵压缩包中，附件名称均模仿日常财务结算、采购合同、行政发文与开发技术规范等高频办公文件。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼压缩包内伪装文档文件名原话】**
> * `"Счет-Фактура.pdf .exe"`（增值税发票.pdf .exe）
> * `"договор_ №367кх_от_29.04.2024_и_доп_соглашение_ртсс 022_контракт.pdf .exe"`（第 367кх 号合同及补充协议.pdf .exe）
> * `"решение №201-5_10вэ_001-24 к пив экран-сои-2.pdf .exe"`（第 201-5_10вэ_001-24 号决议文件.pdf .exe）
> * `"тз на разработку.pdf .exe"`（开发技术规范书.pdf .exe）
> * `"исходящее письмо от 29.04.2024 n 10677-020-2024.pdf .exe"`（2024 年 4 月 29 日第 10677-020-2024 号发文.pdf .exe）
> * `"возврат средств реквизиты.pdf .exe"`（退款银行账户信息.pdf .exe）

#### 阶段 2：诱导打开与归档漏洞触发（双击预览文件执行载荷）

* **行为序列与强迫交互**：
  1. 受害员工收到邮件后下载并打开 RAR 压缩包，在 WinRAR 窗口中看到看似正常的商务 PDF 文档与同名文件夹，或者看到以大量空白字符隔离 `.pdf` 与 `.exe` 的双扩展名文件条目。
  2. 当员工在归档软件预览界面双击看似无害的商务文档试图查阅内容时，触发 WinRAR 漏洞 CVE-2023-38831，使归档软件转而执行同名目录下的恶意可执行载荷 PhantomDL 或 PhantomCore。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除上述压缩包文件名以外的额外邮件正文或弹窗话术。

#### 阶段 3：端内驻留、伪装潜伏与内网横向探测

* **行为序列与强迫交互**：
  1. PhantomDL / PhantomCore 启动后立即探测受害主机所属域环境（PhantomDL 通过命令行查询 `%USERDOMAIN%`，PhantomCore 调用 `NetGetJoinInformation` API），并回连 C2 服务器（如 `91.219.151[.]47:80`、`45.11.27[.]232`、`5.252.178[.]92`）。
  2. 样本将自身落盘至用户应用数据目录或系统相似路径（如 `srvhost.exe`、`srvhostt.exe`、`srvhosts.exe`），并注册名为 `MicrosoftUpdateCore` / `MicrosoftUpdateCoree` 的自启动注册表项或以 `SYSTEM` 权限于用户登录时触发的计划任务，伪装成微软系统更新组件长期驻留。
  3. 攻击者随后投递开源 Sliver C2 植入体、`rsockstun` 反向 SOCKS5 隧道及 `ngrok` 打通内网隔离网段，并运行 `Mimikatz` 与 `XenAllPasswordPro` 从内存与注册表配置单元批量提取凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的端内界面文案。

#### 阶段 4：窃密公开与双平台勒索加密收割

* **行为序列与强迫交互**：
  1. 攻击者在窃取内网敏感文档后，对 Windows 主机部署基于 2022 年泄露构建器生成的 LockBit 勒索软件（常伪装为 `OneDrive.exe`、`VLC.exe` 置于 `C:\ProgramData\`，并依次运行 `lockbitlite.exe` 与 `lockbithard.exe` 两轮加密：先浅层加密，再开启文件名加密与空闲空间擦除进行二次深度加密）。
  2. 对 Linux/ESXi 虚拟化宿主机，攻击者部署 64 位 Babuk 勒索载荷，枚举并终止运行中的虚拟机后加密 `.vmdk`、`.vmem`、`.vswp`、`.vmsn`、`.bak`、`.vhdx` 磁盘与快照文件（追加 `*.babyk` 扩展名），同时释放勒索信。
  3. 不同于纯粹追求破坏的黑客行动主义团伙，Head Mare 既在受害者系统留下勒索赎金要求，又在社交平台 X 公开曝光部分受害机构名称、被盗内部文件以及桌面与管理控制台截图。
* **真实诱骗原话 / 界面文案**：

> **【Babuk 勒索信附带联络原话】**
> * `"Message us for decryption ^_^."`（联系我们以获取解密 ^_^。）

---

### 真实样本静态逆向与代码对抗特征

* **归档双扩展名与漏洞利用机制**：
  * 初始载体利用 WinRAR CVE-2023-38831，在归档内将恶意可执行文件置于与合法诱饵文档同名的目录结构中，并结合 `.pdf .exe` 双扩展名与名称填充降低人工辨识度。
* **Go 语言混淆与合法系统组件拟态**：
  * 全部发现的 PhantomDL 与 PhantomCore 样本均经过 Go 开源混淆器 Garble 处理；Sliver 植入体亦使用默认 HTTP 模板生成并经 Garble 加壳混淆。
  * 落地文件广泛采用系统进程与常用软件拟态命名，包括仿冒 `svchost.exe`（`srvhost.exe`、`srvhostt.exe`、`srvhosts.exe`、`SrvLog.exe`）及 `OneDrive.exe`、`VLC.exe`，并将持久化任务与注册表值命名为 `MicrosoftUpdateCore` / `MicrosoftUpdateCoree`。
* **通道复用与勒索变体配置差异**：
  * `rsockstun` 模块封装了代理认证（含 NTLM 支持）、SSL 握手、口令校验与 Yamux 多路复用流转发逻辑（`ConnectViaProxy`、`ConnectForSocks`、`listenForSocks`、`listenForClients`），用于在无公网直连条件下建立内网枢轴隧道。
  * Windows 端组合投递 `LockbitLite` 与 `LockbitHard` 两种配置变体：前者保留系统白名单目录（`$recycle.bin`、`windows` 等）且不加密文件名与空闲空间，后者清空目录白名单并启用文件名加密与空闲空间擦除。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Head Mare hacktivists: attacks on companies in Russia and Belarus | Kaspersky Securelist](https://securelist.com/head-mare-hacktivists/113555)
