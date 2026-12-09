# [APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透

* **攻击类型**：国家级 APT 定向鱼叉投递、供应链投毒与终端伪装渗透（双扩展名可执行诱饵文档 `.doc.exe`/`.xls.exe`、Unicode 同形字符 `.pℾf` 视觉扩展名欺骗、假冒软件安装/更新器、合法软件更新供应链投毒与可信签名程序 DLL 侧载 `Side-Loading`）
* **活跃时间与地区**：**2012 年（或更早）– 2026 年 3 月** · 核心聚焦**越南、中国**及东南亚（**菲律宾、老挝、柬埔寨**），并曾在**加拿大**出现假简历诱饵及在**德国**定向攻击越南异见人士 · 原文披露关键事件与定量指标：
  * 2017–2018 年：东南亚大规模水坑攻击，以及针对政府与企业网络的双扩展名文档和假更新器活动（ESET 2018 年白皮书披露 9 个初始释放器、2 个侧载库、22 个 C2 IP 与 67 个 C2 域名）。
  * 2019–2020 年：入侵宝马（BMW）、现代（Hyundai）等车企及武汉市政府，针对人权捍卫者与德国越南异见人士；2020 年 Facebook 公开曝光其前台公司后公开披露减少。
  * 2023 年：Elastic Security Labs 首次公开披露其最新后门 `SPECTRALVIPER`。
  * **2024 年年中/11 月 – 2026 年 2 月**：长期渗透一家**越南基础设施与交通建设公司**企业内网，部署多变体 `SPECTRALVIPER`。
  * **2025 年 10 月 2 日 – 2026 年 3 月 9 日**：攻陷越南股票投资分析平台 **FireAnt MetaKit** 官方更新服务器实施供应链攻击（2025-10-02 首次捕获第一版测试下载器，2025-10-17 切换重度混淆稳定版，2026-03-09 后未再观测到恶意更新分发）；虽然暴露了若干越南股票投资者，但仅极少数特定个体最终收到 `SPECTRALVIPER` 后门，体现高度选择性投放。另有 2025 年 7 月 PyPI 恶意 wheel 包供应链事件被外部归因于该组织，但 ESET 遥测未见受害者故未独立证实。
