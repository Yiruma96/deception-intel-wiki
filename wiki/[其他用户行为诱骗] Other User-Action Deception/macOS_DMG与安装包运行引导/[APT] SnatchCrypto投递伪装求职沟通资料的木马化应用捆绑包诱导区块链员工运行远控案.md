# [APT] SnatchCrypto投递伪装求职沟通资料的木马化应用捆绑包诱导区块链员工运行远控案

* **攻击类型**：APT 定向社工钓鱼与多平台供应链/木马化应用捆绑包攻击（LinkedIn 伪装招聘私信投递 RAR/CHM、邮件 OneNote/VHD 诱饵、macOS 木马化 `.app` 捆绑包执行 AppleScript、开源 Python/Node.js 模块投毒）
* **活跃时间与地区**：自 2019 年 6 月起持续活跃；2023 年 3 月（Node.js 投毒模块更新）至 2023 年 5 月底集中观测到多起新变种，2023 年 5 月 12 日与 7 月 19 日由 JPCERT/CC 连续披露 · 日本及全球加密货币交易所员工与跨平台（Windows、macOS、Linux）区块链研发人员
* **涉事软件与样本**：
  * **威胁组织别名**：`DangerousPassword`（又名 `CryptoMimic`、`SnatchCrypto`，macOS 载荷关联 `BlueNoroff` 的 `RustBucket` 及 `JokerSpy`、`PythonHTTPBackdoor`）
  * **诱饵载体与投毒文件**：
    * **LinkedIn 招聘链路**：`New Job Opportunities.rar`、`New Job Opportunities.chm`、`6b7DYqmvl0hidukkcLOF0hNahSHKe8fZMmj7OeDfrv0=.msi`、`scr34CC.ps1`、`[用户名]-a[5位随机数字]1.msi`（示例：`Administrator-a214051.msi`）
    * **邮件文档与磁盘镜像链路**：内嵌伪装 PDF 图标的 OneNote 文件（`.one`）、VHD 虚拟硬盘镜像（内含诱饵 PDF、启动 EXE 与恶意 DLL）
    * **macOS 应用捆绑包链路**：含 `main.scpt` AppleScript 的伪装 `.app` 应用包及所下载的带界面诱饵载荷（对应 `RustBucket`），以及二阶段 Mach-O 载荷 `JokerSpy`
    * **开发者环境投毒链路**：植入恶意代码的 Python `pyqrcode` 库 `builder.py`（Windows 侧触发 MSI 释放 `devobj.dll` 并利用系统 `rdpclip.exe` 实施 DLL 侧加载；macOS/Linux 侧释放 `log.tmp` -> `tmp.py` / `PythonHTTPBackdoor`）；植入恶意代码的 Node.js `express` 库文件 `NodeJs_Test\Realtime-ChatApp\node_modules\express\lib\router\route.js` 与同目录 `request.js`（下载执行 `server.js`）
  * **C2 基础设施**：
    * 2023 年 5 月披露：`www.thecloudnet.org`、`azure.protection-service.cloud`、`verify.azure-protect.online`、`docs.azure-protection.cloud`、`secure.azure-protection.cloud`、`web.j-ic.co`、`cloud.dnx.capital`、`104.200.137.32`、`one.microshare.cloud`、`www.capmarketreport.com`、`safe.doc-share.cloud`、`openaibt.com`、`cloud.espcapital.pro`、`autoprotect.com.de`
    * 2023 年 7 月披露：`app.developcore.org`、`pkginstall.net`、`www.git-hub.me`、`checkdevinc.com`
  * **SHA-256 样本哈希（JPCERT/CC 披露）**：
    * 2023 年 5 月批次：`bdd109cba8346548dd6fe5110180aa23eb9f5805c90733025344a5881c15c985`、`4867215129fead94a52e4b62ef6851b3170a0a8b66a87eadfc919f84257d25b8`、`f0b6d6981e06c7be2e45650e5f6d39570c1ee640ccb157ddfe42ee23ad4d1cdb`、`31908e42d8cb30f5bda71516de7c5c6a329c7dddcae77e19f64379d351177b90`、`782f24a4b8fa692489ddfdac5eb989f5852bbe0da05c2e27190047f77282b936`、`fc07a2468fafc762e106dd33fd0734a05118eb96d66fcc7ed358669e888d53ca`、`248867e775fda3c6c03c1daeb0e10d2ce5956cb1c164bbd980ff98fe2f97e38c`、`5816eb32cbaadfc3477c823293a8c49cdf690b443c8fa3c19f98399c143df2b3`、`5f4f006bfb9136c304e0aabf75575360120d022567180ce6b9c1835e209c541e`、`4fb31b9f5432fd09f1fa51a35e8de98fca6081d542827b855db4563be2e50e58`、`f14c5bad5219b1ed5166eb02f5ff08a890a181cef2af565f3fe7bcea9c870e22`、`826f2a2a25f7b7d42f54d18a99f6721f855ba903db7b125d7dea63d0e4e6df64`、`d6c3d0d2dedfa37cd1bebded60f303b21da860dcac49cfaa06e3172f0b1138ce`、`48bd1c5cf9ccc3d454ab80d7284abaf39028a228607d132bfa92ab2ceca47ca2`、`f0cf1829a93751d2f7e812545af079a4efebd755f1ee50a8d4537770f692eaaf`、`9472f5ecac1672186bc1275cc70f024c734d0e6926917ce22b2cb6b1765ce83e`、`ab31b0cb796b3ae001fb4d12d9cac8c98911e11322cb974bf8d2be9303259a5e`、`5ad84c75b4a8825a4ee49fcb2ab895f0a51c9877fc4e50595fa1917ae1daa748`、`8a7ba38d597e8230609df4153039d1bb898479d486e653a6d92d206dd4848c80`、`ba186a1a97d4f647dad39cb3ccae5466bb8d5463ceedf470428484416265ef5f`、`7e2b38decf1f826fbb792d762d9e6a29147e9ecb44eb2ad2c4dc08e7ee01a140`、`c56a97efd6d3470e14193ac9e194fa46d495e3dddc918219cca530b90f01d11e`、`9525f5081a5a7ab7d35cf2fb2d7524e0777e37fe3df62730e1e7de50506850f7`、`7981ebf35b5eff8be2f3849c8f3085b9cec10d9759ff4d3afd46990520de0407`、`38106b043ede31a66596299f17254d3f23cbe1f983674bf9ead5006e0f0bf880`、`741be5e53a5dc7cebaa63d6ff624c5eff1a0e1817ede1e7fc0473a28b1ed7a33`、`a131edf272f1df1c841a9c457a50011325b1e22e950d62c5e78d3060450e6b93`、`b63bca8d35653ce17b99b89f00fbee9b5cb6a70420b7dd0c3194038b9031e3e2`、`9f7a7717884519763f043c39c1cb2a9605da123c18b72e5bedcd5d587a54a0e8`、`a3f087c83453cde2bc845122c05ebeb60e8891e395b45823c192869ec1b72ea6`、`3a4aed5b9ad0827696a1bb5f3497a6a2aa26b453d27bfacbe3c8c47673aac98d`、`02acbedc105104541e67eec1ef845c7d68d624faa56e81713e3216ca66a7f3c7`、`1bc742f1aebbc12220cd6bf761509fd3a7aae2d5de88dce8d45fb5cf79ad8ccb`、`a2fd03354c2ec433d2eedc28e85c0fe5841b848d5fff1e6583e2d9e1a81b6ca3`、`049bfff97fbb2c5e53eeed6df36d2c93c7cca199d42c0247c784b39db90f173b`、`26e376fc80b090b2ee04e7d3104d308a150e58538580109a74f4ac49bf362423`、`60701bdae4b33de7c53e4a0708b7187f313730bd09c4c553847134f268160a73`、`a064e62cb168affa9dac8a4374b582bfa289e182f8a5e0b731c4ea9408d99ae3`、`a1a30091cf25740468cd1894d39fce07039f89f05eee90cf72aa085698eeeff6`、`d18cda8fc17f0c412b209dda24784cbe666fe79a708c9965cd18eef85439adb2`、`7935839ab987a47b9bacc2daf12e7af590259abcfdd473c81a7e540e58ed5760`、`eee5ee98f57ab2b30a3bf04b8fa9d7b90455ddf2d39c8c4e04958b77d9170411`、`d0072130eb4ee81ffba5b703a16c276b0c59b408cb8aa3915980f0f098f04984`
    * 2023 年 7 月开发者攻击批次：`118c1187c5b37ab9c4f9f39500d777c0a914c379d853439608157379dcb71772`、`35b4550050748c54faad1e5883c281f29c08e817cc193432e7b9b43124a7962a`、`575e852a1f24e84dacec9892042f2d2c1668bd836f9f5b03ed447f68caa7b612`、`e0891a1bfa5980171599dc5fe31d15be0a6c79cc08ab8dc9f09ceec7a029cbdf`、`2eea41eefdc11f9fb7607fc4ef90f76ef03b119eda8ee35ebff37b345f559e0e`、`474c8a5ba3614cca1c48f34df73bfad753a95a67998485696391499d9bdba430`、`1599f7365db421e4fe07a169309624e7e25d4f28cd1b101d340d54d66b6eb921`、`528ac7bdd56a6e7ff515c6e0936db66c987e731482845dcd64a96af0f42fc95a`、`56c6ab0083cf7edae7491e9c49b0cd9b4bb6b1fb61b5facf9ddb034ea69125f7`、`a7b0fa9c724e7837da97dc9c48ba76b22759e514afc305d43e87a69fa9089d4c`、`39bbc16028fd46bf4ddad49c21439504d3f6f42cccbd30945a2d2fdb4ce393a4`、`5fe1790667ee5085e73b054566d548eb4473c20cf962368dd53ba776e9642272`、`84bfc8c5bdba5b4eaa885af5e698382dd6baa0bf8da967c0716a0a6fce3e742a`、`67a0f25a20954a353021bbdfdd531f7cc99c305c25fb03079f7abbc60e8a8081`、`37850b6a422479e95e9fb856f3541a36cfd753070e2d10c7362f328231af5370`、`aa951c053baf011d08f3a60a10c1d09bbac32f332413db5b38b8737558a08dc1`、`6d3eff4e029db9d7b8dc076cfed5e2315fd54cb1ff9c6533954569f9e2397d4c`、`951039bf66cdf436c240ef206ef7356b1f6c8fffc6cbe55286ec2792bf7fe16c`、`d895075057e491b34b0f8c0392b44e43ade425d19eaaacea6ef8c5c9bd3487d8`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：职场社交平台接管与跨渠道社工接触

