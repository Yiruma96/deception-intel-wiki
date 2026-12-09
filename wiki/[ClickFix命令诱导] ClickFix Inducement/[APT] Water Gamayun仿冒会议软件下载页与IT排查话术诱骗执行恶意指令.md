# [APT] Water Gamayun仿冒会议软件下载页与IT排查话术诱骗执行恶意指令

* **攻击类型**：国家级/高隐蔽威胁团伙社会工程与载荷投递 · 仿冒办公与视频会议软件下载站、PPI 推广分发、签名安装包与 MSC EvilTwin（CVE-2025-26633）漏洞利用
* **活跃时间与地区**：2024 年 7 月起活跃（假 WinRAR 站曝光），2024 年 11 月至 2025 年 3 月高强度演进 · 全球范围（重点波及加密货币持有者、企业内网主机及 VPN 用户） · 定量指标：Trend Micro 与 Outpost24 两份报告累计披露 **40** 余条核心样本哈希与网络 IOC，覆盖 **8** 款以上高仿知名办公/会议/开发软件、**3** 个定制 PowerShell 窃密变体（Variant B/C 单体体积达 `28.49 MB` / `28.50 MB`）及 **12** 条关联 LabInstalls 分发 URL。
* **涉事软件与样本**：
  * **归因团伙**：**Water Gamayun**（又名 **EncryptHub**、**LARVA-208**，疑似俄语背景威胁行为体；早期 GitHub 仓库账号 `sap3r-encrypthub`）
  * **伪装软件与钓鱼域名**：WinRAR 7.01（`www[.]win-rar[.]co`）、Google Meet（`meets-gooie[.]com`、`google-meets.exe`）、VooV Meeting（`VooV Meeting.msi`）、DingTalk（`DingTalk_v7.6.38.122510801.msi`）、QQ Talk / QQ Installer（`QQTalk.msi`）、WeChat、Microsoft Visual Studio 2022、Palo Alto GlobalProtect（`paloaltonworks[.]com`、`global-protect[.]net`、`global-protect[.]us`）、伪造校验程序 `reCAPCHA.exe`、`buzztalk_weaponised.exe`、`connect.exe`，以及其他仿冒域 `concur.net[.]co`、`353827-coinbase[.]com`、`alphabit[.]vc`
  * **滥用代码签名证书**：`HOA SEN HA NAM ONE MEMBER LIMITED LIABILITIES COMPANY`（GlobalSign EV 签名，已吊销，指纹 `A0CA753F0845B420E3F25E200B81D9936E731875`，2024-11-25 至 2025-01-01 生成样本）与 `Encrypthub LLC`（指纹 `32AA32BAA3AF74C1710764FCA0E5214ABBEEC455`，2025-02-04 起启用）
  * **恶意家族与组件**：定制窃密器 **EncryptHub Stealer（Variant A/B/C，魔改自 Kematian-Stealer）**、后门 **SilentPrism**（`worker.ps1`）与 **DarkWisp**（`Encrypt.ps1`）、**MSC EvilTwin Loader**（`runner.ps1` / `miner.ps1`）、Rhadamanthys（`ram.exe`）、StealC（`stealc.exe`）、Lumma Stealer、Amadey、AnyDesk 及自研商业化面板 **EncryptRAT**（`Handler.py`）
  * **C2 与分发基础设施**：`encrypthub[.]org/net/us`、`82[.]115[.]223[.]182`（TCP `:8080` 与 HTTPS `:8081`）、`malwarehunterteam[.]net`（`:8081`，与同名独立安全研究团队无关）、Rhadamanthys C2 `85.234.100[.]177`、第三方 PPI 服务 **LabInstalls**（`@labInstalls_bot`，关联节点 `31.41.244[.]11`、`185.215.113[.]39`、`185.215.113[.]97`）
  * **代表性 SHA-256**：`DingTalk_v7.6.38.122510801.msi` `cbb84155467087c4da2ec411463e4af379582bb742ce7009156756482868859c`、`QQTalk.msi` `725df91a9db2e077203d78b8bef95b8cf093e7d0ee2e7a4f55a30fe200c3bf8f`、`VooV Meeting.msi` `db3fe436f4eeb9c20dc206af3dfdff8454460ad80ef4bab03291528e3e0754ad`、`google-meets.exe` `f687fe9966f7a2cb6fdc344d62786958edc4a9d9b8389a0e2fea9907f90cfde2`、`reCAPCHA.exe` `4af6e5a266577ccc2dca9fcbe2f56a9673947f6f3b5b9d1d7eb740613fce80d4`、`worker.ps1` `983506186590f7118cb507d29f12f163afb536a03e6d0f4fb441df8afe49ede1`、`runner.ps1` `f381a3877028f29ec7865b505b5c85ce77d4947d387d3f30071159fa991f009a` / `1bce694f9f811982eb01d381a69cdd56c3fa81d113e41b5acb902ec66ec942b1`、`Encrypt.ps1` `d150d8d8bfa651c0e08a10323ecb0bccf346a35bd1bad19f89a5338acd8a88b3`、`payload.ps1` `49a552d3adbcad9f5ac70151b48a4edc2ae1d4094a1ea9d944785cee8b4319d7` / `90b7b711f56f00a1fa08a7a29f2cd8602b8aa1a0d78986dbfc9f64e38ac6cecd`、`ram.exe` `bad43a1c8ba1dacf3daf82bc30a0673f9bc2675ea6cdedd34624ffc933b959f4`、`Handler.py` `724aa4d5e3fb96be0a4a01a74324e7123d3281d7e3dce0f79ae717c5a7383ef1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒热门办公与会议下载站并借助 PPI 渠道广泛触达

* **行为序列与强迫交互**：
  1. **高仿官网下载诱导**：2024 年 7 月起，Water Gamayun 首先架设仿冒 WinRAR 下载站点（`www[.]win-rar[.]co`），并将恶意模块托管于 GitHub 仓库 `sap3r-encrypthub/encrypthub`；随后于 2024 年底至 2025 年初批量克隆 **Palo Alto GlobalProtect**（`paloaltonworks[.]com`）、**Google Meet**（`meets-gooie[.]com`）、**VooV Meeting**、**DingTalk**、**QQ Talk**、**WeChat** 与 **Visual Studio 2022** 下载页，利用受害者对常见企业工具与会议客户端的固有信任降低戒备。
  2. **第三方按安装付费（PPI）扩张**：2025 年 1 月起，团伙在俄语地下论坛 XSS 雇佣 **LabInstalls**（通过 Telegram 机器人 `@labInstalls_bot` 自动化交易）大规模投递 `.exe` 与 `.ps1` 安装包，扩大目标覆盖面。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 WinRAR 7.01 下载页面可见文案（Trend Micro 图 1）】**
> * `"WinRAR 7.01"` / `"Buy WinRAR"` / `"Download WinRAR"`（英语：“WinRAR 7.01” / “购买 WinRAR” / “下载 WinRAR”）
>
> **【原文转述话术（Outpost24 报道）】**
> * 攻击者仿造 QQ Talk、WeChat、DingTalk、VooV Meeting、Google Meet 与 Palo Alto GlobalProtect 等知名软件官网与安装界面，利用用户对常用工具的既有信任促使其下载并运行木马化安装程序。

![阶段 1 实景（报告原图）：早期伪装 WinRAR 7.01 下载站与关联 GitHub 恶意仓库曝光界面](../assets/report_screenshots/p4_cf/www-trendmicro-com-4adab5e23c_e0ac258a.png)

#### 阶段 2：投递签名安装包、配置包与隐蔽 HTML 脚本载体

* **行为序列与强迫交互**：
  1. **代码签名安装包落盘**：受害者从山寨站点或分发渠道获取带有 EV 商业证书或自签证书的 `.msi`/`.exe` 文件（如 `VooV Meeting.msi`、`DingTalk_...msi`、`google-meets.exe`、`reCAPCHA.exe`）以及恶意 Windows 配置包（`.ppkg`），借助合法签名状态绕过部分自动化安全检测并诱导用户放行运行。
  2. **表面空白 HTML 暗藏执行链路**：部分投放环节向目标呈现看似空白的 HTML 页面，内部却隐藏着触发远程 PowerShell 脚本拉取的 JavaScript 代码，以实现 DarkWisp、StealC、Rhadamanthys 与 AnyDesk 的静默下发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（GitHub 仓库 `sap3r-encrypthub/encrypthub` 早期作为集中载荷分发后台）。

![阶段 2 实景（报告原图）：托管于 GitHub 的 sap3r-encrypthub/encrypthub 多模块载荷仓库结构](../assets/report_screenshots/p4_cf/www-trendmicro-com-4adab5e23c_bfc81854.png)

#### 阶段 3：MSI 内联执行、LOLBin 代理与 MSC EvilTwin 漏洞链触发

* **行为序列与强迫交互**：
  1. **MSI CustomAction 触发一阶段窃密脚本**：运行恶意 `.msi` 后，安装包利用内置自定义动作在不弹出异常提示的情况下拉起隐藏窗口的 PowerShell 下载器，从 `encrypthub[.]org/net/us` 或 `82[.]115[.]223[.]182` 拉取并内存执行 `worker.ps1` 或 `payload.ps1`；部分变体则改用合法 IntelliJ 启动器 `runnerw.exe`（伪装为 `invoker.exe`）代理执行 PowerShell 命令。
  2. **CVE-2025-26633（MSC EvilTwin）零日绕过与自清理**：2025 年 2 月演进链条中，一阶段窃密完成后继而拉取 `runner.ps1`，利用含尾随空格的仿冒系统目录释放诱饵及恶意 `WmiMgmt.msc` 控制台文件，通过 `mmc.exe` 触发对远端 HTML/PowerShell 载荷的加载；该远程脚本随即把 `TEMP` 路径加入 Windows Defender 排除列表、下载最终木马、延时 30 秒后终止 `mmc` 进程并彻底删除所建伪造目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程以后台静默进程与短暂拉起的合法系统控制台 `mmc.exe` 掩护）。

![阶段 3 实景（报告原图）：恶意 MSI 安装包 CustomAction 表借助 AI_DATA_SETTER 触发内嵌 PowerShell 脚本](../assets/report_screenshots/p4_cf/www-trendmicro-com-4adab5e23c_77b2f70d.png)

#### 阶段 4：全量窃密筛选、双通道持久化后门与商业化远控收割

* **行为序列与强迫交互**：
  1. **EncryptHub Stealer 多维度采集与目标分级**：**EncryptHub Stealer（Variant A/B/C）** 运行单实例互斥检查并解码内嵌 Go 版 Kematian Cookie 窃取器，遍历浏览器凭据/Cookie、剪贴板、Wi-Fi 密码、Windows 产品密钥、Telegram 与 PaloAltoGP VPN 会话、FTP/VNC 与密码管理器数据，并按金融/加密货币关键词（如 `2fa`、`binance`、`ledger`、`metamask`、`mnemonic` 等）及 16 类文档/密钥后缀打包压缩上传（Variant B 曾通过 Telegram 告警，Variant C 改用直连服务器 `malwarehunterteam[.]net:8081`）；攻击者端重点依据受害机加密货币持有状况、企业域环境及 VPN 软件筛选高价值日志。
  2. **多后门持久化与二次载荷投递**：按需驻留 **SilentPrism**（依据管理员或普通权限分别创建计划任务或注册表启动项）或 **DarkWisp**（通过 TCP `8080` 与 HTTPS `8081` 双通道维持心跳、接收 Base64 指令并汇报执行结果），并结合三阶段链路持续部署 **Rhadamanthys**、**StealC** 与 **AnyDesk**；同时通过多用户隔离设计升级 **EncryptRAT** 面板以筹备对外商业化输出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **签名安装器与白进程代理机制**：恶意 `.msi` 基于 **Advanced Installer** 打包，在 `CustomAction` 表中通过 Type 51 属性动作 `AI_DATA_SETTER`（`CustomActionData`）配合 `PowerShellScriptLauncher.dll` 的 `PowerShellScriptInline` 运行期拉取远端脚本；另配合合法的 JetBrains IntelliJ 包装进程 `runnerw.exe`（改名 `invoker.exe`）中转执行隐藏参数 PowerShell，借白名单二进制信任削弱进程行为告警。
* **CVE-2025-26633（MSC EvilTwin）双路径加载机制**：`runner.ps1` / `miner.ps1` 内嵌两段 Base64 编码 `.msc` 配置，分别写入 `C:\Windows \System32\WmiMgmt.msc` 与 `en-US` 子目录并动态注入 C2 URL，利用微软管理控制台（`mmc.exe`）路径解析差异通过视图对象方法 `ExecuteShellCommand` 与 ActiveX 控件加载远程脚本，完成后延迟清理伪造目录。
* **定制窃密与双通道服务端实现**：三代 **EncryptHub Stealer** 在开源 Kematian-Stealer 基础上移除 Discord 外传通道并增强系统指纹与分类统计接口；**SilentPrism** 采用 300–700ms 随机轮询、AES+Base64 通信及异步 `Start-Job` 并发执行；**DarkWisp** 与服务端 `Handler.py`（多线程 TCP `8080` + Flask HTTPS `8081` `/receive_result` 冗余回传）配合 `PING`/`INFO|`/`COMMAND|` 协议实现可靠控制，而因服务端启用目录浏览与 OPSEC 疏漏，其源码、BuildID 机制与受害者日志得以被安全研究人员还原。
* **原则性防御缓解**：及时部署针对 **CVE-2025-26633** 的系统补丁（2025 年 3 月更新），严格管控第三方下载站获取的会议及工具安装包与未审批 `.ppkg`/`.msi` 文件运行；在终端侧重点阻断安装程序自定义动作、`mmc.exe` 及第三方白工具（如 `runnerw.exe`）派生隐藏 PowerShell、添加杀软目录排除项以及异常外连 `8080`/`8081` 端口的控制流。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro: A Deep Dive into Water Gamayun's Arsenal and Infrastructure](https://www.trendmicro.com/en/research/25/c/deep-dive-into-water-gamayun.html)
  * [Outpost24: Unveiling EncryptHub: Analysis of a multi-stage malware campaign](https://outpost24.com/blog/unveiling-encrypthub-multi-stage-malware)
