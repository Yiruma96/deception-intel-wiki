# [APT] MirrorFace借2025大阪世博会与选举主题云盘压缩包诱导双击伪装文档LNK投递ANEL

* **攻击类型**：APT 定向鱼叉式网络钓鱼与多阶段间谍渗透（双阶互动式社工邮件、OneDrive 云盘投递双扩展名 `.docx.lnk` 快捷方式、鼠标悬停触发 Word VBA 宏、模板注入与合法程序 DLL 侧载、`Windows Sandbox` 沙箱隐藏执行及 VS Code 远程隧道后门驻留）
* **活跃时间与地区**：2024 年 6 月至 9 月持续开展 Operation AkaiRyū 行动（案例一发生于 2024 年 6 月 20 日，针对日本一家研究机构 2 名员工；案例二发生于 2024 年 8 月 26 日至 9 月 2 日，针对一家中欧外交机构并成功入侵 2 台主机 `Machine A` 与 `Machine B`，系 MirrorFace 首次将目标扩展至欧洲实体）；2025 年 1 月 JSAC 会议披露并在 2025 年 3 月 18 日公开报告
* **涉事软件与样本**：
  * **威胁组织**：MirrorFace（又名 Earth Kasha，ESET 归因认定其为 APT10 伞下子组织）
  * **涉案载荷与工具集**：`ANEL`（又称 `UPPERCUT`，版本 `5.5.4` 与 `5.5.5`，AES 加密落盘并仅在内存中解密为 DLL 运行）、`ANELLDR`（`vsodscpl.dll`、`AtokLib.dll`）、`HiddenFace`（含两个变体）、`FaceXInjector`（`useractivitybroker.xml`，通过 `MSBuild` 编译执行）、定制版 `AsyncRAT`（支持 Tor `.onion` 代理、DGA 域名生成与工作时段校验）、合法程序滥用（McAfee 签名可执行文件如 `ScnCfg32.Exe`、JustSystems 签名应用程序、`wlrmdr.exe`、WMI、`Visual Studio Code` 远程隧道、`7z.exe`/`7z.dll`、`csvde`）、开源工具（`PuTTY`、`Hidden Start`、`Rubeus`、`frp`）及未知伪装工具 `oneuu.exe`
  * **诱饵与投递账号/云盘**：使用 Gmail 账号发送鱼叉邮件、OneDrive 账号托管恶意 ZIP 压缩包（`The EXPO Exhibition in Japan in 2025.zip`、`NK9C4PH_.zip`），包含双扩展名快捷方式 `The EXPO Exhibition in Japan in 2025.docx.lnk` 及掩护 Word 文档 `tmp.docx`、恶意宏模板 `normal_.dotm`
  * **样本哈希（SHA-1）**：
    * `018944FC47EE2329B23B74DA31B19E57373FF539`（`3b3cabc5`，AES 加密 ANEL）
    * `68B72DA59467B1BB477D0C1C5107CEE8D9078E7E`（`vsodscpl.dll`，ANELLDR）
    * `02D32978543B9DD1303E5B020F52D24D5EABA52E`（`AtokLib.dll`，ANELLDR）
    * `2FB3B8099499FEE03EA7064812645AC781AFD502`（`CodeStartUser.bat`）
    * `9B2B9A49F52B37927E6A9F4D6DDB180BE8169C5F`（`erBkVRZT.bat`）
    * `AB65C08DA16A45565DBA930069B5FC5A56806A4C`（`useractivitybroker.xml`，FaceXInjector）
    * `875DC27963F8679E7D8BF53A7E69966523BC36BC`（`temp.log`，恶意 CAB 文件）
    * `694B1DD3187E876C5743A0E0B83334DBD18AC9EB`（`tmp.docx`，加载 `normal_.dotm` 的诱饵文档）
    * `F5BA545D4A16836756989A3AB32F3F6C5D5AD8FF`（`normal_.dotm`，含恶意 VBA 的 Word 模板）
    * `233029813051D20B61D057EC4A56337E9BEC40D2`（`The EXPO Exhibition in Japan in 2025.docx.lnk`）
    * `8361F7DBF81093928DA54E3CBC11A0FCC2EEB55A`（`The EXPO Exhibition in Japan in 2025.zip`）
    * `1AFDCE38AF37B9452FB4AC35DE9FCECD5629B891`（`NK9C4PH_.zip`）
    * `E3DA9467D0C89A9312EA199ECC83CDDF3607D8B1`（`Rubeus`）
    * `D2C25AF9EE6E60A341B0C93DD97566FB532BFBE8`（`Tk4AJbXk.wsb`，Windows Sandbox 配置文件）
  * **C2 与远控基础设施**：
    * ANEL C2：`45.32.116[.]146`、`208.85.18[.]4`（均托管于 The Constant Company, LLC，2024-08-27 首次发现）
    * HiddenFace C2：`104.233.167[.]135`（PEG-TKY1）、`152.42.202[.]137`（DigitalOcean, LLC，2024-08-27 首次发现）
    * AsyncRAT Tor C2：`vu4fleh3yd4ehpfpciinnwbnh4b77rdeypubhqr2dgfibjtvxpdxozid[.]onion`、`u4mrhg3y6jyfw2dmm2wnocz3g3etp2xc5thzx77uelk7mrk7qtjmc6qd[.]onion`（2024-08-28 首次发现）
    * FRP 中继服务器：`64.176.56[.]26`（The Constant Company, LLC）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（两步建立信任的鱼叉邮件试探）

