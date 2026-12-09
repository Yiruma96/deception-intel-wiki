# [APT] Earth Berberoka伪造博彩客户端与Flash安装界面跨平台投毒

* **攻击类型**：跨平台伪造客户端与假更新诱骗 · 持久型 XSS 弹窗劫持、伪装 Adobe Flash Player 中文更新站与合法安装器掩护、后门加密聊天软件（MiMi）及恶意 macOS 预安装脚本（假冒 BitGet）跨平台投毒
* **活跃时间与地区**：趋势科技遥测覆盖 **2020 年 12 月 12 日至 2022 年 4 月 29 日**（公开报告分别于 2022 年 4 月 27 日与 5 月 24 日发布）。主要面向中国大陆及东亚、东南亚中文使用者的在线博彩网站，同时波及非博彩目标（包括 1 家教育相关政府机构、2 家 IT 服务公司与 1 家电子制造企业）；键盘记录日志亦显示一家马来西亚托管服务商及两家中国博彩网站遭入侵。定量指标：在 2020-12-12 至 2022-04-29 期间共记录 **15 次**中国境内的假冒 Adobe Flash Player 安装程序下载、**8 次**向恶意 Flash 站点的网页重定向（其中 5 次来自美国某大型城市面向华人社区的合法新闻网站，3 次来自现已下线的未知站点——2 次位于中国香港、1 次位于马来西亚），以及 **1 次**中国台湾地区的 PlugX DLL 检出；MiMi 聊天应用注册区号下拉框限定为美国、加拿大及中国、中国香港、中国澳门、中国台湾、菲律宾、日本、韩国等亚洲国家与地区。
* **涉事软件与样本**：
  * **归因组织**：**Earth Berberoka**（又名 **GamblingPuppet**），同时针对 **Windows、macOS 与 Linux** 三大平台（使用历史归因于中文背景攻击者的升级版工具与自研载荷）。
  * **诱骗载体与伪装应用**：
    * **MiMi（秘密）聊天应用**：基于 Electron JS 框架构建的 Windows 端程序与 macOS `.dmg` 磁盘镜像，具备完整可用的聊天界面，启动时后台执行恶意载荷（macOS 版释放 2 个 **oRAT** 可执行文件，Windows 版释放 64 位 **PlugX**）。
    * **假冒 BitGet（macOS 版）**：仿冒新加坡加密货币交易所 BitGet 的恶意安装包，利用 `preinstall` 预安装脚本下载并执行 **oRAT**。
    * **假冒中文 Adobe Flash Player 更新站与安装程序**：通过入侵网站植入 `xss.php` 触发中文升级弹窗，跳转至中文假 Flash 下载页投递 **PuppetDownloaders**（C++ 下载器），并解密运行**正版 Adobe Flash Player 安装程序**作为表面掩护。
    * **WinRAR 自解压文件（SFX）**：释放 MFC Socket 下载器（`EnumDesktopsA` / `EnumWindows` 回调执行）。
  * **关联恶意代码家族与特征**：
    * **PuppetLoader**：新型五阶段 Windows 恶意框架（含 `LDFM` 内存加载帧、伪造系统 DLL 劫持、`33×11` 像素 / `338` 字节 BMP 隐写载荷、`CPuppetProcessFileSharer` 管道共享文件及 `Client.MainConsole` C++ UDP 远控端）。
    * **oRAT**（`v0.5.1`，首个被趋势科技分析的 Go 语言跨平台版本，同时覆盖 Windows 与 macOS）。
    * **PuppetDownloaders**（C++ 下载器，释放 `SMTemp.dat` 与 `Loader.dll`）。
    * **PlugX**（32/64 位，白加黑 DLL 侧载，HELLO 包日期 DWORD 为 `20190520`、`20201106`、`20210804`，PDB 路径 `C:\Users\Administrator\Desktop\Plug7.0(Logger)\logexts\x64\Release\logexts.pdb`）。
    * **Gh0st RAT**（至少 3 个变种，其中 1 个破坏性变种覆写 MBR 并显示挑衅消息）。
    * **Linux 恶意软件**：**Xnote** 与 **HelloBot**（解密配置中含博彩公司相关词汇）。
    * **其他开源/商业远控**：**Quasar RAT**、**AsyncRAT**、**Trochilus**。
    * *注：趋势科技正文未内联完整 SHA-256 哈希列表（IOC 单独发布于报告附属文本文件中）。*

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：三路诱饵引流与网站水坑弹窗劫持

