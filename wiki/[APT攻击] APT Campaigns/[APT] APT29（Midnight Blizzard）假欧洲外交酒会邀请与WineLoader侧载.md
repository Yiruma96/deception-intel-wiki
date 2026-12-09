# [APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载

* **攻击类型**：APT 国家级外交间谍行动（冒充欧洲外交部品酒会邀请鱼叉钓鱼 + 地理/时间条件过滤链接 + PowerPoint DLL 侧载 `GRAPELOADER` 加载器 + 改进型 `WINELOADER` 内存后门 + HTML 走私变体）
* **活跃时间与地区**：
  * **主行动周期**：2025 年 1 月起启动新一波攻击（Check Point Research 于 2025 年 4 月 15 日公开披露），紧接 2024 年 3 月品酒会 `WINELOADER` 行动约一年后展开；主要针对欧洲各国政府部门、外交机构（尤其是各国驻欧外交使团与外交部），并观察到面向中东地区驻外外交官的有限定向攻击。
  * **关联本地实样捕获时间**：`2024-03-02`（`wine.hta`）、`2024-06-11`（星号白字 XHTML 走私页）、`2024-12-05`（1.66 MB Firebase HTML 走私页）。
* **涉事软件与样本**：
  * **威胁组织**：俄罗斯对外情报局（SVR）关联组织 **`APT29`**（别名 `Midnight Blizzard`、`Cozy Bear`、`NOBELIUM`）。
  * **涉事伪装载体与合法被利用程序**：冒充欧洲某主要国家外交部的品酒会邀请电子邮件；下载归档 `wine.zip`（SHA-256：`653db3b63bb0e8c2db675cd047b737cefebb1c955bd99e7a93899e2144d34358`）；合法微软 PowerPoint 可执行程序 `wine.exe`（SHA-256：`420d20cddfaada4e96824a9184ac695800764961bad7654a6a6c3fe9b1b74b9a`）；VMware Tools 安装程序相关同名侧载目标 `vmtools.dll`。
  * **恶意组件与家族**：垃圾代码填充依赖库 `AppvIsvSubsystems64.dll`（SHA-256：`85484716a369b0bc2391b5f20cf11e4bd65497a34e7a275532b729573d6ef15e`、`78a810e47e288a6aff7ffbaf1f20144d2b317a1618bba840d42405cddc4cff41`）；初始阶段加载器 `GRAPELOADER`（`ppcore.dll`，SHA-256：`d931078b63d94726d4be5dc1a00324275b53b935b77d3eed1712461f0c180164`、`24c079b24851a5cc8f61565176bbf1157b9d5559c642e31139ab8d76bbb320f8`）；新版模块化后门 `WINELOADER`（`vmtools.dll`，SHA-256：`adfe0ef4ef181c4b19437100153e9fe7aed119f5049e5489a36692757460b9f8`）。
  * **钓鱼域名、下载 URL 与 C2**：
    * 钓鱼发信与下载域名：`bakenhof[.]com`（下载点 `hxxps://bakenhof[.]com/invb.php`）、`silry[.]com`（下载点 `hxxps://silry[.]com/inva.php`）。
    * C2 服务器：`https[:]//ophibre[.]com/blog.php`（`GRAPELOADER`）、`https[:]//bravecup[.]com/view.php`（新版 `WINELOADER`）。
  * **高危权限与反分析技术**：延迟导入（Delayed Imports）DLL 侧载、`NtProtectVirtualMemory` 内存属性动态切换（`PAGE_READWRITE` → `PAGE_NOACCESS` → `Sleep(10s)` → `PAGE_EXECUTE_READWRITE`）规避内存扫描、运行时 PE 解析与 DLL 脱钩（Unhooking）、使用后立即清零解密字符串缓冲区（反 FLOSS 提取）、注册表 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run\POWERPNT` 持久化。
  * **关联本地实样与样本总库路径**：
    * `wine.hta`（211,547 B，SHA-256 `1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc`）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT29_(Midnight_Blizzard_WINELOA_1c7593078f69_1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT29_(Midnight_Blizzard_WINELOA_1c7593078f69f642.hta`。
    * `ceb859610faa19dc898a4d2351e28c84.html`（1,665,453 B，SHA-256 `dcf48223af8bb423a0b6d4a366163b9308e9102764f0e188318a53f18d6abd25`）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/APT29_(NOBELIUM)_dcf48223af8b_dcf48223af8bb423a0b6d4a366163b9308e9102764f0e188318a53f18d6abd25.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/APT29_(NOBELIUM)_dcf48223af8bb423.html`。
    * `d5e1609876a258d6a1a9a4336bf0b3cc.html`（4,024 B，SHA-256 `268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c`）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/APT29-HTMLSmuggling_268061a244d5_268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/APT29-HTMLSmuggling_268061a244d56a53.html`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充欧洲外交部发送品酒外交活动邀请邮件

