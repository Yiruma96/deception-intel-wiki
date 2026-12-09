# [事件] 滥用Azure Blob与AWS S3及Cloudflare Pages合法云存储托管钓鱼登录页

* **攻击类型**：密码框诱导（Credential Phishing）与云存储基础设施滥用——利用 Azure Blob Storage 合法域名及 SSL 证书托管高仿 Microsoft 登录页、借助 AWS S3 存储桶作为初期跳转链路导向高仿 OneDrive / Google Drive 下载诱导页，并结合 Cloudflare 代理与人机过滤机制规避安全检测及投递后续载荷
* **活跃时间与地区**：2023 年（Microsoft 提及 MOVEit Transfer 关联 Blob 存储暴露事件）至 2025 年 10 月（Microsoft 安全博客披露针对 Azure Blob Storage 的攻击链，2025 年 6 月 30 日 Proofpoint 披露 TA829 与 UNK_GreenSec 滥用 AWS S3、OneDrive/Google Drive 仿冒页及 Cloudflare 过滤活动）；波及北美（UNK_GreenSec 重点目标）、乌克兰（TA829 间谍目标）及全球企业与云租户；UNK_GreenSec 于 2025 年 2 月前两周发起 4 轮活动，单轮投递规模从数百封至超过 2,000 封邮件（TA829 单轮通常不超过 300 封）
* **涉事软件与样本**：
  * **被滥用合法云服务与基础设施**：Azure Blob Storage（`*.blob.core.windows.net`、` $web` 静态网站容器、AzCopy、Azure Functions、Logic Apps）、AWS S3 存储桶（2025 年 6 月 UNK_GreenSec 邮件直链跳转源）、Cloudflare（流量过滤与 C2 反向代理）、Rebrandly / Unitag / Bitly 短链跳转、MediaFire / Temp.SH / IPFS（载荷托管）、Google Drive / OneDrive / Microsoft 登录页（页面视觉仿冒）
  * **关联威胁集群与恶意家族**：**TA829**（又名 RomCom、Void Rabisu、Storm-0978、CIGAR、Nebulous Mantis、Tropical Scorpius）及其工具链 **SlipScreen**（一层加载器）、**RustyClaw** / **MeltingClaw**（又名 DAMASCENED PEACOCK）、**DustyHammock**（`mmngr.dll`）、**ShadyHammock**（`loader_moder.dll`）、**SingleCamper**（又名 SnipBot，`message_module.dll`）与探测模块 `extra.dll`（伪装为 `DataFileSystemDiagnostic`）；**UNK_GreenSec** 及其工具链 **TransferLoader**、Metasploit 与 **Morpheus** 勒索软件（疑似 HellCat 勒索软件更新版本）
  * **代码签名证书伪装实体（SlipScreen）**：`GMC CONSTRUCTION AND TRADING COMPANY LIMITED`（SHA-1: `c8cbb1eaae2fd97fa811ece21655e2cb96510255`）、`TC SOYUZPLIT LLC`（SHA-1: `d8b04523d86270ce8bf8a834d7da22829f1a8d16`）、`APPRAISAL PHARMACEUTICALS (OPC) PRIVATE LIMITED`（SHA-1: `5238c4815c13f9d26ad6fa46aec6cc55671cb16e`）、`Guangzhou VW Science and Technology Ltd. Co`（SHA-1: `24bd135b92a95c0e7f9967f6372bbe4bc99d9f84`）、`FUTURICO LLC`（SHA-1: `cff9e5fee264dd58dbd6a3165322807248d3a1b2`）、`NEXTGENSOFTWARE COMPANY LIMITED`（SHA-1: `2b301191aa9e1d2c8e3eefd38b6eb1952b1fce88`）、`Common Brothers LTD`（SHA-1: `d890d4b40ce56f90b9ea168bf6d7bf5043a47319`）
  * **关键恶意域名（IOC 摘录）**：
    * TA829 仿冒云盘落地页：`1drv.eu[.]com`、`ms.share-onedr[.]com`、`datadrv1[.]com`、`onelivedrv[.]com`、`clouderive[.]com`、`cloud1dv[.]com`、`1dvstorage[.]com`；首跳域名：`1drv[.]site`、`1drv[.]zone`、`1drvms[.]space`、`1drw[.]live`、`gdrive-share[.]online`、`gworkspace[.]social` 等
    * TA829 C2 域名：`journalctl[.]website`、`drivedefend[.]com`、`consvcprivacy[.]com`、`opendnsapi[.]net`、`mngersrv[.]com`、`supportcausems[.]com`、`deliverycitylife[.]com`、`msvhost[.]com`、`lauradream[.]com`
    * UNK_GreenSec 落地页与 C2：`onedrivems[.]cloud`、`1drv[.]world`、`1drv[.]me`、`1drv[.]biz`；首跳域名：`1drive[.]bio`、`onedrivecloud[.]click`、`onedrivecloud[.]live` 等；TransferLoader C2：`temptransfer[.]live`、`cdngateway[.]us`
  * **关键样本 SHA-256 哈希**：
    * **MeltingClaw**：`1c6a5476d485d311be1e07c2e0d2ae322214caa5d4f84398d4169d499105b01a`、`fba9f2c351e898bfc61c8b1181020212ccb9e55041c4dd433ca2867dbf796469`
    * **ShadyHammock**：`3a234b49b834849689da477f77ca6363b40ee83e58213ee51b1ec248da90a543`、`e7917ff12114be5c79ca9bd0082eb628192c2ebfbee7aad2ae626ea208ee37cf`
    * **DustyHammock**：`6d5226cba687d99ce14eda8de290edd470e79436625618559c8db1458a53666c`、`7e51eb44cfd945f4a155707f773fae3207ebfb59d45ea866ba69bd9bc28dfc32`、`f5f2761278163a1a813356666cb305fe37806f5f633b2a5475997f10d24fb3d4`、`cd526475391c375e8e40f0146146672928db9bbf210acb41e0fd41381cd5eb9a`
    * **SingleCamper**：`54a94c7ec259104478b40fd0e6325d1f5364351e6ce1adfd79369d6438ed6ed9`、`8f3b065e6aa6bc220867cdcb1c250c69b2d46422c51f66f25091f6cab5d043de`、`7fc65b23e0a85f548e4268b77b66a3c9f3d08b9c1817c99bc1336d51d36e1ec6`、`07b9e353239c4c057115e8871adc3cfb42467998c6b737b28435ecc9405001c9`
    * **TransferLoader**：`00385cae3630694eb70e2b82d5baa6130c503126c17db3fc63376c7d28c04145`、`33971df8f5c34c3c79f64e2e28e300260499285bd37f77295ba88897728ace4b`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：云存储资源探测与合法域名托管初始化

