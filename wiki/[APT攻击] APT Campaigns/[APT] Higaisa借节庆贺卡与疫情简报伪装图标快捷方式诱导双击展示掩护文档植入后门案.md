# [APT] Higaisa借节庆贺卡与疫情简报伪装图标快捷方式诱导双击展示掩护文档植入后门案

* **攻击类型**：定向鱼叉式网络钓鱼（Spear Phishing）· 伪装浏览器/PDF 图标的恶意 `.lnk` 快捷方式执行链 + 前台掩护文档/网页展示与 FakeTLS 定制后门植入
* **活跃时间与地区**：2020 年 3 月至 6 月（Zscaler 于 2020 年 5 月 12 日及 5 月 30 日捕获多批在野 `.lnk` 样本并追溯 2020 年 3 月疫情主题活动）· 东亚（主要针对中文背景及涉朝韩关联用户群体）· 原文披露归因特征：4 个核心 `.lnk` 样本保留了完全一致的创建者 SID（`S-1-5-21-1624688396-48173410-756317185-1001`）
* **涉事软件与样本**：
  * **伪装归档与 `.lnk` 快捷方式文件名**：
    * RAR 归档：`Project link and New copyright policy.rar`（MD5：`2ffb817ff7ddcfa216da31f50e199df1`；SHA-256：`c3a45aaf6ba9f2a53d26a96406b6c34a56f364abe1dd54d55461b9cc5b9d9a04`）、`CV_Colliers.rar`（SHA-256：`df999d24bde96decdbb65287ca0986db98f73b4ed477e18c3ef100064bceba6d`）
    * 恶意 `.lnk` 文件：`Conversations - iOS - Swipe Icons - Zeplin.lnk`（MD5：`45278d4ad4e0f4a891ec99283df153c3`；SHA-256：`c0a0266f6df7f1235aeb4aad554e505320560967248c9c5cce7409fc77b56bd5`）、`Tokbox icon - Odds and Ends - iOS - Zeplin.lnk`（MD5：`c657e04141252e39b9fa75489f6320f5`；SHA-256：`1074654a3f3df73f6e0fd0ad81597c662b75c273c92dc75c5a6bea81f093ef81`）、`Curriculum Vitae_WANG LEI_Hong Kong Polytechnic University.pdf.lnk`（MD5：`4a4a223893c67b9d34392670002d58d7`；SHA-256：`50d081e526beeb61dc6180f809d6230e7cc56d9a2562dd0f7e01f7c6e73388d9`、`dcd2531aa89a99f009a740eab43d2aa2b8c1ed7c8d7e755405039f3a235e23a6`）、`International English Language Testing System certificate.pdf.lnk`（SHA-256：`c613487a5fc65b3b4ca855980e33dd327b3f37a61ce0809518ba98b454ebf68b`）、`20200308-sitrep-48-covid-19.pdf.lnk`；其余同源 `.lnk` MD5：`21a51a834372ab11fba72fb865d6830e`、`aa67b7141327c0fad9881597c76282c0`、`997ab0b59d865c4bd63cc55b5e9c8b48`
  * **掩护文档与快捷方式目标**：`Zeplin Copyright Policy.pdf`、`Curriculum Vitae_WANG LEI_Hong Kong Polytechnic University.pdf`（MD5：`4dcd2e0287e0292a1ad71cbfdf99726e`）、`International English Language Testing System certificate.pdf`（MD5：`28bfed8776c0787e9da3a2004c12b09a`）、`https://app.zeplin.io/project/5b5741802f3131c3a63057a4/screen/5b589f697e44cee37e0e61df`
  * **中间组件与载荷**：`34fDFkfSD32.js`（MD5：`a140420e12b68c872fe687967ac5ddbe`）/ `34fDFkfSD38.js`、`svchast.exe`（MD5：`a29408dbedf1e5071993dca4a9266f5c`）/ `officeupdate.exe`、`3t54dE3r.tmp` / `66DF3DFG.tmp`（Shellcode 与定制 FakeTLS 后门）；计划任务名 `Driver Bootser Update`
  * **C2 基础设施**：外传 `ipconfig` 信息域名 `sixindent[.]epizy[.]com/inter.php`、`goodhk[.]azurewebsites[.]net/inter.php`、`zeplin[.]atwebpages[.]com/inter.php`；Shellcode 后门 C2 `45.76.6[.]149`、`www.comcleanner[.]info`（请求路径 `/msdn.cpp`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（投递研发协作、求职简历与疫情简报压缩包）