* **行为序列与强迫交互**：
  1. 2025 年 1 月起，APT29 注册并利用至少两个域名 `bakenhof[.]com` 与 `silry[.]com`，将发件人地址伪装为某欧洲主要国家外交部的特定公职人员，向欧洲各国政府、外交部及驻欧非欧洲国家大使馆的外交官发送外交活动邀请邮件。
  2. 邮件以「品酒会」「外交晚宴」「大使日程更新」等高度贴合外交社交礼仪的主题作为切入点；若第一轮投递未获点击，攻击者会连续发送多波后续跟进邮件以提高目标交互概率。
  3. 除直接外链下载外，APT29 在 2024 年还结合内嵌品酒会图片的 `wine.hta`（211 KB，本地实样 `1c759307`）、基于 `onmousemove` 触发星号解码的 4 KB XHTML 走私页（`268061a2`）以及集成 Firebase 遥测的 1.66 MB HTML 走私附件（`dcf48223`）作为辅助投递载体。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件真实主题原文（Check Point 捕获多波次样本）】**
> * `"Wine Event"`（英文直译：「品酒活动」）
> * `"Wine Testing Event"`（英文直译：「品酒测试活动」）
> * `"Wine tasting event (update date)"`（英文直译：「品酒会（日期更新）」）
> * `"For Ambassador’s Calendar"`（英文直译：「供大使日程安排参考」）
> * `"Diplomatic dinner"`（英文直译：「外交晚宴」）
>
> **【原文转述话术】**
> * 邮件冒充欧洲某主要国家外交部官员发出正式外交邀请，邀请收件人出席品酒会活动并点击邮件内嵌链接查看活动详情或确认受邀信息。

---

#### 阶段 2：地理/时间条件门控过滤与 `wine.zip` / HTML 走私载体投递

* **行为序列与强迫交互**：
  1. 受害者点击邮件中的钓鱼链接（指向发信同源域名，如 `hxxps://silry[.]com/inva.php` 或 `hxxps://bakenhof[.]com/invb.php`）。
  2. 服务端部署了严密的防扫描与反自动化分析过滤机制，仅当访问满足特定时间窗口或目标地理位置条件时，才响应下发恶意压缩包 `wine.zip`；其余非目标访问或安全沙箱探测一律被直接重定向至被冒充国家外交部的真实官方网站以掩人耳目。
  3. **关联 HTML 走私分支（本地实样 `268061a2` & `dcf48223`）**：
     * 在 `268061a2`（2024-06-11）XHTML 走私页中，页面正文字体设为纯白 `color:#fff` 并穿插 `*` 号，沙箱不移动鼠标时页面完全空白；真实 Windows 目标移动鼠标触发 `onmousemove` 并通过 `navigator.platform` 校验后，自动触发 `data:application/x-rar-compressed;base64,...` 下载 `06.06.2024.rar` 并插入 `1px×1px` 像素信标回传 `194[.]180[.]191[.]15`。
     * 在 `dcf48223`（2024-12-05）1.66 MB 走私页（标题 `dppy/attach.html`）中，脚本先查询 `api[.]ipify[.]org` 与 `ipinfo[.]io/json` 将受害者网络指纹上报至 `security-updater-default-rtdb[.]firebaseio[.]com/root[.]json`；若检测到 `Safari`/`iPhone` 移动端则重定向至 `hxxps://supportcdn[.]web[.]app/c/drsuna`，桌面端则构造 `application/x-cd-image` Blob 自动落盘 `dppy/empty.iso`。