* **行为序列与强迫交互**：
  1. **Azure Blob Storage 资源构建（Microsoft 披露）**：攻击者先通过 `site:*.blob.core.windows.net` 搜索引擎语法、Goblob / QuickAZ 枚举工具、PowerShell 字典爆破脚本或 LLM 生成的容器名称探测公开暴露的存储账户与敏感凭据（存储账户密钥、SAS 共享访问签名、Microsoft Entra ID 凭据）；随后利用配置缺陷或弱身份控制接管容器，在合法 `*.blob.core.windows.net` 或静态网站 `$web` 公开容器中托管高仿 Microsoft 官方登录页及恶意附件。由于页面直接携带微软官方云域名与合法 SSL 证书，受害者仅通过检查 SSL 证书与基础域名极难分辨真伪。
  2. **AWS S3 跳转与多级代理投递（Proofpoint 披露）**：在 2025 年 2 月至 6 月的活动中，TA829 与 UNK_GreenSec 租用受控 MikroTik 路由器上的 REM Proxy 节点（通常开放 51922 端口运行 SSH 服务），经免费邮箱（格式多为“名+姓+2至6位数字”）或被控邮箱群发纯文本诱饵邮件。2025 年 6 月的新型 UNK_GreenSec 活动中，邮件正文直接嵌入指向 **AWS S3 存储桶** 的合法云链接，围绕求职简历、骚扰投诉、安全事件或药品投诉等社会工程学主题诱导收件人点击（TA829 亦附加包含外链的 PDF 附件）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术与文件命名诱饵（Proofpoint 2025 披露）】**
> * 邮件主题围绕求职应聘（Job application / Resume）、职场投诉（Harassment / Job complaints）、安全事件通知（Security breaches）或药品投诉（Medication complaints）构造通用文本，为每个目标分配独立跳转链接；投递的伪装文件名通常包含当前日期及 `"Resume"`、`"Professional"`、`"2025"` 等求职关键词。