* **行为序列与强迫交互**：
  1. **案例一（日本研究机构，2024 年 6 月 20 日）**：MirrorFace 针对日本一家研究机构的两名员工发起定向投递，以未知渠道发送了受密码保护的恶意 Word 文档。
  2. **案例二（中欧外交机构，2024 年 8 月 26 日）**：攻击者使用专门注册的 Gmail 账号向该中欧外交机构的 CEO 发送首封无害联络邮件（Figure 2），邮件内容专门引用该机构此前与一家日本 NGO 之间的真实合法往来记录（研判系从过往入侵行动中窃取），并围绕即将在日本大阪举办的 **2025 年大阪世博会（Expo 2025）** 发起交流，借此降低收件人戒备心并确认目标互动意愿。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（中欧外交机构首封试探邮件）】**
> * 攻击者冒充受信任机构/人员发送首封无害邮件，内容引用目标外交机构此前与某日本 NGO 的真实合法互动记录，并提及即将在日本举办的 `Expo 2025`（2025 年大阪世博会）展会事宜，诱导目标回复确认。

#### 阶段 2：诱导下载与打开云盘压缩包及双扩展名诱饵

* **行为序列与强迫交互**：
  1. **等待回信后投递云盘链接**：待目标机构回复首封无害邮件并深度卷入对话后，MirrorFace 于 2024 年 8 月 26 日发送第二封邮件（Figure 3），内附一个指向 OneDrive 的共享链接，诱导目标下载名为 `The EXPO Exhibition in Japan in 2025.zip` 的压缩包。由于首封邮件的 CEO 未使用 Windows 设备，CEO 将该邮件转发给了机构内另外两名员工（项目协调员 `Machine A` 与 IT 员工 `Machine B`）。
  2. **解压并双击伪装成 Word 文档的 `.lnk`**：2024 年 8 月 27 日（Day 0），两名员工各自下载并解压该 ZIP 压缩包后，在资源管理器中看到名为 `The EXPO Exhibition in Japan in 2025.docx.lnk` 的快捷方式文件（利用双扩展名 `.docx.lnk` 与文档命名伪装），主动双击运行了该恶意快捷方式。
* **真实诱骗原话 / 界面文案**：

> **【诱饵压缩包与双扩展名快捷方式命名】**
> * 压缩包文件名：`The EXPO Exhibition in Japan in 2025.zip`
> * 恶意快捷方式文件名：`The EXPO Exhibition in Japan in 2025.docx.lnk`（“2025年日本世博会.docx.lnk”）

#### 阶段 3：端内命令链、模板注入与白加黑侧载掩护执行

* **行为序列与强迫交互**：
  1. **案例一（鼠标悬停触发 VBA 与 McAfee 侧载）**：日本研究机构员工在 Word 中输入密码打开诱饵文档后，仅需将鼠标指针悬停移动至文档内放置的文本框上（`mouseover` 事件），即无须额外点击宏确认框外操作而触发恶意 VBA 代码，继而滥用合法签名的 McAfee 可执行文件（如 `ScnCfg32.Exe`）将 `ANEL`（版本 `5.5.4`）解密并侧载至内存。
  2. **案例二（LNK → PowerShell → 掩护文档 `tmp.docx` 与模板注入 `normal_.dotm`）**：中欧外交机构两名员工双击 `.docx.lnk` 后，快捷方式调用 `cmd.exe` 执行一组 PowerShell 命令释放多个后续文件，其中包括诱饵 Word 文档 `tmp.docx` 与恶意 Word 模板 `normal_.dotm`。前台打开展示 `tmp.docx` 的诱骗正文内容作为视觉掩护，同时后台通过模板注入机制加载 `normal_.dotm` 中的恶意 VBA 代码。
  3. **JustSystems 签名程序侧载与代理执行**：VBA 代码释放并调用 JustSystems Corporation 合法签名的可执行程序，通过 `vsodscpl.dll` / `AtokLib.dll`（`ANELLDR` 加载器）侧载并内存解密 `ANEL` 后门（版本 `5.5.5`）；ESET 还观测到攻击者除 Trend Micro 曾披露的 `WMI + explorer.exe` 代理执行对之外，另外使用了 `WMI + wlrmdr.exe`（Windows 登录提醒程序）作为 `ANEL` 的执行代理。
* **真实诱骗原话 / 界面文案**：原文未披露 `tmp.docx` 内部正文的具体文本文字（仅提及该文档内容用于在前台充当掩护诱饵）。

#### 阶段 4：多工具后渗透控制、Windows Sandbox 隐藏驻留与数据窃取

