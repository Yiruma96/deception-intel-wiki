# [APT] Earth Lusca（TAG-22）假新闻水坑弹窗与涉政专家压缩包诱骗

* **攻击类型**：水坑攻击（克隆新闻门户/劫持内部系统弹出虚假更新修复框）/ 鱼叉式网络钓鱼（盗用真实涉政专家文档封装恶意压缩包）/ 边界漏洞利用
* **活跃时间与地区**：2020 年起持续活跃（2021 年中旬起系统追踪；2023 年 12 月–2024 年 1 月台湾选举前夕发起涉政专题波次，档案修改时间为 2023-12-22 与 2024-01-11） · 全球多地（重点波及中国香港与台湾地区的政府机关、高校智库、媒体、科研机构、宗教与人权团体，兼及全球博彩与加密货币企业）
* **涉事软件与样本**：
  * **诱饵压缩包与快捷方式**：`China_s gray zone warfare against Taiwan.7z`（内含 `China’s gray zone warfare against Taiwan` 文件夹、两个 `.LNK` 快捷方式及仿冒 macOS 元数据目录 `__MACOS` 内的 `_params.cat.js`、`_params2.cat.js`）；`ppt-cih1w4.7z`（内含 `Sino-Africa_relations` 文件夹、`.LNK` 及 `__MACOS` 载荷）
  * **被滥用合法文件与劫持组件**：被盗用的真实涉政专家 Word/PowerPoint/PDF 诱饵文档；奇虎 360 签名程序 `360se.exe`（被重命名为 `pfexec.exe`）用于 DLL 搜索顺序劫持加载恶意 `chrome_elf.dll`；系统工具 `certutil.exe` 与 `expand.exe`
  * **恶意家族与工具**：`Cobalt Strike`（无阶段客户端，Watermark `100000000`；及 XOR 编码 Shellcode 加载器）、`Doraemon` 后门、`ShadowPad`、`Winnti`、`Acunetix` 扫描器及加密货币挖矿程序
  * **C2 与仿冒域名**：`upserver.updateservice[.]store`（`/common.html`、`/r-arrow`，域名 `updateservice[.]store` 注册于 2023-12-12）、`www.cybereason[.]xyz`（`/mobile-android`、`/RELEASE_NOTES`，仿冒安全厂商 Cybereason，注册于 2023-10-27）；早期设施涵盖租用 VPS 集群与被攻陷的旧版 Oracle GlassFish 服务器

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：水坑仿冒、系统劫持与热点压缩包投递

* **行为序列与强迫交互**：
  1. **水坑与内部系统挂马（2021 年起）**：Earth Lusca 克隆合法新闻/组织网站构建仿冒站点，或直接攻陷目标机构对外站点与内部 HR 系统并注入恶意 JavaScript 脚本，随后将钓鱼链接定向发送给目标访客。
  2. **媒体与涉政专题鱼叉投递（2021–2024 年）**：向媒体机构发送伪装成目标感兴趣文档或他社意见征集表的钓鱼链接；在 2024 年台湾地区选举前两天（档案修改日期 2024-01-11）以及 2023-12-22，分别投递以真实专家报告命名的压缩包 `China_s gray zone warfare against Taiwan.7z` 与 `ppt-cih1w4.7z`（`Sino-Africa_relations`），诱使研究机构与智库人员点击下载。
* **真实诱骗原话 / 界面文案**：

> **【诱饵压缩包与目录名称原文】**
> * `"China_s gray zone warfare against Taiwan.7z"`（直译：“中国对台湾的灰色地带战争.7z”）
> * `"Sino-Africa_relations"`（直译：“中非关系”，位于 `ppt-cih1w4.7z` 内部）
>
> **【原文转述话术】**
> * 针对媒体机构的鱼叉链接页面将文件伪装为目标感兴趣的资料或来自另一家媒体机构的意见征询表（`"opinion forms allegedly coming from another media organization"`）。
> * 涉政波次诱饵文档疑似从台湾本地地缘政治专家或相关智库失窃的未公开真实报告，借选举前夕的时政高度相关性降低防备。

#### 阶段 2：虚假升级/报错弹窗与隐藏参数快捷方式交互

