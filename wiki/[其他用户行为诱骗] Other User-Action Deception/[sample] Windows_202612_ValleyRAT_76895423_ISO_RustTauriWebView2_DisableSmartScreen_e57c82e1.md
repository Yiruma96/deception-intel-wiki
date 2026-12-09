# [sample] Windows 2026-12 ValleyRAT 3.25 MB 光盘映像 76895423.iso（正版签名 Rust WebView2 运行时侧载隐藏恶意 DLL 实样 · e57c82e1）

* **攻击类型**：其他用户行为诱骗 · ISO 光盘映像绕过来源标记与正版 Rust/WebView2 运行时同目录 DLL 侧载（Initial Access / Execution / Defense Evasion） · 借纯数字编号光盘映像诱导双击挂载以剥离网络来源标记（MotW），再利用持有有效商业代码签名的第三方 Rust/WebView2 程序加载同目录隐藏的未签名 `WebView2Loader.dll`
* **活跃时间与地区**：2026-12-01 首次捕获归档（MalwareBazaar 归档标签：`ValleyRAT`；映像内主程序编译时间戳 `2026-08-27`，侧载 DLL 编译时间戳 `2025-03-04`） · 面向 Windows 桌面端（原档案关联“银狐”系活动，未披露具体受害区域、感染数量与涉案金额）
* **涉事软件与样本**：
  * **光盘映像载体**：`76895423.iso`（标准 ISO-9660/Joliet 光盘映像，实测 `3,252,224` 字节，约 `3.25 MB`，第 16–17 扇区包含 `CD001` 主卷与 Joliet 卷描述符）
  * **映像内部捆绑双 PE（实测提取自 Joliet 根目录）**：
    * 合法签名宿主启动器：`76895423.exe`（偏移 `61,440`，`3,111,304` 字节，64 位 PE，SHA-256：`899b1c2a01b492ad961f4ac0d97169186817b48a2e321a2f8880d571d8ab764f`）。经离线字节与签名核验，该文件并非无签名自编译程序，而是**持有有效 Sectigo Authenticode 数字签名**（签发对象 `MAXTHON TECHNOLOGY LIMITED`，签发机构 `Sectigo Public Code Signing CA R36`，指纹 `84B10EF3ACC6F8E8DF40480420729346DBACC843`，有效期 `2024-07-12` 至 `2027-07-13`）的 `Nitro Runtime`（版本 `0.1.2`，基于 Rust `tao`/`wry` 封装，导入表显式依赖 `WebView2Loader.dll`，内含官方 WebView2 初始化参数 `--disable-features=msWebOOUI,msPdfOOUI,msSmartScreenProtection`、更新清单地址 `hxxps://aigw[.]mxfast[.]com/meta[.]json` 及构建路径 `/Users/jeff/.cargo/registry/...`）
    * 隐藏未签名侧载模块：`WebView2Loader.dll`（偏移 `3,174,400`，`77,824` 字节，64 位 PE，SHA-256：`f77fa215b52ab81bde740926e35ebc576dcb884035c24a0020582d18f8232853`）。在 ISO Joliet 目录项中标记为**隐藏属性（`flags=1`）**，**无数字签名（证书表为空）**，版本资源仿冒 `Microsoft Edge WebView2 Loader`，内部包含顺序十六进制伪 GUID（如 `{B1A2C3D4-5E6F-4071-8092-A1B2C3D4E5F6}`）及 `_RDATA` 节末尾 512 字节随机小写字母填充串，并导出标准 5 项 WebView2 加载器函数以供侧载劫持
  * **恶意家族**：`ValleyRAT`（银狐系，MalwareBazaar 归档标签与原档案家族归属）
  * **SHA-256**：`e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286`（原始压缩归档 SHA-256：`c902a9b875fd0eec15b45eb02e6d7a59d1e734f73bfda7df3e367e6beac4f972`，体积 `1,533,802` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT-TauriWebView2-ISO_e57c82e10365_e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT-TauriWebView2-ISO_e57c82e103653a56.iso`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：纯数字单据编号 `.iso` 投递与虚拟光驱挂载剥离 MotW

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者以纯数字单据/订单号样式命名光盘映像 `76895423.iso` 向目标用户投递。
  2. 受害者在 Windows 资源管理器双击 `.iso` 后，系统将其自动挂载为独立虚拟光驱盘符；映像内部嵌装的文件不继承外层下载文件的 Mark-of-the-Web (MotW) 来源标记，削弱浏览器与系统层面的初始拦截。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（提取自本地实样）】**
> * 磁盘映像与可执行文件名称：`"76895423.iso"` / `"76895423.exe"`（以纯数字编号仿冒业务单据或订单号）

#### 阶段 2：利用隐藏目录属性掩饰同目录未签名侧载库

* **行为序列与强迫交互**：
  1. 挂载后的虚拟光驱根目录直观展示 `76895423.exe`，而同目录下的未签名 `WebView2Loader.dll` 在 ISO Joliet 目录项中被设为隐藏属性（`flags=1`），在常规文件浏览器视图下不易引起注意。
  2. 主程序 `76895423.exe` 携带 `MAXTHON TECHNOLOGY LIMITED` 的有效 Sectigo 代码签名，借第三方正版软件信誉降低双击运行时的 SmartScreen 告警风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面弹窗或对话文案。

#### 阶段 3：执行正版签名程序触发 `WebView2Loader.dll` 侧载

* **行为序列与强迫交互**：
  1. 用户双击运行 `76895423.exe` 后，Windows 动态链接库加载器按默认同目录优先顺序加载隐藏的未签名 `WebView2Loader.dll`。
  2. 该伪造模块导出 `CreateCoreWebView2Environment` 等全部 5 个标准 WebView2Loader 接口符号以响应宿主导入表调用，从而借助合法签名的 Rust `wry`/WebView2 宿主外壳完成恶意代码加载（注：本地二进制核验纠正了原旧档案中主程序与 DLL 签名属性颠倒的记录，宿主内置的 `--disable-features=...msSmartScreenProtection` 实为正版 `Nitro Runtime` 的固有 WebView2 启动选项）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后续远控植入与静态边界

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 情报归因，侧载执行链最终用于向终端投放 `ValleyRAT` 远控木马以实施远程控制与屏幕监控。
  2. 静态分析边界说明：本轮仅对 ISO 卷结构与双 PE 二进制进行了离线解析与签名核验，未在运行环境中执行内部载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **对抗架构概念**：
  * **“正版签名白利用宿主 + ISO 隐藏未签名侧载库”组合**：利用 `.iso` 虚拟光驱剥离外层网络来源标记，并将持有有效商业代码签名的第三方 Rust/WebView2 运行时改名为纯数字单据号诱导点击，再搭配 ISO 目录隐藏属性封装无签名的仿冒 `WebView2Loader.dll` 实现白程序劫持加载。
  * **接口与元数据仿冒**：恶意 `WebView2Loader.dll` 复刻微软官方 5 项导出接口及版本属性，但内部常量节包含人工顺序构造的十六进制伪 GUID 与 512 字节字母填充区。
* **防御缓解措施**：
  * 对来自下载 `.iso`/`.img` 虚拟光驱的进程实施“同目录 DLL 签名一致性”校验：当带有商业数字签名的程序从可移动或虚拟光驱根目录加载无签名或签名方不符的 `WebView2Loader.dll` 时直接阻断。
  * 在容器静态检测阶段对包含隐藏属性（`flags=1`）动态库且主程序为纯数字随机命名的光盘映像进行重点隔离拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样 ISO 目录与 PE 静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286/](https://bazaar.abuse.ch/sample/e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286/)（来源池：`live_malwarebazaar`；首次捕获：`2026-12-01`；原始文件名：`76895423.iso`）
  * **完整 SHA-256**：`e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286`（原始压缩归档 SHA-256：`c902a9b875fd0eec15b45eb02e6d7a59d1e734f73bfda7df3e367e6beac4f972`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT-TauriWebView2-ISO_e57c82e10365_e57c82e103653a566c81c20d5114827ed5c5a5e9ac533b4c09bda1783997a286.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT-TauriWebView2-ISO_e57c82e103653a56.iso`