* **行为序列与强迫交互**：
  1. **Day 1（2024 年 8 月 28 日）——全面建立长效通道**：攻击者在 `Machine A` 与 `Machine B` 上同时部署 `PuTTY`、`Visual Studio Code`（滥用其 `remote tunnels` 远程隧道功能实现隐蔽代码执行与文件投递）及旗舰模块化后门 `HiddenFace`（利用 `MSBuild` 编译 XML 形式的 C# 注入器 `FaceXInjector` 注入合法 Windows 工具并存入注册表实现无文件驻留）。同时针对角色差异化投递：在项目协调员使用的 `Machine A` 上尝试部署 `Hidden Start` 隐藏控制台窗口；在 IT 员工使用的 `Machine B` 上部署 `csvde` 导出 Active Directory 域数据，并部署定制版 `AsyncRAT`。
  2. **Day 2（2024 年 8 月 29 日）——内网横移与凭证窃取**：在 `Machine A` 上部署第二个 `HiddenFace` 变体；在 `Machine B` 上运行 VS Code 远程隧道、`HiddenFace` 和 `AsyncRAT`，并经由 `HiddenFace` 投递执行快速反向代理 `frp` 与 Kerberos 攻击工具 `Rubeus`。目标机构自 8 月 29 日起启动缓解处置，阻断了攻击者在 `Machine B` 上的后续活动。
  3. **Day 3（2024 年 8 月 30 日）——Windows Sandbox 沙箱化驻留**：攻击者仅在 `Machine A` 上保持活跃，注册开机启动计划任务以维持 `AsyncRAT` 持久化：任务触发后调用系统功能 **Windows Sandbox** 并传入配置 `Tk4AJbXk.wsb`，在沙箱内部执行批处理脚本释放加密包 `<random>.7z` 中的 `setup.exe`（`AsyncRAT`）并创建每小时执行一次的沙箱内计划任务，借此绕过宿主机安全检测并隐藏操作痕迹。
  4. **Day 6（2024 年 9 月 2 日）——浏览器敏感数据导出与清痕**：周末静默后，周一 `Machine A` 开机，攻击者活动恢复并将 Google Chrome 的 `Web Data`（含联系人信息、关键词、自动填充数据及存储的信用卡信息）导出至 SQLite 数据库文件。同时，MirrorFace 在行动中删除已投递工具与文件并清除 Windows 事件日志以阻碍取证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **多阶隐蔽加载与无文件化机制**：
   * **ANEL 与 ANELLDR**：`ANEL`（5.5.4 / 5.5.5）在磁盘上仅以 AES 加密形态存在（如 `3b3cabc5`），仅在由加载器 `ANELLDR`（`vsodscpl.dll`、`AtokLib.dll`）通过合法签名程序（McAfee `ScnCfg32.Exe`、JustSystems 应用）侧载并在内存中解密后才以 DLL 形态运行，支持基于 HTTP 的 Base64 加密 C2 通信、文件操作、载荷执行与截屏，并借助启动目录实现持久化。
   * **FaceXInjector 与 HiddenFace**：`FaceXInjector`（`useractivitybroker.xml`）以 XML 文件存储 C# 注入代码，每次计划任务触发时均由微软 `MSBuild` 现场编译执行（Compile After Delivery），将 `HiddenFace` 注入合法 Windows 进程并把载荷写入注册表后删除原文件；`HiddenFace` 具备动态 API 解析、调试器检测（Debugger Evasion）、时间戳篡改（Timestomp）、剪贴板窃取、分块数据外传以及在 C2 报文填充垃圾数据的能力。
2. **Windows Sandbox 沙箱嵌套运行 `AsyncRAT`**：
   * 攻击者向目标主机投放 `7z.exe`、`7z.dll`、受密码保护的 `<random>.7z`（内含 `setup.exe`）、`<random>.bat` 以及 Windows Sandbox 配置文件 `<random>.wsb`（如 `Tk4AJbXk.wsb`）。
   * `.wsb` 配置文件显式指定网络开关、目录映射、分配内存大小及启动命令，由开机计划任务拉起 Windows Sandbox 后在隔离沙箱内解包并运行 `AsyncRAT`。
3. **定制版 `AsyncRAT` 改造特征**：
   * **样本标签（Sample tagging）**：支持按特定受害者编译配置标签；若未指定则自动采用目标主机 NetBIOS 名称作为标签，并参与后续功能。
   * **Tor `.onion` 代理通道**：当硬编码 C2 域名以 `.onion` 结尾时，自动下载并启动 Tor 客户端通过洋葱网络通信（中欧外交机构两台主机样本均启用此模式）。
   * **标签绑定的 DGA 与工作时段校验**：支持结合样本标签生成主机专属 C2 域名的 DGA 算法（与 `HiddenFace` 共用相同设计思路但算法独立），并在连线 C2 前校验当前星期与小时是否处于预设工作窗口内。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Operation AkaiRyū MirrorFace Expo 2025 & ANEL Backdoor](https://www.welivesecurity.com/en/eset-research/operation-akairyu-mirrorface-invites-europe-expo-2025-revives-anel-backdoor)