* **行为序列与强迫交互**：
  1. 攻击者通过邮件附件以及盗用（Compromised）的 LinkedIn 职场社交账号，定向接触日本及全球加密货币交易所业务员工与软件研发人员。
  2. 在 LinkedIn 私信中，被盗账号伪装成提供高薪岗位或招聘沟通的对接方，向受害者发送伪装为职位说明或项目资料的压缩包（如 `New Job Opportunities.rar`）。
  3. 在同步进行的邮件鱼叉攻击及开发者定向投毒中，攻击者分别投递内嵌恶意附件的 OneNote 笔记、可双击直接挂载的 Hyper-V 虚拟硬盘镜像（`.vhd`）、macOS 伪装应用捆绑包，以及面向研发测试环境投毒的 Python（`pyqrcode`）和 Node.js（`Realtime-ChatApp` / `express`）项目依赖代码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术与诱饵命名】**
> * 报告指出，联系目标的 LinkedIn 账号伪装成提供工作机会的招聘方（`"disguising themselves as those who offer jobs"`）发送恶意载荷。
> * 投递的职场诱饵文件名直接命名为 `"New Job Opportunities.rar"`（新工作机会）与 `"New Job Opportunities.chm"`（新工作机会说明）。

![阶段 1 实景（报告原图）：JPCERT/CC 绘制的 LinkedIn 伪装招聘投递 New Job Opportunities.rar 至 CHM 与多阶段 MSI 感染流程图](../../assets/report_screenshots/p1_perm/blogs-jpcert-or-jp-d3ec287047_0cfcd6e4.png)