![阶段 1 实景（报告原图）：Microsoft 发布的滥用 Azure Blob Storage 攻击全链路视图，涵盖侦察探测、利用配置缺陷托管钓鱼页与载荷、凭据窃取、横向移动及数据外泄 12 个阶段](../../assets/report_screenshots/p2_cred/www-microsoft-com-60e39bb5ee_5c2d45a2.png)

#### 阶段 2：Cloudflare 流量过滤、多级重定向与高仿云盘/登录页呈现

* **行为序列与强迫交互**：
  1. **AWS S3 与短链多级跳转及人机过滤**：受害者点击邮件内 AWS S3 存储桶链接（或早期 Rebrandly / Unitag / Bitly 短链）后，首先被重定向至被入侵的 WordPress 站点或攻击者控制的虚假招聘域名，随后再跳转至高仿 **OneDrive** 或 **Google Drive** 风格的着陆页。
  2. **反分析门控**：UNK_GreenSec 在落地链中引入 **Cloudflare** 检测与服务端 PHP 过滤端点拦截自动化安全爬虫与沙箱（TA829 于 2025 年 3 月起亦跟进采用同款 Cloudflare 过滤策略，若同一链接已被访问过则返回静态启动页）。
  3. **Azure Blob 托管高仿登录页**：在 Microsoft 披露的 Blob Storage 钓鱼场景中，受害者打开 `*.blob.core.windows.net` 托管的钓鱼页后，面对完整复刻微软官方登录框的高仿身份认证界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段登录页与云盘下载页的逐字界面台词（页面整体仿冒 Microsoft Sign-in、OneDrive 与 Google Drive 官方下载/认证界面，下载按钮引导获取伪装为 PDF 文档的文件）。

#### 阶段 3：凭据提交窃取或诱导执行伪装 PDF 图标的签名加载器

* **行为序列与强迫交互**：
  1. **云端凭据窃取路线（Microsoft 披露）**：受害者在托管于 `*.blob.core.windows.net` 的高仿 Microsoft 登录页中输入账号密码后，凭据直接落入攻击者手中；若攻击者同时通过泄露代码库、Cloud Shell 隐藏 Blob 容器或 `listKeys` 管理 API 获取 Entra ID 刷新令牌、存储账户密钥或高权限 SAS 令牌，即可完全绕过基于身份的访问控制接管存储数据面。
  2. **高仿云盘下载执行路线（Proofpoint 披露）**：在 TA829 与 UNK_GreenSec 仿冒的 OneDrive / Google Drive 着陆页上，用户点击下载按钮后，页面通过 JavaScript 将请求导向 MediaFire、Temp.SH、被控域名或 IPFS 共享节点，下载带有盗用/无效代码签名证书且**使用 PDF 阅读器图标**的可执行加载器（SlipScreen 或 TransferLoader），诱骗用户误以为是待查阅的简历或文档而双击执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段进一步弹出对话文案。

#### 阶段 4：持久化驻留、横向移动与云端数据/勒索收割

* **行为序列与强迫交互**：
  1. **Azure Blob 持久化与数据外泄（Microsoft 披露）**：获得权限的攻击者通过修改 Entra RBAC 角色、签发长有效期高权限 SAS、将容器策略改为允许匿名读取、开启 SFTP 或利用软删除（Soft-delete）隐匿载荷实现持久化；随后篡改防火墙/VNet 规则、禁用诊断日志或 Defender for Storage 扫描（`T1562.011`），利用 AzCopy / Storage Explorer 或将敏感文件复制到始终公开的 `$web` 静态网站容器中进行大批量数据外泄，甚至通过 `DeleteBlob` / `DeleteContainer` 或覆盖写入实施破坏勒索。
  2. **端侧后门控制与勒索软件落地（Proofpoint 披露）**：SlipScreen 或 TransferLoader 在受害主机完成反沙箱校验并运行后，依次部署 MeltingClaw / ShadyHammock / SingleCamper 或 DustyHammock 后门，并经由 IPFS 下发 PuTTY `PLINK` 建立 SSH 隧道或部署 Metasploit；UNK_GreenSec 感染链最终投递 **Morpheus 勒索软件**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱骗话术（属后台持久化与勒索/外泄阶段）。

---

### 真实样本静态逆向与代码对抗特征