* **真实诱骗原话 / 界面文案**：原文未披露下载页额外诱导弹窗文案；非目标访问跳转至正规外交部官网，目标访问则静默触发浏览器下载 `wine.zip` 或本地构造归档文件。

![阶段 2 实景（报告原图）：Check Point 披露的 APT29 假冒外交部邮件投递、`bakenhof[.]com` 条件过滤分流与 `wine.zip` 三文件 DLL 侧载感染全流程总览图](../assets/report_screenshots/p5_apt/research-checkpoint-com-c27be5bc94_a937f431.png)

---

#### 阶段 3：解压运行 `wine.exe`，延迟导入侧载 `GRAPELOADER` 并建立持久化

* **行为序列与强迫交互**：
  1. 受害者解压 `wine.zip`（内含合法 PowerPoint 可执行文件 `wine.exe` 以及两个隐藏属性的恶意 DLL：`AppvIsvSubsystems64.dll` 与 `ppcore.dll`）并双击运行 `wine.exe`。
  2. `wine.exe` 启动时加载填充大量无意义数学循环垃圾代码的依赖库 `AppvIsvSubsystems64.dll`，随后通过**延迟导入（Delayed Imports）**侧载 `ppcore.dll`（即 `GRAPELOADER`）并直接调用其导出函数 `PPMain`（而非 `DllEntryPoint`，借此规避 Windows 加载器锁限制；另一导出 `DllGetLCID` 仅含膨胀垃圾指令）。
  3. 每次调用 Windows API 或 NT API 前，`GRAPELOADER` 先对目标系统 DLL 执行**内存脱钩（UnhookDLL）**清除 EDR 钩子，再通过内存 PE 解析动态获取 API 地址；所有敏感字符串均采用「取加密字节块 → 专属算法解密 → 使用后立即 `ZeroMem` 清零」三段式处理，使 `FLOSS` 等自动提取工具彻底失效。
  4. `GRAPELOADER` 检查当前工作目录是否不为 `C:\Windows\System32`（避开 `rundll32.exe` 测试环境后），将下载目录中的 `wine (2).zip` 内容复制至 `C:\Users\User\AppData\Local\POWERPNT\`，并在注册表 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 下写入键名 `POWERPNT` 指向 `C:\Users\User\AppData\Local\POWERPNT\wine.exe` 实现开机自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面弹窗文案。

![阶段 3 实景（报告原图）：`GRAPELOADER` 反汇编代码视图，展示逐字符串独立解密、使用后立即 `ZeroMem` 清零、DLL 脱钩（`UnhookDLL`）及伪装 `CloseHandle` 干扰解析机制](../assets/report_screenshots/p5_apt/research-checkpoint-com-c27be5bc94_d04c9472.png)

---

#### 阶段 4：收集主机指纹轮询 C2、内存属性翻页规避扫描并部署新版 `WINELOADER`

* **行为序列与强迫交互**：
  1. 持久化完成后，`GRAPELOADER` 进入每 60 秒轮询一次的无限循环，采集 `UserName`、`ComputerName`、`ProcessName`、`ProcessPID` 并附带 64 字节硬编码活动版本标签 `e55c854d77279ed516579b91315783edd776ac0ff81ea4cc5b2b0811cf40aa63` 与系统时间随机数，伪装 Chrome 132.0.0.0 User-Agent 通过 HTTPS POST 发往 `https[:]//ophibre[.]com/blog.php`。
  2. 收到 C2 下发的未加密位置无关 Shellcode 后，`GRAPELOADER` 执行六步内存反扫描注入：以 `PAGE_READWRITE` 分配内存并写入 Shellcode → 调用 `NtProtectVirtualMemory` 改为 `PAGE_NOACCESS` 不可访问 → 创建挂起线程 `CreateThread(CREATE_SUSPENDED)` → `Sleep(10000)` 故意留出 10 秒让安全软件扫描不可读内存区 → 改回 `PAGE_EXECUTE_READWRITE` → `ResumeThread` 在纯内存中无文件执行下一阶段载荷。
  3. 结合编译时间戳与相同 Rich-PE 头特征，攻击链后期部署新版模块化后门 `WINELOADER`（`vmtools.dll`，含 964 个导出项 / 482 个不重复 RVA 导出函数以混淆真实入口 `Str_Wcscpy`，`.text` 节带 `RWX` 属性）。
  4. `Str_Wcscpy` 使用 256 字节硬编码 RC4 密钥解密核心模块后，采用与 `GRAPELOADER` 相同的三函数按需解密 + 即时清零机制避免明文驻留内存，采集 `IPAddress`、`ProcessName`、`UserName`、`ComputerName`、`ProcessPID`、`ProcessTokenElevationType` 并拼接随机长度填充后，以 RC4 加密通过 HTTPS GET 发往 `https[:]//bravecup[.]com/view.php`（携带异常矛盾的 `Windows NT 6.1` + `Edg/119.0.2151.25` User-Agent），长期驻留窃取外交涉密数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面提示。