#### 阶段 2：诱导解压、点击伪装文档图标或运行木马化应用包

* **行为序列与强迫交互**：
  1. **LinkedIn CHM 链路**：受害者解压 `New Job Opportunities.rar` 后双击打开其中的 Windows 帮助文档 `New Job Opportunities.chm`，触发内嵌脚本从外部下载并静默执行首个安装器 `6b7DYqmvl0hidukkcLOF0hNahSHKe8fZMmj7OeDfrv0=.msi`。
  2. **OneNote 与 VHD 链路**：受害者打开邮件中的 OneNote 文件后，页面显示一枚伪装成 PDF 文档的图标，诱导点击后释放并执行内嵌 MSI 与 DLL 载荷；或在双击挂载 VHD 虚拟磁盘镜像后，在混合放置诱饵 PDF 的目录中诱导运行关联的可执行启动文件（EXE）以加载恶意 DLL。
  3. **macOS 木马化应用捆绑包链路**：受害者在 macOS 上打开投递的应用捆绑包，其内部嵌入的 AppleScript 脚本 `main.scpt` 自动利用 `curl` 下载伪装应用并启动，界面随即弹出一个正常样式的阅读/展示窗口作为前台遮掩。
  4. **开发者测试项目链路**：开发者在不知情的情况下运行被篡改的 Python `pyqrcode` 库中 `builder.py`，或执行 Node.js 测试工程 `NodeJs_Test\Realtime-ChatApp` 中被篡改的 `express` 路由文件 `route.js`，在本地测试运行时无感触发恶意下载器。