* **涉事软件与样本**：
  * **威胁组织与核心家族**：**OceanLotus**（又名 **APT32**、**APT-C-00**）；关联核心工具包括 **SPECTRALVIPER**（含 Loader/Backdoor 双角色及内部 `XGU` 框架）、**Denis**（aka **SOUNDBITE**）、**PHOREAL**、**WINDSHIELD** 以及 macOS 恶意程序 **HiddenLotus** / **OSX.OceanLotus**。
  * **Windows 双扩展名与假安装器样本（2018 年 ESET 白皮书，SHA-1）**：
    * `RobototFontUpdate.exe`（`fdcb35cd9cb8dc1474cbcdf1c9bb03200dcf3f18`，`Win32/TrojanDropper.Agent.RUI`，内嵌合法字体 `RobotoSlab-Regular.ttf` SHA-1：`912895e6bb9e05af3a1e58a1da417e992a71a324`）
    * `Firefox Installer.exe`（`a40ee8ff313e59aa92d48592c494a4c3d81449af`，`Win32/TrojanDropper.Agent.RUI`）
    * `20170905-Evaluation Table.xls.exe`（`c2eb1033bc01ab0fd732a7ba4967be02c0690bf0`）
    * `CV_LeHoangThing.doc.exe`（`d35695f2366a43628231e73ffa83ca106306a8fa`）
    * `Chi tiet don khieu nai gui saigontel.exe`（`fe0161fb8a26a0bf4afad746c7ebf89499dcd3a7`）
    * `Mi17 Technical issues - Phonesack Grp.exe`（`032ef58b7978d079287874044dc516af624ae5f5`）
    * `Sorchornor_with_PM_-_Sep_2017.exe`（`2a387d7d47a63d6e47d9cc92d3dc69a53816c2c0`）
    * `Updated AF MOD contract - Jan 2018.exe`（`7105caa6d4fd8a2c67523d385277528e556ae4f6`）
    * `remove_pw_Reschedule of CISD Regular Meeting.ex_`（`f96bcd875836da89800912de1e557891697c7cf4`）
    * 侧载可信宿主与恶意库：Symantec `rastlsc.exe`（合法 `dot1xtra.exe` 副本，SHA-1：`2616da1697f7c764ee7fb558887a6a3279861fac`）+ 恶意 `rastls.dll`（`82e579bd49d69845133c9aa8585f8bd26736437b`，内部名 `{7032F494-0562-4422-9C39-14230E095C52}.dll` / `{5248F13C-85F0-42DF-860D-1723EEAA4F90}.dll`，`Win32/Salgorea.BD`）+ 加密后门 `SyLog.bin`（`5689448b4b6260ec9c35f129df8b8f2622c66a45`）或 `OUTLFLTR.DAT`；McAfee `mcoemcpy.exe` + 恶意 `McUtil.dll`（`202fb56edb2fb542e05c845d62ffbdcfbebed9ec`，`Win32/Korplug.MK`）+ `mcscentr.adf`
  * **FireAnt MetaKit 供应链与基建渗透样本（2024–2026 年 ESET 报告，SHA-1）**：
    * 被劫持的合法更新分发源：**FireAnt MetaKit**（`Metakit.exe`、`http://metakit.fireant[.]vn/Software/setup.exe`、`http://metakit.fireant.vn/Software/version.xml`）
    * 恶意下载器 `setup.exe`（共 15 个 SHA-1：`511B77459673EC42163F19E300FF1D233B6C39FB`、`59A8553A4F8130F576AB234E0B220BE4D4DA0E98`、`9CA1A5C7F79882DB913534C1E62B26BCDCB9F6DD`、`A8E2BBBFCB86500322D2367744FA12755AB0C165`、`F74F1FEB62B662CDA489FDB2453727824E55ACB9`、`F8F8209987CA7F139DE6A62F9E6EE21BD2AE93A9`、`19A69F856EFA811C376F68E4FEB0997B4724F8BD`、`490194E9BB5128ECA8693AD9E610891C2ED185AF`、`51176139B0B2220B802C1578A4994DF68DF5BCD1`、`91F042F59BE4BDCB6E5EA21B91DECD731C175B54`、`A177ED0BFFEB1EFE1D9D31D72A82EF2625AE646D`、`B7B2D2DB544F9EEA74453CDF2B8BEEA58CF07C48`、`4AD36AD6C165B5174967020CB1A3358F78D7A283`、`57352B3CEEE32216E5AA20BAA848483D7AB5A6FB`、`9BC06DF9F932746A05EE728C8B103BD3BA6BF395`）
    * 侧载宿主与注入目标：`IntelAudioService.exe`（合法签名 `dtlupdate.exe` 副本）、`Genuine.exe` / `Updater.exe` / `AutoCAD242.exe`（合法签名 `Toolbox.exe` 副本）；注入宿主进程 `OneDrive.Sync.Service.exe`
    * SPECTRALVIPER 后门组件：`DtlCrashCatch.dll`（`48FEBB91A10D1462461A012FAFC0918BB028E947`，`Win64/Agent.HRA`）、`system.config.xml`（`865A1739337D3303B3AB02C5E694C22B79C42B7D`，`Win64/Agent.GFV`）、`NotificationConfig.json`（`B0FEA981D02F6F76DE81EBAEFCB68B7D205D6194`，`Win64/Agent.HRA`）、`SetupUi.dll`（`150764A71DEEF498DE6F8C95ECCCB4455C1B601F`，`Win32/Agent_AGen.FHH`）
    * C2 与暂存服务器（2024–2026）：`financemachinelearning[.]com`（`194.68.26[.]241`）、`gatewayrvcenter[.]com`（`139.180.128[.]42`）、`coachcybersecurity[.]com`（`139.99.33[.]239`）、`mxprodesign[.]com`（`166.88.77[.]186`）、`power-sync-services[.]com`（`103.119.47[.]104`）、`leadingfilipinoteams[.]com`（`38.60.245[.]37`）、暂存 IP `139.162.11[.]152` 与 `142.91.98[.]77`（API `V1/Update/GetUpdate`）
    * 2018 年白皮书 C2 域名与 IP：`dwarduong[.]com`、`aisicoin[.]com`、`adineohler[.]com` 等 67 个域名，以及 `46.183.220.81`、`149.56.180.243`、`198.50.234.111` 等 22 个 IP（TCP `25123` + `HTTPprov`）
  * **本地归档 macOS 实样（`Objective-See` 样本池）**：
    * **`HiddenLotus`（Unicode 同形 `.pℾf` 伪装文档）**：伪装包名 `Lê Thu Hà (HAEDC).pℾf`（含 `U+213E` 双线 Gamma `ℾ`，UTF-8 `E2 84 BE`）；冒充 `CFBundleIdentifier=com.apple.files`、`CFBundleName=com.apple.files`、`CodeDirectory signing_id=com.apple.files`；第三方签名证书 `Developer ID Application: Daniele Wong (J6DX2J9UCA)`（含 Apple 校验证书端点 `hxxps://www[.]apple[.]com/appleca/0`、`hxxp://ocsp[.]apple[.]com/ocsp-devid01`）；内层 `x86_64` Mach-O（162,688 字节）SHA-256：`49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24`；原始归档 `HiddenLotus.zip`（605,863 字节）SHA-256：`7722ab6dbb2caf92989f7f9450eaf6b71024bfbd9b5e77672e5351be547f18a4`；本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/HiddenLotus_49cef22b042a_HiddenLotus.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/HiddenLotus_49cef22b042acce0.bin`
    * **`OceanLotus`（假 macOS 办公文档与假 Flash 更新器套件）**：实测载荷 `ALL tim nha Chi Ngoc Canada`（869,943 字节 bash 脚本，SHA-256：`48e3609f543ea4a8de0c9375fa665ceb6d2dfc0085ee90fa22ffaced0c770c4f`）；同归档关联套件另包含 `OceanLotus.A/FlashUpdate.app`（`Info.plist` 伪造 `CFBundleIdentifier=com.apple.Application`、执行名 `EmptyApplication`、`LSUIElement=True`）及 `OceanLotus.F/2nd-stage.bin`（SHA-256：`05e5ba08be06f2d0e2da294de4c559ca33c4c28534919e5f2f6fc51aed4956e3`，归档包 `e63ffe97740b4abae9e07defbe84feadc5a024e33c2b984a6686729119b7fcd4`）；本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OceanLotus_48e3609f543e_OceanLotus.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OceanLotus_48e3609f543ea4a8.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投递与伪装载体诱导（鱼叉文档、假安装器与供应链投毒）

* **行为序列与强迫交互**：
  1. **Windows 鱼叉双扩展名与假安装器投递（2017–2018）**：OceanLotus 向东亚及东南亚（越南、菲律宾、老挝、柬埔寨及加拿大目标）定向发送鱼叉邮件，附件携带替换了 Word/Excel/PDF 图标的双扩展名可执行文件（如 `CV_LeHoangThing.doc.exe`、`20170905-Evaluation Table.xls.exe`、`Chi tiet don khieu nai gui saigontel.exe`、`Mi17 Technical issues - Phonesack Grp.exe`、`Updated AF MOD contract - Jan 2018.exe` 等）；同时在水坑网站或被入侵站点投放假冒常用软件安装器与字体更新程序（如重打包的 `Firefox Installer.exe` 与假 TrueType 字体更新程序 `RobototFontUpdate.exe`）。
  2. **macOS 假办公文档与假 Flash 更新器投递（本地实样）**：面向越南语 macOS 目标，攻击者一方面构造 `Lê Thu Hà (HAEDC).pℾf`（使用 Unicode `U+213E` 双线 Gamma 字符 `ℾ` 替代 ASCII 字母 `d` 伪造 `.pdf` 视觉后缀）或以越南语找房/信件主题命名 `ALL tim nha Chi Ngoc Canada` 的伪装应用包；另一方面在历史套件中伪造 `FlashUpdate.app` 冒充 Adobe Flash 更新器，诱导用户主动双击打开。
  3. **FireAnt MetaKit 更新供应链投毒与企业边界突破（2024–2026）**：2025 年 10 月起，攻击者攻陷越南领先股票分析平台 FireAnt 的 MetaKit 官方更新服务器，直接将 `http://metakit.fireant[.]vn/Software/setup.exe` 替换为恶意下载器（域名解析仍指向真实官方 IP），诱使安装或升级软件的股票投资者自动下载执行；同期另针对一家越南基建与交通建设企业疑似利用面向公网的 Microsoft SQL Server 远程代码执行（RCE）漏洞获取初始立足点。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名与伪装更新源标识（来自权威报告与本地实样）】**