![阶段 4 实景（报告原图）：`GRAPELOADER` 通过 `WinHttpOpen` / `WinHttpConnect` / `WinHttpOpenRequest` 向 `ophibre.com/blog.php` 发起 HTTPS POST 通信并在调用后逐项 `ZeroMem` 擦除解密字符串的反编译代码截图](../assets/report_screenshots/p5_apt/research-checkpoint-com-c27be5bc94_3fd1aab8.png)

---

### 真实样本静态逆向与代码对抗特征

1. **`GRAPELOADER` 与新版 `WINELOADER` 主机指纹采集结构体**
   * `GRAPELOADER`（`ppcore.dll`）向 `https[:]//ophibre[.]com/blog.php` 上报的结构体：
```c
struct CollectedEnvironmentInfo
{
    BYTE UserName[512];
    BYTE ComputerName[512];
    BYTE ProcessName[512];
    DWORD ProcessPID;
    BYTE HardcodedHexString[64]; // "e55c854d77279ed516579b91315783edd776ac0ff81ea4cc5b2b0811cf40aa63"
    DWORD GenRandNumFromSystemTime;
};
```
   * 新版 `WINELOADER`（`vmtools.dll`）RC4 加密后通过 HTTP GET 发送至 `https[:]//bravecup[.]com/view.php` 的结构体与异常 User-Agent：
```c
struct CollectedEnvironmentInfo
{
    WORD PaddingLength;
    BYTE PaddingBytes[PaddingLength];
    QWORD PossibleCampaignID;
    QWORD PossibleSessionID;
    BYTE IPAddress[14];
    BYTE ProcessName[512];
    BYTE UserName[512];
    BYTE ComputerName[30];
    DWORD ProcessPID;
    BYTE ProcessTokenElevationType;
    QWORD PollingInterval;
    BYTE RequestType;
    QWORD MessageLength;
    QWORD Unknown;
    QWORD PossibleModuleID;
    BYTE Message[MessageLength];
};
```
     * 异常请求头特征：`Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.2151.25 Safari/537.36 Edg/119.0.2151.25`（Windows 7 不支持 Edge 119）。
     * `WINELOADER` 硬编码 256 字节 RC4 密钥（Hex）：
       `6b67857ca8a21f6dcb30f855b320140b3ab1c7be4a1615a27bc63cba86412e43b7cbcb9135c91b3c1892bd12934b19f5698ca3695363f58a3fc53abdbc8188a1645278d0f5a568a33c1178cfe03cc942c45bf6b0e133df55475ef4385291ed2d8535aeaecd17ccb965417ac5fd622eaaa9a8ab72599f35dfe859b434a889af1e7d99c8204226737a487965bf0e6591cfcd2d70552ac37916eea90a227dda5f7e75285e682277c3751fb97ab6f023636dd090da79c5827410bfc6b020f6dc8937115b9b7291a28c67c745a188684f72b70dee97af82da581884c13e1200091d938eaf12523f4019d2dbddb5ae7e92d0730db71e441d8edb64df173ac7b96f6add`