* **真实诱骗原话 / 界面文案**：原文未披露 OneNote 页面、macOS 诱饵窗口及 LinkedIn 私信的具体文字内容。

#### 阶段 3：多阶段载荷落地、安全软件绕过与持久化驻留

* **行为序列与强迫交互**：
  1. **Windows 侧定时持久化与 DLL 侧加载**：`6b7DYqmvl0hidukkcLOF0hNahSHKe8fZMmj7OeDfrv0=.msi` 执行后释放 PowerShell 脚本 `scr34CC.ps1`，再由其拉取并运行第二阶段 MSI（按当前用户名命名为 `[用户名]-a[5位随机数字]1.msi`）。在开发者攻击变种中，MSI 释放恶意 `devobj.dll` 并拷贝 Windows 系统自带的剪贴板工具 `rdpclip.exe` 至目标目录执行，借 DLL 侧加载在内存中解密运行远控 PE 载荷，并通过任务计划程序注册每分钟一次的高频 C2 通信。
  2. **杀软探测与 EDR Hook 解除**：OneNote 与 VHD 载荷释放的 DLL 在通信前先检测设备上是否安装 Avast、Avira、Bitdefender、Kaspersky、Sophos、Trend Micro 或 Windows Defender；一旦检出，即解除 `NTDLL` 挂钩（Unhook）以绕过行为监控，调整 `curl` 请求参数（切换 `dl` 或 `da`），并改用向 `Explorer` 注入或 `Rundll32` 方式加载后续载荷。
  3. **macOS / Linux 分支落地**：macOS 伪装应用运行后对内置文件执行 XOR 解码还原隐藏 C2，下载并执行后续载荷；Python 投毒脚本 `builder.py` 在检测到 macOS 或 Linux 环境后，将内嵌 Base64 字符串解码落盘为 `log.tmp` 并作为 Python 脚本运行，进而每分钟回连一次，把服务端返回的 Base64 数据解码写为 `tmp.py`（对应 `PythonHTTPBackdoor`）或下发 `JokerSpy` Mach-O 载荷；Node.js 链路则由 `route.js` 末尾拉起同目录 `request.js`，每分钟将 C2 返回数据解码保存为 `server.js` 执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面文案（全部持久化与绕过动作均在后台完成）。

