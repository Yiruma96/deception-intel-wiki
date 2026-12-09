# [sample] ValleyRAT（银狐）2.60 MB 光盘映像侧载样本（z1020260831_921537_F4B82C6D3A19.img · LIBCARES-2.DLL 侧载与 MotW 绕过 · 284f42ee）

* **攻击类型**：其他用户行为诱骗（`.img` 光盘映像投递绕过 MotW 标记与同目录 DLL 侧载 / Disk Image Delivery + DLL Sideloading） · 借助 Windows 双击 `.img` 自动挂载为虚拟光驱脱离浏览器网络来源标记（MotW）的特性，在映像根目录捆绑伪装时间戳可执行体、未签名恶意 `LIBCARES-2.DLL` 及微软/第三方正版签名运行库，诱导双击运行后触发同目录 DLL 侧载并抑制系统安全通知
* **活跃时间与地区**：2026-08-31 首次捕获（MalwareBazaar 归档；ISO 卷标与制作时间戳 `20260831`） · 面向 Windows 桌面端与政企办公人群（同期亦见假询价单命名变体 `z3RFQ-20260820-4828_pdf.img`）；原始档案未披露具体感染数量与涉案金额
* **涉事软件与样本**：
  * **磁盘映像载体**：`z1020260831_921537_F4B82C6D3A19.img`（`2,609,152` 字节，约 `2.60 MB`，`PowerISO` 制作的 ISO-9660 映像，卷标 `20260831`）
  * **映像内部捆绑文件（核验自 ISO 根目录）**：
    * 启动器可执行体：`20260831.921537.F4B82C6D3A19.EXE`（`74,364` 字节，64 位无签名 PE，含 DNS 工具 `dig` 字符串并导入 `libcares-2.dll`）
    * 恶意侧载模块：`LIBCARES-2.DLL`（`1,507,840` 字节，64 位无签名 PE，含 WinHTTP 客户端逻辑及安全防护抑制配置字符串）
    * 同目录合法签名陪衬组件：`RESMONITOR.DLL`（`181,464` 字节，DigiCert 签发给 `WonderShare Limited`）、`MSVCP140.DLL`（`585,872` 字节）、`VCRUNTIME140.DLL`（`130,704` 字节）、`VCRUNTIME140_1.DLL`（`60,072` 字节，以上三项均携带 `Microsoft Corporation` 签名）
  * **恶意家族与归属标签**：`ValleyRAT`（银狐系）/ `ValleyRAT-IMG-Sideload`
  * **SHA-256**：`284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT-IMG-Sideload_284f42eea6c7_284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT-IMG-Sideload_284f42eea6c7ef57.img`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以光盘映像 `.img` 载体投递并剥离 MotW 安全约束

* **行为序列与强迫交互**：
  1. 攻击者以日期单据编号命名封装 `.img` 磁盘映像文件（如本案 `z1020260831_921537_F4B82C6D3A19.img`，同期亦见假询价单命名的 `z3RFQ-20260820-4828_pdf.img`）向目标投递。
  2. 受害者在 Windows 资源管理器双击 `.img` 后，系统将其自动挂载为独立虚拟光驱盘符；映像内部嵌套的文件不继承外层下载文件的 Mark-of-the-Web (MotW) 标记，从而减弱浏览器与系统层面的初筛提示。
* **真实诱骗原话 / 界面文案**：原文未披露前置即时通讯或邮件诱导话术（磁盘映像内部无额外诱骗文本弹窗）。

#### 阶段 2：虚拟盘符根目录混装启动器与合法签名运行库

* **行为序列与强迫交互**：
  1. 挂载后的虚拟光驱根目录内直接展示伪装为日期编码单据的可执行文件 `20260831.921537.F4B82C6D3A19.EXE`，并与 `LIBCARES-2.DLL`、`RESMONITOR.DLL` 及成套微软 VC++ 运行库（`MSVCP140.DLL`、`VCRUNTIME140.DLL`、`VCRUNTIME140_1.DLL`）平级存放。
  2. 上述 VC++ 运行库与 `RESMONITOR.DLL` 分别携带微软及 WonderShare 的真实数字签名，使目录整体观感接近常规便携软件运行包，降低用户直接查看目录时的怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：执行伪装程序触发 `LIBCARES-2.DLL` 侧载与防护抑制

* **行为序列与强迫交互**：
  1. 受害者双击运行 `20260831.921537.F4B82C6D3A19.EXE` 后，该程序按 Windows 默认 DLL 搜索顺序优先加载同目录下的未签名恶意 `LIBCARES-2.DLL`（1.50 MB）。
  2. 静态提取显示 `LIBCARES-2.DLL` 内置 WinHTTP 通信组件及系统防护削弱逻辑，涵盖对 Windows Defender 功能通知、Edge SmartScreen 筛选、系统更新访问及更新域名解析的篡改机制，并按 MalwareBazaar 情报归类用于植入 `ValleyRAT` 远控木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ISO-9660 映像结构与 PE 签名分布（核验自实样 `284f42ee...img`，2,609,152 字节）**：
  * **映像元数据**：前部扇区填充零字节以规避浅层魔数探测，第 16 扇区（偏移 `32,768`）起为标准 ISO-9660 主卷描述符（`CD001`），记录制作工具 `PowerISO` 与卷标 `20260831`。
  * **组件真伪分层**：主程序 `20260831.921537.F4B82C6D3A19.EXE`（含 `dig` 域名查询工具特征）与真正承载网络通信/防护干扰功能的 `LIBCARES-2.DLL` 均为 64 位无签名 PE；同目录的 `RESMONITOR.DLL` 与三份 VC++ 运行库则为合法厂商签名文件，用于构建运行环境掩护（核心机制属于虚拟光盘绕过来源标记与同目录 DLL 劫持加载两类手法）。
* **端侧防御与检测要点**：
  * 对来自邮件或即时通讯工具下载的 `.img`/`.iso` 挂载卷实施虚拟盘隔离策略，严控从新挂载可移动/虚拟光驱内直接启动未签名可执行体并加载同目录未签名 DLL。
  * 终端行为检测应对非系统目录加载的 `LIBCARES-2.DLL` 发起 WinHTTP 外联及修改安全中心/Defender/SmartScreen 策略的操作进行高危拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `ValleyRAT-IMG-Sideload_284f42eea6c7ef57.img` ISO 目录与 PE 静态解析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c/](https://bazaar.abuse.ch/sample/284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c/)
  * **SHA-256**：`284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT-IMG-Sideload_284f42eea6c7_284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT-IMG-Sideload_284f42eea6c7ef57.img`
