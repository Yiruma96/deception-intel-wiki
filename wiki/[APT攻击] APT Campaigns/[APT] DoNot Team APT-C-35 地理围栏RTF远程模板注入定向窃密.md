# [APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密

* **攻击类型**：国家级 APT 定向鱼叉钓鱼与多阶段协同窃密（RTF 远程模板注入 + 服务端 IP/User-Agent 地理围栏 + 三层 XOR Shellcode 链与内联 Hook 规避 + OneDrive 伪装持久化 DLL 植入；移动端并配备同源 `Android Sys` 系统马甲无障碍间谍 APK）
* **活跃时间与地区**：DoNot Team（又名 APT-C-35 / Origami Elephant）至少自 2016 年起持续活跃（移动样本早至 2019 年，2024 年 6 月 24 日捕获孟加拉空军卫星通信诱饵文档，2025 年末至 2026 年 7 月 15 日 Cyderes Howler Cell 披露仍处于活跃状态，分析期间从线上 C2 直接拉取到正在分发的二阶段模块 `ejtest.dll`） · 长期针对南亚政府、军事与外交目标（巴基斯坦、孟加拉国、斯里兰卡及周边国家，本案重创孟加拉国空军与防务机构） · 定量指标：Cyderes 报告披露 3 个确证分阶段 C2 域名、16 个同簇关联域名（横跨 `193[.]149[.]0[.]0/16`、`45[.]61[.]0[.]0/16`、`149[.]248[.]0[.]0/16` 等网段）、4 个核心载荷 SHA-256 及跨阶段 `|||`/`###` 与统一 AES 密钥簇（与 Patchwork / APT-Q-36 存在基础设施及证书共享）
* **涉事软件与样本**：
  * **Windows 端诱饵与核心载荷**：
    * RTF 远程模板诱饵 `Biography Air Vice Marshal Sitwat Nayeem.doc`（SHA-256：`feab754463aeb5e97f429b4db8c882c3db5a114434527fe3397ff95101d86521`，冒充孟加拉国空军高级军官人物传记）
    * 伪装图标与音频文件载荷：`.ico` Shellcode（SHA-256：`ad844edf7104d73d9dd45569ba8cebbf0a248546c1be4f53b8387a1371ab8eda`）、`.mp3`（Tampered MZ header DLL）与干净 `.doc` 掩护文件
    * Stage 4 DLL 代理（`dn110mploc.dll`，导出函数 `a4Strau`，SHA-256：`d2af373a6da05fb7a9d06b83ff82ecd12952c655551673f8bbd8dc6d21cecea8`）
    * Stage 5 在线拉取模块 `ejtest.dll`（服务端以 `NuGetPackgingdunk.dll` 命名下发、本地存为 `%TEMP%\Inititate\TermdyunkSyubtyqdz.dll`，SHA-256：`1cf7b7bb094821cc6518c21958a8e4b597c232c1d9b87082c5e0861aececb7de`）
    * **本地归档 Windows 实样**：`PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc`（`1,866,752` 字节 OLE2 复合文档，魔数 `D0CF11E0`，2024-06-24 捕获，仿冒孟加拉空军 2024–25 年度 VSAT 卫星通信采购前会议纪要，SHA-256：`a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0`）
  * **Android 端关联实样（本地已落盘）**：
    * `donot__fde7ca904d.apk`（`616,911` 字节未加壳标准 APK，含 1 个 `361,608` 字节 DEX，2019 年，SHA-256：`fde7ca904d9ae72ea7e242ee31f7fbaee963937341ca2863d483300828a4c6e0`），包名 `com.androidsys.app`，桌面应用名、无障碍服务名与描述三源同设为 `"Android Sys"`，Manifest 声明 24 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`）
  * **C2 与基础设施集群**：RTF 模板与多阶段 Shellcode 分发域 `greezupdto[.]info`（`193[.]149[.]190[.]30`，BL Networks AS399629）；Stage 4 代理回连域 `reggyupdated[.]info`（`45[.]61[.]136[.]27`）；Stage 5 模块回连域 `exessupdate[.]info`（`139[.]180[.]186[.]155`）；同簇聚类域 `programgreedz[.]info`、`getsupdated[.]info`、`reggysolution[.]info`、`golledsack[.]info`、`scriptlydev[.]com`、`hillisolutions[.]info`、`tiffyservics[.]info`、`makerolleds[.]info`、`shadoworkz[.]info`、`cosmicupto[.]info`、`solutionpelle[.]info`、`solutionlogz[.]info`、`altzserberin[.]info`、`hafybreaks[.]info`、`rollededpack[.]info`、`programseeget[.]info`（直接访问托管页面返回定制伪造拦截图样 `"This Page is Blocked by Mod Security teeeeddddddddddd"`）
  * **高危技术与系统原语**：RTF `\*\template` Unicode 转义远程模板注入、`ZwAllocateVirtualMemory` / `RtlMoveMemory` / `Internal_EnumUILanguages` VBA 回调注入、COM 任务计划 API（伪装 `OneDrive Reporting Task-S-1-5-21-...`）、WinINet HTTPS AES-128-CBC 加密信标、`ping 1.1.1.1` 延时自删除、`AutoOpen` / `Document_Open` 宏；Android `AccessibilityService` + `onPause`/`onBackPressed` 动态禁用桌面图标（`setComponentEnabledSetting`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：军官传记 / 空军采购公文鱼叉投递与地理围栏过滤

* **行为序列与强迫交互**：
  1. **Windows 军政定向投递（2024–2026 年）**：DoNot Team 针对孟加拉国空军与防务系统人员投递以真实高级军官姓名命名的恶意文档 `Biography Air Vice Marshal Sitwat Nayeem.doc`（实为 RTF 文件），或在 2024 年 6 月投递高度贴合空军业务的 `PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc`（冒充孟加拉空军 2024–25 年度 VSAT 卫星通信采购前会议纪要），使目标误以为在查阅常规人事履历或业务采购文档。
  2. **RTF 零宏载荷免杀与远程模板拉取**：该 RTF 本体完全不含 VBA 宏或可执行代码，仅在 Stream 522 的 `\*\template` 目标中隐藏了由 60 个 Unicode 转义序列（`\u104, \u116, \u116, \u112...`）拼接的远端地址 `hxxp[://]greezupdto[.]info/5IrzalAfHEUM9Tg6/5zbnrP5Dj2BLtwQm[.]php`。
  3. **服务端严格地理围栏与 UA 校验**：当目标打开文档时，Microsoft Word 尝试访问上述 PHP 模板地址。攻击者服务器会实时校验访问者的 IP 归属地（仅限孟加拉国或南亚目标区域）与 HTTP `User-Agent`（必须符合 Microsoft Word 客户端特征）；若为安全沙箱、VPN 或研究者浏览器直接访问，服务器仅返回一份无任何宏代码的干净模板文档，唯有命中地理围栏的真实防务终端才会收到武器化模板。
* **真实诱骗原话 / 界面文案**：

> **【高度定向的军事人员与防务采购诱饵文件名】**
> * `"Biography Air Vice Marshal Sitwat Nayeem.doc"`（空军中将 Sitwat Nayeem 传记）
> * `"PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc"`（孟加拉空军站 SNR 2024–25 年度 VSAT 采购前会议纪要）

#### 阶段 2：端内伪造“受保护视图 + 移动端不兼容 + 乱码”强迫启用编辑与宏

* **行为序列与强迫交互**：
  1. 受害者打开 `Biography Air Vice Marshal Sitwat Nayeem.doc` 后，文档顶部故意伪造出带有 Microsoft Office 图标和红字 **`"Protected View"`** 的虚假警示框，并在正文下方铺满嵌入二进制对象渲染失败产生的乱码字符。
  2. 虚假警示框接连抛出两重心理施压：先警告 `"This Document can not be open in Mobile ."`（逼迫受害者在桌面 PC 版 Word 打开），再以红字提示 `"Select the Encoding that makes your document readable"`（把下方乱码解释为字符编码未加载），并给出两步操作指令诱导受害者依次点击顶部黄色安全栏上的 **`"Enable editing"`** 与 **`"Enable content"`**。
  3. 一旦启用内容，远端下发模板中的自动触发宏 `Document_Open` 立即执行 `ActiveDocument.Content.Delete` 清空页面内容并调用主载荷 `xmsttxruylzhq`。
  4. **Android 端侧同源套路（`donot__fde7ca904d.apk`）**：若在移动端投递恶意安装包 `com.androidsys.app`，应用冷启动即弹出不可取消的单按钮原生对话框，将应用名、系统无障碍服务名称与服务说明全部伪装为 `"Android Sys"`，强迫用户跳转系统无障碍设置页面授权，一旦用户离开界面（`onPause`/`onBackPressed`）即调用 `setComponentEnabledSetting` 隐藏自身桌面图标。

![阶段 2 实景（报告原图）：Biography Air Vice Marshal Sitwat Nayeem.doc 诱饵正文实景，顶部伪造 Microsoft Office 受保护视图警示并分步诱导点击“Enable editing”与“Enable content”，下方以二进制乱码制造编码异常假象](../assets/report_screenshots/p5_apt/www-cyderes-com-5e9a240228_19b6716c.png)

* **真实诱骗原话 / 界面文案**：

> **【`Biography Air Vice Marshal Sitwat Nayeem.doc` 端内假受保护视图完整文案（Cyderes 报告 Figure 2 实景）】**
> * `"Protected View"`（受保护的视图）
> * `"This Document can not be open in Mobile ."`（此文档无法在移动端打开。）
> * `"Select the Encoding that makes your document readable"`（请选择使您的文档可读的编码）
> * `"1. Please click “Enable editing” from the yellow bar above."`（1. 请点击上方黄色栏中的“启用编辑”。）
> * `"2. After Enable editing, please click on “Enable content” on the yellow bar above."`（2. 启用编辑后，请点击上方黄色栏中的“启用内容”。）
>
> **【Android 关联实样（`com.androidsys.app`）伪装系统标识】**
> * `"Android Sys"`（同时用于桌面应用名、无障碍服务 `android:label` 与 `android:description`）

#### 阶段 3：VBA 回调注入、多层 XOR 轮换扩展名下载与反 Hook 执行

* **行为序列与强迫交互**：
  1. `xmsttxruylzhq` 宏依据当前 Office 进程位数（32/64 位）分别选取字节数组 `scxddptpffdfv` 或 `kmmrwjafwaaxbb`，通过混淆别名声明 `ZwAllocateVirtualMemory`、`RtlMoveMemory` 和 `Internal_EnumUILanguages`，利用 Windows 回调函数机制直接在 Word 进程内执行第一段加密 Shellcode。
  2. **三层剥洋葱式 XOR 解码与伪装扩展名下载**：
     * Shellcode 首先通过 FPU 指令（`fldpi` + `fnstenv` + `pop ebp`）自定位内存基址，对后续 `0x29A`（666）字节执行 `NOT + XOR 0x65`（等价 `XOR 0x9A`）解密，随后遍历 PEB、采用 `ROR7` API 哈希解析系统函数，并在调用前检查目标 API 开头是否存在 `0xE8`/`0xE9`/`0xCC`/`0xEB` 等安全软件 Inline Hook 或调试断点（若存在且 `+5` 非 `0x90909090` NOP 滑梯则直接跳过 Hook）。
     * 解密后的下载器向 `greezupdto[.]info` 同一路径拉取伪装成图标的 `.ico` 载荷（`ad844edf7104...`），经 `NOT + XOR 0xCB`（等价 `XOR 0x34`）解密后再执行第三层 `XOR 0x57` 解密，从而揭示伪装成音频的 `.mp3` 最终载荷与干净 `.doc` 掩护文档链接。
     * 该 `.mp3` 实为故意篡改了 `MZ` 文件头以躲避内存 PE 扫描的 Stage 4 DLL（`dn110mploc.dll`，导出函数 `a4Strau`），由攻击链直接在内存中加载并转交 `rundll32.exe` 执行。

#### 阶段 4：OneDrive 遥测伪装持久化、主机画像加密信标与条件式二阶段收割

* **行为序列与强迫交互**：
  1. **持久化与自清理**：Stage 4 DLL（`dn110mploc.dll`）从数据段硬编码密钥（AES-128-CBC）解密配置后，将自身复制至 `%TEMP%\BinSat\dn110mploc.dll`，通过 COM 任务计划接口创建高度仿冒微软遥测的计划任务 `OneDrive Reporting Task-S-1-5-21-1025909648-4285204302-2845685589-1001`（周期调用 `rundll32.exe %TEMP%\BinSat\dn110mploc.dll,a4Strau`，时间窗口设为 `2021-01-01` 至 `2028-05-02`），随即执行 `cmd.exe /C ping 1.1.1.1 -n 1 -w 3000 > Nul & Del /f /q "<original_path>"` 延时 3 秒删除原始落盘副本。
  2. **第一阶段画像注册（`mopd=`）**：DLL 采集 CPU 型号、`RtlGetVersion` 系统版本、计算机名、硬件 ID 及**全量已安装软件清单**（以 `?` 分隔），按 `Name:<CPU>>Caption:<OS_Version>>V:###<ComputerName>-<HW_ID>######N1###1###<Software_List>` 拼接、PKCS/Null 填充并 AES-128-CBC 加密 + Base64 编码，以 `mopd=` 参数经 HTTPS POST 发送至 `https://reggyupdated[.]info/ZxStpliGBsfdutMawer/sIOklbgrTYULKcsdGBZxsfetmw`。
  3. **两阶段准入裁决与 Stage 5 模块拉取（`malp=`）**：若目标未通过后台筛选，C2 返回 `"finder"`（植入物每 1 秒重试轮询）；若获批，C2 返回 `"MFG?<value>"`（非零浮点数值触发二阶段）。植入物随即向 `.../lkhgBrPUyXbgIlErAStyilzsh/N1/SA` 发送 `malp=` 参数请求特定模块 `NuGetPackgingdunk.dll`（若响应带 `%PDF` 头则自动剥离前 10 字节），实际拉取 `ejtest.dll` 落盘至 `%TEMP%\Inititate\TermdyunkSyubtyqdz.dll`；该 Stage 5 植入物继续与 `exessupdate[.]info`（URI `/KECqHPncsDnNqmvrUQMkA/...`，使用 `|||N1|||N1` 分隔符）加密通信执行深度文件窃密与后续载荷投递。

![阶段 4 实景（报告原图）：Cyderes 绘制的 DoNot (APT-C-35) 15 步完整攻击链全景图，串联 RTF 地理围栏模板注入、三层 XOR Shellcode、OneDrive 伪装计划任务及条件式二阶段 DLL 下发](../assets/report_screenshots/p5_apt/www-cyderes-com-5e9a240228_357947ef.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段面对终端用户的文字弹窗（`OneDrive Reporting Task` 计划任务与 `ejtest.dll` 全程在后台静默运行）。

---

### 真实样本静态逆向与代码对抗特征

* **RTF 远程模板注入编码与地理围栏分发（Cyderes 逆向）**：
  * RTF Stream 522 `\*\template` 目的地包含 60 个十进制 Unicode 转义符（`\u104, \u116, \u116, \u112, ...`），解码后为 `hxxp[://]greezupdto[.]info/5IrzalAfHEUM9Tg6/5zbnrP5Dj2BLtwQm[.]php`。
  * 远端模板 VBA 含三个过程：`Document_Open`（调用 `ActiveDocument.Content.Delete` 擦除诱饵文本后调用主方法）、`xmsttxruylzhq`（依据 Win32/Win64 选择 `scxddptpffdfv` 或 `kmmrwjafwaaxbb`，通过 `ZwAllocateVirtualMemory` + `RtlMoveMemory` + `Internal_EnumUILanguages` 回调注入）及占位诱饵过程 `xyz`。
* **三层 Shellcode 解码与加密配置密钥（Cyderes 逆向）**：
  * **Layer 1**：FPU GetEIP（`fldpi` → `fnstenv` → `pop ebp`）+ 对偏移 `0x26` 起 `0x29A` 字节逐字节 `NOT` + `XOR 0x65`（等价 `XOR 0x9A`）。
  * **Layer 2 & 3**：PEB 模块枚举 + `ROR7` 函数哈希；检测 API 入口 `0xE8`/`0xE9`/`0xCC`/`0xEB` 字节实施反 Hook 跳过；对 `.ico` 执行 `NOT + XOR 0xCB`（等价 `XOR 0x34`），再执行 `XOR 0x57` 揭示 `.mp3` 与 `.doc` 地址。
  * **Stage 4 DLL (`dn110mploc.dll`) AES-128-CBC 密钥**：
    * Key: `AB BD 3A 7B 8C B2 B4 C6 AB C7 D9 09 E4 E5 C2 C1`
    * IV: `BB B3 44 58 95 B3 C7 E1 75 C6 E7 D6 D9 D5 BD DB`
    * 延时自删除命令：`cmd.exe /C ping 1.1.1.1 -n 1 -w 3000 > Nul & Del /f /q "<original_path>"`
  * **Stage 5 DLL (`ejtest.dll`) 跨行动复用 AES 密钥**：
    * Key: `32 A3 D5 97 6E 5A BC F5 C4 68 A8 24 69 E5 C7 91`
    * IV: `29 A9 B9 E9 E7 E5 E1 A3 A8 67 54 28 BC B7 A2 BE`
* **本地实样静态取证锚点**：
  * **Windows `PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc`（`a70af59cce28...`，`1,866,752` 字节）**：标准 OLE2 复合文档（魔数 `D0CF11E0`），字节流实测命中 `AutoOpen` 与 `Document_Open` 宏自动执行入口字符串及 `VBE7.DLL` 引用。
  * **Android `donot__fde7ca904d.apk`（`fde7ca904d9a...`，`616,911` 字节）**：未加壳单 DEX（`361,608` 字节），包名 `com.androidsys.app`，应用名与无障碍服务 `android:label`、`android:description` 同源引用 `@string/app_name`（`"Android Sys"`）；类经 `a.b`/`b.b.a.a` 混淆，`onPause` 与 `onBackPressed` 中调用 `setComponentEnabledSetting` 自禁用启动入口；Manifest 声明 24 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cyderes: Tracking DoNot (APT-C-35) Military Intrusion](https://www.cyderes.com/howler-cell/tracking-donot-apt-c-35-bangladesh-military-intrusion)
* **真实下载样本**：
  * **DoNot（APT-C-35）孟加拉空军卫星通信诱饵 `PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc`**：SHA-256：`a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0`（MalwareBazaar 来源池标签：`apt, doc, DoNot`） | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DoNot-APTC35-MilitaryDoc_a70af59cce28_a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DoNot-APTC35-MilitaryDoc_a70af59cce280f3b.doc`
  * **DoNot（APT-C-35）Android 系统伪装间谍样本 `com.androidsys.app`**：SHA-256：`fde7ca904d9ae72ea7e242ee31f7fbaee963937341ca2863d483300828a4c6e0` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/donot_fde7ca904d9ae72e.apk`