#### 阶段 4：主机环境测绘、Git 研发信息伪装交互与远程控制收割

* **行为序列与强迫交互**：
  1. 在 Windows 环境下，最终落地的载荷调用内嵌 JScript 模块采集主机关键信息——包括当前时间、用户名（`g_uname()`）、主机名、CPU 标识、操作系统版本与安装/启动时间（`g_os()`）、网卡与 MAC 地址（`g_mac()`）以及除 `svchost` 和系统进程外的全量运行进程命令行（`g_proc()`），并将汇总数据经 Base64 编码后通过 HTTP POST（`/test.msi`）外泄至 C2。
  2. 在面向开发者的 macOS、Linux 与 Windows 跨平台载荷中，`log.tmp`、`PythonHTTPBackdoor` 与 `request.js` 生成随机用户 UID 与系统环境信息按分钟轮询 C2（部分请求字符串与文件名采用伪装 Git 操作的 ROT13 编码文本，借此混入研发人员日常 Git 网络流量），支持检索网络与进程信息（指令 `"501"`）、执行任意系统命令（指令 `"502"`）及在 Linux/macOS 上下载并执行新载荷（指令 `"503"`），从而实现对区块链员工与开发终端的长期远控与凭据/资产窥探。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：JPCERT/CC 披露的载荷 JScript 主机信息采集代码（含 MAC 地址、OS 详情、进程列表与用户名枚举函数）](../../assets/report_screenshots/p1_perm/blogs-jpcert-or-jp-d3ec287047_0038881a.png)

---

### 真实样本静态逆向与代码对抗特征

* **Windows 信息回传与杀软对抗特征**：
  * 采集逻辑以 JScript 编写，通过 WMI（`winmgmts:\\.\root\CIMV2`）查询 `Win32_NetworkAdapterConfiguration`、`Win32_OperatingSystem`、`Win32_Process` 与 `Win32_ComputerSystem`，数据经 Base64 编码后以 `User-Agent: Mozilla/4.0 (compatible; Win32; WinHttp.WinHttpRequest.5)` 与 `Accept-Language: ja-JP` 通过 `POST /test.msi` 回传。
  * OneNote/VHD 载荷具备 7 款主流安全软件检测列表与 `NTDLL` 脱钩能力；开发者分支使用 `VMProtect` 加壳保护 `devobj.dll`，并在执行期间按字符串动态解析 Windows API 及插入大量无效函数干扰静态分析，同时利用合法 `rdpclip.exe` 实施 DLL 侧加载与内存 PE 加载。
* **macOS 捆绑包与跨平台脚本伪装特征**：
  * macOS 应用捆绑包在 `main.scpt` 中通过 `curl` 拉取伪装应用，执行后展现诱饵界面并通过 XOR 解码读取内置配置以请求 C2 载荷（与 Jamf 披露的 `BlueNoroff` `RustBucket` 及 Elastic/SentinelOne 披露的 `JokerSpy` 相关联）。
  * Python 投毒模块 `pyqrcode/builder.py` 对 Windows 分支使用 ROT13 混淆 C2 与字符串，对 macOS/Linux 分支嵌入 Base64 编码脚本（落盘 `log.tmp` 与 `tmp.py`）；`PythonHTTPBackdoor` 与 `log.tmp` 均采用 ROT13 编码的 Git 风格字符串伪装 C2 通信；Node.js 早期样本（最后更新于 2023 年 3 月 3 日）在 `express/lib/router/route.js` 末尾追加执行同目录 `request.js` 并落盘 `server.js`，未做 ROT13/Base64 字符串混淆但同样带有大量 Git 相关通信标识。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Attack Trends Related to DangerousPassword - JPCERT/CC Eyes](https://blogs.jpcert.or.jp/en/2023/05/dangerouspassword.html)
  * [DangerousPassword attacks targeting developers' Windows, macOS, and Linux environments - JPCERT/CC](https://blogs.jpcert.or.jp/en/2023/07/dangerouspassword_dev.html)