> * `"Mi17 Technical issues - Phonesack Grp.exe"`（“Mi-17 技术问题 - Phonesack 集团”）
> * `"Chi tiet don khieu nai gui saigontel.exe"`（越南语，直译：“致 Saigontel 的投诉详情”）
> * `"Updated AF MOD contract - Jan 2018.exe"`（“更新后的空军/国防部合同 - 2018 年 1 月”）
> * `"20170905-Evaluation Table.xls.exe"` / `"CV_LeHoangThing.doc.exe"`
> * `"Lê Thu Hà (HAEDC).pℾf"`（越南语人名与机构缩写 + Unicode `U+213E` 同形字符 `.pℾf` 伪装文档名）
> * `"ALL tim nha Chi Ngoc Canada"`（越南语找房主题诱饵名）
> * `http://metakit.fireant[.]vn/Software/setup.exe`（受劫持的合法股票软件更新 URL）

#### 阶段 2：视觉欺骗触发、掩护文档展示与终端信任机制绕过

* **行为序列与强迫交互**：
  1. **Windows 诱饵掩护与自我擦除**：当受害者被文件图标或默认隐藏后缀误导而双击 `RobototFontUpdate.exe` 或双扩展名诱饵后，程序在后台解密内嵌资源，同时为避免引发怀疑，释放一个**受密码保护的诱饵文档**或通过 `ShellExecute` 运行 `%temp%\RobotoSlab-Regular.ttf` 合法字体文件作为视觉掩护；随后在 `%temp%\[0-9].tmp.exe` 释放“擦除器（Eraser）”程序删除初始释放器以清理痕迹。
  2. **macOS 签名滥用、Gatekeeper 绕过与后台隐身**：`HiddenLotus` 滥用有效的第三方苹果开发者证书 `Developer ID Application: Daniele Wong (J6DX2J9UCA)`，并在 `Contents/Info.plist` 将 `CFBundleIdentifier` 与 `CFBundleName` 伪设为 `com.apple.files`（`FlashUpdate.app` 套件则伪设为 `com.apple.Application`），同时配置 `LSUIElement=True` 实现无 Dock 图标、无应用窗口的静默运行；`OceanLotus` bash 加载器（`48e3609f...`）则在执行后调用 `xattr` 清除目标文件上的 `com.apple.quarantine` 隔离属性，直接绕过 macOS Gatekeeper 侧载拦截。
  3. **FireAnt 更新协议校验缺失利用**：由于 FireAnt MetaKit 更新配置文件 `http://metakit.fireant.vn/Software/version.xml` 既缺乏数字签名完整性校验，又未启用 SSL/TLS 加密，主程序 `Metakit.exe` 无条件信任并自动拉起恶意 `setup.exe` 下载器，用户甚至无感知即完成初始执行。