2. **本地关联实样静态逆向细节**
   * **`wine.hta`（`1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc`，211,547 B）**：以 `<!DOCTYP` 开头（魔数 `3c21444f43545950`），包含 `<HTA:APPLICATION ID="WineEvent" APPLICATIONNAME="Data">` 与 `<meta http-equiv="X-UA-Compatible" content="IE=11">`；脚本部分使用 `_0x486a61`/`_0x12e9` 查表混淆 JScript，页面尾部内嵌带有 `width: 142px; height: 148.213px; float: right` 样式的 Base64 PNG 图像诱饵。
   * **NOBELIUM 1.66 MB HTML 走私页（`dcf48223af8bb423a0b6d4a366163b9308e9102764f0e188318a53f18d6abd25`，1,665,453 B）**：标题 `dppy/attach.html`，头部含 `<!-- saved from url=(0016)http://localhost -->` 与 `X-UA-Compatible: IE=11`，外联 `https://api[.]ipify[.]org?format=json`、`https://ipinfo[.]io/json` 与 Firebase 实时数据库 `https://security-updater-default-rtdb[.]firebaseio[.]com/root[.]json`；尾部通过 `blob = new Blob([bA], {type: "application/x-cd-image"}); saveAs(blob, "dppy/empty.iso");` 落盘 ISO 镜像，并对移动端分支跳转：
```javascript
if (pl.indexOf("Safari")!=-1 || pl.indexOf("iPhone")!=-1) { location.href = "https://supportcdn[.]web[.]app/c/drsuna"; }
```
   * **星号白字 XHTML 走私页（`268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c`，4,024 B）**：页面以白色字体 `style="color:#fff"` 隐藏穿插 `*` 号的 Base64 载荷，由 `onmousemove` 事件执行 `replaceAll('*','')` 后 `eval(atob(...))` 还原执行；内置 Windows 平台判断及动态插入 `style.width = 1px` 访问 `http://194[.]180[.]191[.]15/ods/...` 的像素信标。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Renewed APT29 Phishing Campaign Against European Diplomats - Check Point Research](https://research.checkpoint.com/2025/apt29-phishing-campaign)
* **真实下载样本**：
  * `APT29 (Midnight Blizzard / WINELOADER)` `wine.hta`（来源池：`live_malwarebazaar` · 首次捕获：`2024-03-02`）
    * 完整 SHA-256：`1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc`
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT29_(Midnight_Blizzard_WINELOA_1c7593078f69_1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT29_(Midnight_Blizzard_WINELOA_1c7593078f69f642.hta`
  * `APT29 (NOBELIUM)` `ceb859610faa19dc898a4d2351e28c84.html`（来源池：`live_malwarebazaar` · 首次捕获：`2024-12-05`）
    * 完整 SHA-256：`dcf48223af8bb423a0b6d4a366163b9308e9102764f0e188318a53f18d6abd25`
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/APT29_(NOBELIUM)_dcf48223af8b_dcf48223af8bb423a0b6d4a366163b9308e9102764f0e188318a53f18d6abd25.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/APT29_(NOBELIUM)_dcf48223af8bb423.html`
  * `APT29-HTMLSmuggling` `d5e1609876a258d6a1a9a4336bf0b3cc.html`（来源池：`live_malwarebazaar` · 首次捕获：`2024-06-11`）
    * 完整 SHA-256：`268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c`
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/APT29-HTMLSmuggling_268061a244d5_268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/APT29-HTMLSmuggling_268061a244d56a53.html`