* **行为序列与强迫交互**：
  1. 攻击者通过鱼叉式钓鱼邮件向目标投递 RAR 压缩包附件（如 `Project link and New copyright policy.rar` 与 `CV_Colliers.rar`），主题贴合研发设计协作（Zeplin 项目原型与版权政策）、高校学生求职简历及雅思成绩单（针对中文背景人员），以及新冠疫情每日态势简报（`20200308-sitrep-48-covid-19.pdf.lnk`）。
  2. 以 2020 年 5 月 12 日捕获的 Zeplin 主题压缩包为例，解压目录中包含一份正常的版权政策文档 `Zeplin Copyright Policy.pdf` 以及子目录 `All tort's projects - Web lnks`，内含两个伪装为网页项目入口的 `.lnk` 快捷方式。
* **真实诱骗原话 / 界面文案**：

> **【归档目录与伪装快捷方式文件名原话】**
> * 归档名称：`"Project link and New copyright policy.rar"`（项目链接与新版版权政策.rar）、`"CV_Colliers.rar"`（简历_Colliers.rar）
> * 掩护/快捷方式名称：`"Zeplin Copyright Policy.pdf"`（Zeplin 版权政策.pdf）、`"Conversations - iOS - Swipe Icons - Zeplin.lnk"`、`"Tokbox icon - Odds and Ends - iOS - Zeplin.lnk"`、`"Curriculum Vitae_WANG LEI_Hong Kong Polytechnic University.pdf.lnk"`（香港理工大学王雷个人简历.pdf.lnk）、`"International English Language Testing System certificate.pdf.lnk"`（雅思成绩单证书.pdf.lnk）、`"20200308-sitrep-48-covid-19.pdf.lnk"`（20200308 第 48 期 COVID-19 疫情态势报告.pdf.lnk）

#### 阶段 2：图标伪装与诱导双击（冒充浏览器或 PDF 阅读器图标）

* **行为序列与强迫交互**：
  1. 攻击者篡改 `.lnk` 快捷方式的 `IconFileName` 属性，将其图标指向系统内置应用路径（如 `C:\Program Files (x86)\Google\Chrome\Application\chrome.exe`），或采用 `.pdf.lnk` 双扩展名并配以 PDF 文档图标，在资源管理器中完全隐去快捷方式的真实脚本属性。
  2. 受害者在文件管理器或 WinRAR 预览窗口中看到带有 Chrome 或 PDF 图标的项目链接、学生简历或疫情简报时，双击打开以查看内容。
* **真实诱骗原话 / 界面文案**：

> **【快捷方式图标伪装配置属性】**
> * `"IconFileName - C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"`（快捷方式图标文件路径指向本地 Chrome 浏览器可执行程序）

#### 阶段 3：前台掩护内容展示与后台静默解包（`certutil` / `expand` 链式释放）

* **行为序列与强迫交互**：
  1. 受害者双击 `.lnk` 后，恶意命令行立即在前台释放并打开正常的掩护内容，以消除用户疑虑：Zeplin 主题样本释放 `.url` 快捷方式并调用 Chrome 打开真实的 `app.zeplin.io` 项目登录页；简历与雅思主题样本则释放真实的香港理工大学学生简历 PDF 或雅思成绩单 PDF，并调用系统默认 PDF 阅读器展示。
  2. 与此同时，`.lnk` 命令行在后台将自身复制为临时文件，搜索并借用系统自带 `certutil.exe`（复制重命名为 `%temp%\gosia.exe`）定位内部标记 `"TVNDRgA"` 后的 Base64 编码数据块，解码还原为 CAB 压缩包，再调用 `expand.exe` 解压出 Shellcode 载荷（`3t54dE3r.tmp`）、JavaScript 控制脚本（`34fDFkfSD32.js`）以及伪装成系统服务进程名的加载器 `svchast.exe`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述的掩护界面交互机制】**