* **真实诱骗原话 / 界面文案**：

> **【macOS 系统组件包标识伪冒（`Info.plist` 与代码签名实测）】**
> * `CFBundleIdentifier=com.apple.files`、`CFBundleName=com.apple.files`、`CodeDirectory signing_id=com.apple.files`（`HiddenLotus` 实样）
> * `CFBundleIdentifier=com.apple.Application`、`CFBundleExecutable=EmptyApplication`、`LSUIElement=True`（`OceanLotus.A/FlashUpdate.app` 归档记录）

#### 阶段 3：多阶段载荷加载、可信签名程序侧载与进程注入驻留

* **行为序列与强迫交互**：
  1. **Windows 2018 侧载链**：初始释放器通过自定义 PE 加载器 shellcode（动态定位 `VirtualAlloc`、`RtlMoveMemory`、`RtlZeroMemory` 并清零内存中 MZ/PE 头以对抗自动转储）在内存中重构并执行 `{103004A5-829C-418E-ACE9-A7615D30E125}.dll`。该真实释放器使用 AES-CBC（256 位密钥）解密资源并 LZMA 解压后，按权限落地至 `%ProgramFiles%`（或 `%APPDATA%`）下的 `\Symantec\Symantec Endpoint Protection\12.1.671.4971.104a\DeviceAssociationService\`（及其他 Symantec 伪装路径），同时创建系统服务或写入 `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 键值 `DeviceAssociationService` 持久化，再调用 `CreateProcessW` 启动合法签名的 Symantec 程序 `rastlsc.exe`（`dot1xtra.exe` 副本，部分变体带 `krv` 参数），从而侧载同目录恶意 `rastls.dll` 并解密同目录 `SyLog.bin`（或 `OUTLFLTR.DAT`）释放最终后门 `{A96B020F-0000-466F-A96D-A91BBF8EAC96}.dll`；另观测到利用 McAfee 合法签名 `mcoemcpy.exe` 侧载 `McUtil.dll` 覆写 `.text` 段读取 `mcscentr.adf` 的变体。
  2. **FireAnt 与基建企业 SPECTRALVIPER 侧载注入链（2024–2026）**：FireAnt 恶意 `setup.exe` 首先收集主机基础信息，经 HTTP POST 向暂存服务器 `139.162.11[.]152`（后迁移至 `142.91.98[.]77`）的 `V1/Update/GetUpdate` 接口请求二阶段载荷；随后投放合法签名的 `dtlupdate.exe` 副本（改名为 `IntelAudioService.exe`），并通过命令行 `C:\Users\[redacted]\IntelAudio\Service\IntelAudioService.exe /appmodel /StateRepository /Service` 启动以侧载 Loader 模式的 `DtlCrashCatch.dll`（SPECTRALVIPER），再由其将自身注入合法微软进程 `OneDrive.Sync.Service.exe` 转入后门模式。在越南基建企业内网，攻击者同样使用合法签名 `Toolbox.exe` 改名为 `Genuine.exe`、`Updater.exe` 或 `AutoCAD242.exe` 配合 `-uiDll` 参数侧载注入 SPECTRALVIPER。
  3. **macOS 载荷拉起**：`HiddenLotus` 内部通过 `_CFURLGetFileSystemRepresentation` 解析同包 `readme.txt` 与 `Contents/Resources/configureDefault.sys` 路径，调用 `_dlopen`、` _popen` 与 `_system` 拉起二阶段载荷；`OceanLotus` bash 加载器则将内嵌 `0xCAFEBABE`（Universal Fat）Base64 二进制块解码写入临时目录并赋权执行（同族通常通过 `LaunchAgents` 注册持久化）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统指纹采集、隐蔽通信与内网横向编排窃密