* **行为序列与强迫交互**：
  1. **路径 A（假冒 Flash 弹窗跳转链）**：攻击者利用受影响合法网站（如美国某大型城市面向华人社区的合法新闻站及另一未知站点）的持久型跨站脚本（XSS）漏洞，注入托管在第三方服务器上的 JavaScript 脚本。访客浏览网页时，脚本调用 `xss.php` 检查受害者操作系统是否为 Windows，并设置 Cookie 保证同一访客仅触发一次，随即在页面弹出中文提示窗宣称当前 Adobe Flash Player 版本过旧无法显示内容，并将访客重定向至伪造的中文 Adobe Flash Player 更新网站（尽管 Adobe 已于 2020 年 12 月 31 日停止支持 Flash，但中国大陆仍存在通过 `flash.cn` 分发地区的特殊背景，攻击者借此降低中文访客戒心）。
  2. **路径 B（MiMi“秘密”聊天软件投毒）**：攻击者架设中文宣传网站分发名为 **MiMi（秘密，mì mì）** 的跨平台“加密聊天”客户端（Windows Electron 版与 macOS `.dmg` 版），诱导目标群体下载使用。
  3. **路径 C（假冒 BitGet 交易所投毒）**：攻击者针对 macOS 用户分发仿冒新加坡加密货币交易所 **BitGet** 的恶意安装包。
* **真实诱骗原话 / 界面文案**：

> **【假冒应用与文案标识】**
> * `"mì mì (秘密)"`（伪装聊天应用 MiMi 官网以中文宣称其为“秘密”安全聊天应用）
>
> **【原文转述话术（假冒 Flash 弹窗与下载页）】**
> * 入侵站点注入的 `xss.php` 脚本在确认访客为 Windows 系统后，弹出中文提示消息，声称当前 Adobe Flash Player 版本过旧无法正常显示网页内容，随后将受害者跳转至承诺提供免费最新版 Adobe Flash Player 的中文仿冒更新站点。

#### 阶段 2：诱导下载运行伪装客户端、macOS 安装包与自解压程序

* **行为序列与强迫交互**：
  1. **Flash 安装器下载**：访客在中文仿冒 Flash 网站点击免费更新后，下载实为 **PuppetDownloaders** 的 C++ 可执行程序；若从其他投毒渠道获取，亦可能下载伪装的 WinRAR 自解压（SFX）压缩包。
  2. **MiMi 注册与界面麻痹**：受害者在 Windows 或 macOS 上下载并启动 MiMi 后，程序呈现一个功能完全正常的真实聊天应用界面，并引导新用户使用手机号或邮箱注册；手机号国际区号下拉框仅限美国、加拿大及中国、中国香港、中国澳门、中国台湾、菲律宾、日本、韩国等亚洲国家/地区。
  3. **macOS 假 BitGet 安装**：macOS 受害者运行仿冒 BitGet 安装包时，其内部嵌入的 `preinstall` 预安装脚本在安装准备阶段即被系统执行，自动拉取并运行后门程序。
* **真实诱骗原话 / 界面文案**：原文未披露安装界面其他逐字原话（MiMi 客户端界面为正常可交互的中文/亚洲区号注册聊天界面）。

#### 阶段 3：合法安装界面掩护与前台正常功能并行欺骗