* **行为序列与强迫交互**：
  1. **水坑弹窗诱骗**：当目标员工访问仿冒新闻站或被注入脚本的企业 HR 系统时，恶意 JS 自动在页面弹出虚假的“Flash 更新”提示或“DNS 错误”修复提示，要求访客下载安装修复程序（实际指向 Cobalt Strike 加载器）。
  2. **解压与快捷方式视觉欺骗**：当专家或研究员解压 `.7z` 压缩包后，目录中呈现伪装成文档的 `.LNK` 快捷方式与看似无害的 `__MACOS` 文件夹。即便谨慎用户右键查看快捷方式属性，目标栏也仅显示 `explorer.exe` 并在参数前填充 255 个空格字符，将后续恶意脚本路径挤出默认可视输入框外，从而诱导用户放心双击打开。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 被攻陷 HR 系统中的恶意脚本弹出社会工程提示，典型形式为伪装的 Flash 更新弹窗或 DNS 错误提示（`"typically a Flash update popup or a DNS error"`），指令访客下载恶意修复文件。

#### 阶段 3：端内多层释放、真文档掩护与白利用加载

* **行为序列与强迫交互**：
  1. **水坑下载执行**：访客在虚假弹窗点击下载后手动运行假安装包或 LNK 文件，内存解密 XOR 编码的 Cobalt Strike Shellcode。
  2. **涉政压缩包四阶段静默链**：双击 `.LNK` 后触发 `__MACOS` 目录下经过混淆的 `_params.cat.js` / `_params2.cat.js`；JS 将一段带 `4d534346`（MSCF Cabinet 文件头）的十六进制文本写入 `%APPDATA%\Roaming`，依次调用系统自带 `certutil.exe` 解码、`expand.exe` 解包提取出“真实涉政专家 Word/PPT/PDF 诱饵文档 + 重命名为 `pfexec.exe` 的合法签名程序 `360se.exe` + 恶意 `chrome_elf.dll`”。
  3. 终端在前台或同目录打开真实专家报告掩护视线，同时后台通过 `pfexec.exe` 触发 DLL 搜索顺序劫持加载 `chrome_elf.dll`，直接驻留无阶段 Cobalt Strike 客户端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：长期潜伏、加密回传与内网横向渗透

* **行为序列与强迫交互**：
  1. Cobalt Strike 客户端根据内嵌配置（如 `/common.html`、`/r-arrow` 或 `/mobile-android`、`/RELEASE_NOTES`）建立加密 C2 通道。
  2. 结合公网应用漏洞利用（Microsoft Exchange ProxyShell、Oracle GlassFish）及被攻陷 GlassFish 跳板节点，在受害内网部署 `Doraemon`、`ShadowPad`、`Winnti` 等远控后门以及挖矿程序，持续扫描目录、窃取政策情报与加密回传，波及台湾地区私立国际政经智库等多类目标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Earth Lusca 针对涉政目标的感染链与策略阶段总览](../assets/report_screenshots/p5_apt/www-trendmicro-com-27e5bc416e_80509d86.png)

---

### 真实样本静态逆向与代码对抗特征

* **快捷方式属性栏空格隐藏（LNK Icon Smuggling）**：攻击者在 `.LNK` 的 `arguments` 属性前部填充多达 `255` 个连续空格字符，使 Windows 文件属性窗口的“目标（Target）”文本框仅可见合法的 `explorer.exe`，隐藏紧随其后的 `__MACOS\_params.cat.js` 调用参数。
* **跨平台目录拟态与脚本混淆**：利用 Windows 用户对 macOS 归档自带 `__MACOSX` 辅助目录的忽略心理，构造相似名称的 `__MACOS` 子目录藏匿二阶段脚本；`_params.cat.js` 采用 Dean Edward's JavaScript Packer 进行紧凑编码混淆。
* **LOLBins 链路解包与白程序 DLL 劫持**：三阶段释放器不直接落地 PE 可执行载荷，而是将 Cabinet 归档编码为十六进制文本落盘，借助 `4d534346`（MSCF）头标识配合系统签名工具 `certutil.exe` 与 `expand.exe` 完成解码展开；随后将奇虎 360 签名程序 `360se.exe` 改名为 `pfexec.exe` 劫持同目录下 `chrome_elf.dll` 实现侧加载驻留。
* **多态 C2 伪装与基础设施复用**：2023–2024 年样本使用相同 Cobalt Strike Watermark（`100000000`），C2 流量路径伪装为安全厂商（`www.cybereason[.]xyz/mobile-android`）与常规更新接口（`upserver.updateservice[.]store/common.html`）；此外 `Doraemon` 后门还具备“主控 IP/DNS + 公共网页密文/明文寻址”的双重 C2 容灾机制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Earth Lusca Employs Sophisticated Infrastructure, Varied Tools and Techniques - Trend Micro](https://www.trendmicro.com/en/research/22/a/earth-lusca-sophisticated-infrastructure-varied-tools-and-techni.html)
  * [Earth Lusca Uses Geopolitical Lure to Target Taiwan Before Elections - Trend Micro](https://www.trendmicro.com/en_us/research/24/b/earth-lusca-uses-geopolitical-lure-to-target-taiwan.html)