* **行为序列与强迫交互**：
  1. **2018 后门指纹采集与双通道远控**：后门以 UTF-16 用户名首 10 字节异或 3 字符密钥构造互斥体，先基于 16 字节计算机名与 4 字节版本 ID 编码生成特定子域名（映射表 `ghijklmnop`）发起 DNS 查询获取 C2 IP，在 TCP `25123` 端口（RC4 + LZMA）建连，并将服务端返回的会话 UUID 存入 `HKCU\SOFTWARE\Classes\AppXc52346ec40fb4061ad96be0e6cb7d16a\DefaultIcon`；或启用静态链接 `libcurl` 的 `HTTPProv.dll`（写注册表 `HKCU\SOFTWARE\Classes\CLSID{E3517E26-8E93-458D-A6DF-8030BC80528B}`）经 HTTP/HTTPS/SOCKS4/4a/5 代理与伪随机算法生成的 URI 通信。建连后立即回传包含提权状态、版本 ID、计算机名、用户名、系统注册表版本、磁盘卷标、物理硬盘与 WMI 主板序列号在内的系统指纹包，并受控执行 24 条指令（命令 `0`–`23`，含进程创建与管道回显、文件/注册表读写删改、MD5 计算、落盘执行与新线程运行 shellcode 等）。
  2. **SPECTRALVIPER 伪装信标与命名管道内网编排（2024–2026）**：注入宿主进程后，SPECTRALVIPER 通过 HTTPS 向贴合目标业务主题伪造的 C2 域名（如针对股票投资者的 `https://financemachinelearning[.]com/apparatus/wind/twig/statement.html` 或针对基建企业的 `gatewayrvcenter[.]com`）发送信标，并将加密主机画像藏入 HTTP `Cookie` 字段（传统前缀 `euconsent-v2=`，本轮新发现变体 `zd_cs_pm=`）。在内网横向移动中，SPECTRALVIPER 采用协调器（Orchestrator）模型，由单一对外连通 C2 的节点通过命名管道（`XGU::Pivot::StartLink` 与 `XGU::Pivot::Internal::WaitNew_RemotePipe`）向其余失陷主机分发远控指令并回传情报数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **控制流平坦化与反反编译混淆（2018 年 ESET 白皮书）**：
  * Windows 组件广泛采用互补条件跳转对（如 `JZ/JNZ`、`JP/JNP`、`JO/JNO` 跳转到同一目标地址），中间穿插操作栈指针但不改变标志位的花指令，导致反编译器因正栈指针偏移而分析失败；同时结合将下一基本块地址与目标函数压栈后以 `RET` 跳转的 `PUSH/JMP/RET` 技法制造无父节点基本块。
  * `McUtil.dll` 侧载变体动态生成随机垃圾与功能混合指令覆写合法 `mcoemcpy.exe` 的 `.text` 段，并解密 `mcscentr.adf` 中的二阶段 shellcode。