* **行为序列与强迫交互**：
  1. **假 Flash 释放正版安装器欺骗**：受害者双击运行伪造的 Flash 安装程序（PuppetDownloaders）后，恶意 C++ 加载器首先通过 Winsock API 从远端下载第二阶段载荷保存为 `SMTemp.dat`，并结合自身文件名与硬编码异或密钥解密释放 `Loader.dll` 执行 `SMTemp.dat`；紧接着，`Loader.dll` **解密并拉起一个真正合法的 Adobe Flash Player 安装程序**呈现在前台，借真实安装向导画面麻痹受害者，使其深信刚才运行的是正版软件。
  2. **MiMi 前台聊天掩护**：受害者在前端看到并正常操作 MiMi 聊天界面及注册页面期间，后台已静默拉起捆绑的恶意可执行文件（macOS 版并行启动 2 个 oRAT 样本；Windows 版启动 64 位 PlugX）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（合法 Flash 安装界面掩护机制）】**
> * 在恶意 `Loader.dll` 执行下载的载荷 `SMTemp.dat` 后，加载器会解密并运行一个真正的合法 Adobe Flash Player 安装程序，以此欺骗受害者使其误认为该可执行文件为正版安装程序。

#### 阶段 4：多阶段内存隐匿加载、跨平台远控驻留与破坏性收割