> * 受害者点击 `.lnk` 后，前台浏览器自动跳转至 `https://app.zeplin.io/project/5b5741802f3131c3a63057a4/screen/5b589f697e44cee37e0e61df`（未登录时呈现 Zeplin 正常登录页），或直接弹出香港理工大学学生简历与雅思成绩单的真实 PDF 页面，借此掩盖后台命令行解压与脚本执行过程。

#### 阶段 4：持久化驻留、侦察外传与 FakeTLS 定制后门通信

* **行为序列与强迫交互**：
  1. `wscript.exe` 执行 `34fDFkfSD32.js` 脚本，采集本机网络配置（`ipconfig`）并通过 HTTP POST 上报至 `zeplin[.]atwebpages[.]com/inter.php` 等受控服务器。
  2. 脚本将 `svchast.exe` 复制为 `%AppData%\Microsoft\Windows\Start Menu\Programs\Startup\officeupdate.exe` 与 `C:\Users\Public\Downloads\officeupdate.exe`，并创建名为 `"Driver Bootser Update"` 的计划任务实现持久化。
  3. 加载器 `svchast.exe` 分配可执行内存加载 Shellcode，经过代码段防调试校验后解密 C2 地址，通过 `WinHTTP` 伪造初始请求并借助句柄复制与自定义 `FakeTLS` 协议与 `45.76.6[.]149` / `www.comcleanner[.]info` 建立加密信道等待进一步指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外交互话术（持久化任务名称 `"Driver Bootser Update"` 与程序名 `officeupdate.exe` / `svchast.exe` 用于在系统后台管理列表中冒充驱动与办公软件更新组件）。

---

### 真实样本静态逆向与代码对抗特征

* **元数据关联与符号特征**：
  * 多批次不同主题 `.lnk` 样本（`997ab0b59d865c4bd63cc55b5e9c8b48`、`c657e04141252e39b9fa75489f6320f5`、`4a4a223893c67b9d34392670002d58d7`、`45278d4ad4e0f4a891ec99283df153c3`）均残留相同创建端安全标识符 `S-1-5-21-1624688396-48173410-756317185-1001`。
* **多阶段解码与反调试保护**：
  * `.lnk` 利用 `findstr` 提取内嵌 `"TVNDRgA"` 标记后的 Base64 CAB 载荷，经重命名的 `certutil` 解码及 `expand` 展开，形成无额外外网二阶段下载的本地自包含释放链。
  * Shellcode 加载器（`svchast.exe`）通过申请 `PAGE_EXECUTE_READWRITE` 内存直接加载外部 `.tmp` 文件中的载荷；Shellcode 运行前对代码段前 `0xcb06` 字节执行基于 `ROR/ADD` 的 32 位哈希校验（解密前期望 `0x733C7595`，解密后期望 `0x6621A914`），一旦检测到 `0xCC` 软件断点篡改哈希即提前退出；字符串与 C2 配置使用 16 字节 XOR 密钥加密存储。
* **UUID 密钥派生、套接字复制与 FakeTLS 协议**：
  * 会话密钥初始化线程调用 `UUIDCreate()` 生成多组 UUID，结合 `ROR/ADD` 哈希校验、多重 MD5 摘要与 `CryptDeriveKey` 派生 128 位 AES 会话密钥，通过 `0x65`（客户端注册）/ `0x64`（服务端下发密钥）指令字交换密钥。
  * 网络通信模块结合了类似 ShadowMove 的句柄遍历与复制机制（调用 `NtQuerySystemInformation(0x40)` 与 `NtQueryObject` 筛选 `\Device\Afd` 类型套接字句柄并比对 `getpeername()` 目标地址后调用 `DuplicateHandle()`），并在所有交互报文前封装伪造的 TLS 应用数据头（`0x17 0x03 0x01` + 载荷长度），在初次建连时甚至先发出一包以时间戳为随机种子的伪造会话密钥报文后再发送真实密钥包，用以欺骗未做深度 SSL 校验的网络检测设备。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New LNK attack tied to Higaisa APT discovered - Malwarebytes Labs](https://www.threatdown.com/blog/higaisa)
  * [The Return of the Higaisa APT - Zscaler ThreatLabZ](https://www.zscaler.com/blogs/security-research/return-higaisa-apt)