* **C2 域名编码与 `HTTPprov` 伪随机 URI 算法（2018 年 ESET 白皮书）**：
  * 后门使用配置串 `domain_encoding_str`（`"ghijklmnop"`）将最多 16 字节的 UTF-16LE 计算机名编码为子域（例如 `niggmhggmeggmkggmfggmdggidggngggmjgg.ijhlokga.dwarduong[.]com`），正则特征为 `[ghijklmnopabcdef]{4-60}\.[ghijklmnopabcdef]{8}\.[a-z]+\.[a-z]+`。
  * `HTTPprov` 依据随机生成的元音/辅音音节拼出路径串，再通过 `crc32` 校验和计算 `num2 = (checksum >> 16) + (checksum & 0xffff) * 2` 与 `num1 = (num2 ^ 1) & 0xf` 拼接出类似 `/13/139756-Ses-Ufali-L` 的伪装 URI；TCP 数据包格式为 `[RC4 key (4 bytes)][encrypted LZMA data]`。
* **SPECTRALVIPER RTTI 泄密类结构（2026 年 ESET 报告）**：
  * ESET 在两份未剥离 RTTI 信息的样本中还原出底层内部框架 `XGU` 及其核心类结构：负责远控功能的 `Feature` 类、负责命名管道内网协调与横向转发的 `Pivot` 类（含 `XGU::Pivot::StartLink`、`XGU::Pivot::Internal::WaitNew_RemotePipe`），以及负责跨进程内存映射与载荷注入的 `ProcessManager` 与 `ProcessReflector` 类。
* **macOS 本地实样静态取证特征**：
  * **`HiddenLotus`（`49cef22b...`）**：64 位 `x86_64` Mach-O（魔数 `cffaedfe`，`162,688` 字节）；包目录名中 `.pℾf` 实测 UTF-8 字节为 `E2 84 BE`（Unicode `U+213E`）；同包附带 `readme.txt` 与 `Contents/Resources/configureDefault.sys`；核心导入符号为 `_CFURLGetFileSystemRepresentation`、`_dlopen`、`_popen`、`_system`，静态标志 `has_lsuielement=true`；明文 URL 仅包含证书验证地址 `hxxps://www[.]apple[.]com/appleca/0` 与 `hxxp://ocsp[.]apple[.]com/ocsp-devid01`。
  * **`OceanLotus`（`48e3609f...`）**：`869,943` 字节 ASCII bash 脚本（文件头魔数 `23 21 2f 62` 即 `#!/bin/b`），使用随机化变量名（如 `NiIASKWgwKHzfjHn`、`RLJQXaUXkiFodbEn`）配合 `BASH_SOURCE` 自定位，批量调用 `xattr` 剥离 `com.apple.quarantine` 隔离属性，并内嵌前缀为 `yv66vg`（解码魔数 `0xCAFEBABE`）的 Base64 Universal Fat 二阶段二进制块。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET: OceanLotus External Espionage & Domestic Targeting](https://www.eset.com/blog/en/research/oceanlotus-external-espionage-domestic-targeting)
  * [ESET White Paper: OceanLotus (PDF)](https://web-assets.esetstatic.com/wls/2018/03/ESET_OceanLotus.pdf)
* **真实下载样本**：
  * `HiddenLotus`（`Lê Thu Hà (HAEDC).pℾf` 内层 Mach-O）| 来源：`Objective-See 本地样本库` | 核心载荷 SHA-256：`49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24` | 归档 `HiddenLotus.zip` SHA-256：`7722ab6dbb2caf92989f7f9450eaf6b71024bfbd9b5e77672e5351be547f18a4` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/HiddenLotus_49cef22b042a_HiddenLotus.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/HiddenLotus_49cef22b042acce0.bin`
  * `OceanLotus`（`ALL tim nha Chi Ngoc Canada` 加载器）| 来源：`Objective-See 本地样本库 / MalwareBazaar` | SHA-256：`48e3609f543ea4a8de0c9375fa665ceb6d2dfc0085ee90fa22ffaced0c770c4f`（关联历史套件 `OceanLotus.F/2nd-stage.bin` 记录哈希：`05e5ba08be06f2d0e2da294de4c559ca33c4c28534919e5f2f6fc51aed4956e3`） | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OceanLotus_48e3609f543e_OceanLotus.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OceanLotus_48e3609f543ea4a8.bin`