* **SlipScreen 反沙箱与多级注入机制（TA829）**：
  * 使用无效或盗用企业签名证书并伪装 PDF 阅读器图标，分别存在 Rust 与 C++ 变体，且每次活动均更新加壳加密器（Crypter）。
  * 在内存中解密并加载 Shellcode 前，先查询 Windows 注册表校验目标主机是否至少存在 **55 条最近打开文档记录**，借此规避自动化分析沙箱；通过后再执行下一阶段 C2 通信。
* **MeltingClaw / ShadyHammock / SingleCamper 链条与 COM 劫持（TA829）**：
  * 公共底层 Harness 采用统一 API 哈希算法、字符串解密例程与 WMI 查询，提取受害机 `ProcessorID` 与 `Serial Number` 拼接生成 16 字节主机哈希，既用于加密通信校验，也作为后续载荷解密密钥。
  * **RustyClaw / ShadyHammock COM 劫持持久化**：修改注册表并重启 `explorer.exe` 触发执行，已知劫持键包括：
    * `SOFTWARE\Classes\CLSID\{2155fee3-2419-4373-b102-6843707eb41f}\InprocServer32`
    * `SOFTWARE\Classes\CLSID\{30d49246-d217-465f-b00b-ac9ddd652eb7}\InprocServer32`
    * `SOFTWARE\Classes\CLSID\{f82b4ef1-93a9-4dde-8015-f7950a1a6e31}\InprocServer32`
  * **MeltingClaw 注册表分段存储机制**：向 C2 发送带 `"get_module_test_msg_module"` 与 16 字节主机哈希的 POST 请求获取加密载荷，去除填充并切片写入以下 4 个注册表路径：
    * `HKEY_CURRENT_USER\Control Panel\Cursors\BackupData\Binary`
    * `HKEY_CURRENT_USER\Control Panel\Colors\FontColor\Binary`
    * `HKEY_CURRENT_USER\Environment\Cache\Binary`
    * `HKEY_CURRENT_USER\Keyboard Layout\Preload\OldConfig\Binary`
  * 随后发送 `"get_module_test_load_module"` 请求拉取明文 ShadyHammock DLL（内部名称 `loader_moder.dll`）写入磁盘并通过 COM 劫持拉起，解密上述注册表中的 SingleCamper 后门（内部名称 `message_module.dll`）至内存执行，创建互斥体 `Global\srvmutex`；若连续 30 次 C2 响应长度小于 16 字节或请求失败，后门将自动清理痕迹并自删除。
  * **DustyHammock 探测插件**：内部名称 `mmngr.dll`，曾部署 Rust 编写的网络侦察插件 `extra.dll`（伪装为 `DataFileSystemDiagnostic`）封装执行 `ipconfig`、`systeminfo` 与 `tasklist`。
* **TransferLoader 静态混淆与反分析特征（UNK_GreenSec）**：
  * **栈字符串 XOR 解密**：运行时利用紧随字符串后的 8 字节密钥对栈字符串异或解密，还原预期文件名关键词、自定义 Base32 字母表、自定义 AES 密钥与加密区段名称。
  * **自身文件名强校验**：运行前检查自身文件名是否仍保留 `"Resume"` 或 `"Professional"` 以及 `"2025"` 字符串，一旦被安全分析工具或沙箱重命名则拒绝执行。
  * **64 位 DLL API 哈希动态解析**：不以明文保存 `LoadLibraryA`、`GetProcAddress` 等 API 名称，而是存储 64 位函数名哈希并在运行时遍历 `kernel32.dll` 等模块导出表比对解析（先校验前两个核心 API 成功后才继续解析其余接口）。
  * **自定义节区载荷解密**：定位 `.green`、`.secenc` 或 `.dbg` 等特定 PE 节区中的加密数据，先以自定义字母表进行 Base32 解码，再通过自定义 AES 算法解密下一阶段下载器或后门模块；C2 通信采用自定义 HTTP 头（如 `X-Custom-Header`、`User-Agent: Microsoft Edge/1.0`）及基于 TCP 的协议。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Threat Activity Targeting Azure Blob Storage](https://www.microsoft.com/en-us/security/blog/2025/10/20/inside-the-attack-chain-threat-activity-targeting-azure-blob-storage)
  * [Proofpoint: S3 Redirect & Phishing Infrastructure Analysis](https://www.proofpoint.com/us/blog/threat-insight/10-things-i-hate-about-attribution-romcom-vs-transferloader)