* **行为序列与强迫交互**：
  1. **PuppetLoader 五阶段隐匿植入（Windows）**：
     * **Stage 1（加载与劫持）**：使用存在缺陷的自定义 RC4 算法解密载荷，随后通过挂钩 `ntdll` API（`NtQueryAttributesFile`、`NtOpenFile`、`NtCreateSection`、`NtMapViewOfSection`、`NtQuerySection`、`ZwClose`）并借助 `RtlPushFrame`/`RtlPopFrame`/`RtlGetFrame` 分配标记为 `LDFM` 的加载帧，在调用 `LdrLoadDll` 加载系统合法 DLL `asycfilt.dll` 时将其路径替换为 `lz32.dll` 并用恶意载荷替换内存映射内容，完成无文件痕迹注入。
     * **Stage 2（释放器）**：在 `C:\Users\Public\` 下释放共享状态文件 `CPuppetProcessFileSharer`（`C:\Users\Public\Pictures\Desktop.inf`）、配置文件 `Config.ini`（`C:\Users\Public\Videos\Config.ini`）、`BasicLoader` DLL（`MSVCPX00.dll`）以及加密载荷图片 `verisign.bmp` 与 `bitmap.bmp`，并以挂起模式启动 `svchost.exe` 注入线程加载 `MSVCPX00.dll`。
     * **Stage 3（BMP 隐写加载）**：`BasicLoader` 遍历 `Users\Public` 下的 `Desktop`、`Documents`、`Downlaods`、`Music`、`Pictures`、`Videos` 目录，校验并提取附加在 `33×11` 像素（`338` 字节）BMP 图像尾部的加密载荷在内存中执行。
     * **Stage 4（Core 日志管道）**：启动系统日志线程，按 `0xAABBCCDD` 分隔符与自定义 RC4 密码加密记录运行模块与阶段状态。
     * **Stage 5（`Client.MainConsole` 远控）**：通过自定义 RC4 加密的 UDP 协议连接 C2，提供交互式 Shell、文件上传/下载/列举、进程枚举与终止、模块动态安装、登录回调及 RDP 会话枚举等功能。
  2. **oRAT 跨平台控制（Windows / macOS）**：解密载荷尾部附加的 AES-GCM 配置后，在受感染主机本地启动监听端口并注册 HTTP 路由（如 `/agent/info`、`/agent/screenshot`、`/agent/ssh`、`/agent/proxy` 等），支持明文 `tcp`、`golang-tls` 加密 `stcp` 与 `Quic-go` 加密 `sudp`，使攻击者直接通过 GET/POST 请求执行指令。
  3. **多家族协同窃密与 MBR 破坏**：除窃取博彩站点后台、服务器凭证与键盘记录外，部分 Gh0st RAT 变种还会直接覆写受感染主机的主引导记录（MBR）并输出挑衅性文本。
* **真实诱骗原话 / 界面文案**：

> **【Gh0st RAT 破坏性变种覆写 MBR 显示文本】**
> * `"I am virus ! F*ck you :-)"`（我是病毒！去你的 :-)）

![阶段 4 实景（报告原图）：PuppetLoader Stage 1 在内存中分配的 LDFM 加载帧十六进制转储，显示其将合法系统库 asycfilt.dll 劫持替换为 lz32.dll 并注入恶意载荷](../../assets/report_screenshots/p1_perm/www-trendmicro-com-158c0c4135_a57e904a.png)

---

### 真实样本静态逆向与代码对抗特征

* **PuppetLoader 与 PuppetDownloaders 共用加解密链**：两者均使用硬编码密钥 `2726c6aea9970bb95211304705b5f595` 与存在“swap”实现缺陷的 RC4 算法（导致仅头部及前几个节区被正确加密，后续节区几乎为明文，该密钥与算法亦见于 `TigerPlug`），并共用字符串 `2020-05-24 13:00:29` 作为 XOR 字符串解密密钥；命令行参数与 `Config.ini` 中的 `"StartupBasicLoader"` 使用密码 `whk0q9ogev6ofg8d` 加密。`PuppetDownloaders` 依赖自身文件名与硬编码 XOR 密钥解密 `Loader.dll`——一旦可执行文件被重命名，解密即失败从而阻止第二阶段触发。两者解密后的 `Loader.dll` 均包含相似调试字符串 `"[-] UnExist pwszModuleFunName:"`。
* **PuppetLoader Stage 2/4 命令行与进程参数（含作者拼写错误）**：以挂起模式启动 `svchost.exe` 时传入参数 `-cmd -NoModuleLoadDLL -DisplayName=KeepAuthority.Client.MainConsole.x64.Release -InvokeMethodName=Run -InokeMethodParam=NULL`，Stage 4/5 还包含 `-LoadShellcode`、`-destorycmd`（拼写错误保留）、`-createcmd`、`-excutecmd` 等控制参数，以及 `CPipeCmdManager` 与 `CommonLib::CcmdMulArgDecoder` 等 C++ 类。
* **PuppetLoader 阶段标识 GUID**：Stage 2/3 向 `CPuppetProcessFileSharer` 写入硬编码 GUID `{78106D5F-CD1A-A8C4-A625-6863092B4BBA}`，Stage 4 写入 `{7D8DA9DC-1F3B-2E5C-AA59-9418E652E4AA}` 作为阶段状态标记。
* **oRAT Go 语言控制路由（v0.5.1）**：配置以 AES-GCM 加密附加于 PE 文件 Overlay；本地控制服务器注册路由包括 `GET /agent/info`、`GET /agent/ping`、`POST /agent/upload`、`GET /agent/download`、`GET /agent/screenshot`、`GET /agent/zip`、`GET /agent/unzip`、`GET /agent/kill-self`、`GET /agent/portscan`、`GET /agent/proxy`、`GET /agent/ssh`、`GET /agent/net`。
* **MFC Socket 下载器对抗特征**：连接 `8080`、`29527`、`8885` 端口，向套接字发送固定短字符串 `"feiji"`、`"@5436"`、`"fhfgj@jfggdsg"` 并调用两次 `recv`，随后通过 `EnumDesktopsA` 或 `EnumWindows` 回调函数指针跳转执行下载的 Shellcode。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro: New APT Group Earth Berberoka Targets Gambling Websites With Old and New Malware](https://www.trendmicro.com/en/research/22/d/new-apt-group-earth-berberoka-targets-gambling-websites-with-old.html)
  * [Trend Micro / TrendAI: Exposing Earth Berberoka: A Multiplatform APT Campaign Targeting Online Gambling Sites](https://www.trendaisecurity.com/en-us/resources-insights/research/exposing-earth-berberoka-a-multiplatform-apt-campaign-targeting-online-gambling-sites)
