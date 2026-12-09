# [sample] 银狐 ValleyRAT 2026-07 税务通知跨扩展名伪装镜像 Notice from Tax Departmen.dmg（实为 ISO-9660/UDF 内嵌 PE 实样 · 5823135e）

* **攻击类型**：其他用户行为诱骗（跨操作系统扩展名伪装容器投递与内嵌 PE 加载 / Initial Access / Defense Evasion）
* **活跃时间与地区**：2026-07-28 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`；ISO 主卷时间戳 `2026072800475700`） · 面向企业财务与高管 Windows 终端；具体受害地区、感染量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **原始交付名与伪装容器**：`Notice from Tax Departmen.dmg`（实测 `1,245,184` 字节；外层归档 ZIP SHA-256：`ca0abe96e0a491cda7f99d2af5235f90059e3246ca1ba8748e7ef6f24065481d`）；虽采用 `.dmg` 后缀且无 UDIF `koly` 尾块，但底层实为 `IMGBURN V2.5.8.0` 构建的混合 ISO-9660（偏移 `0x8001` 现 `CD001`，卷标 `Statement of Account`）与 UDF（`BEA01` / `NSR0`）光盘镜像，内部可见可执行程序 `2026 Statement of Account.exe`
  * **恶意家族与内嵌组件**：`ValleyRAT (SilverFox)`（依据原档案与 MalwareBazaar 情报归属）；镜像偏移 `935,936` 处嵌入 Windows PE（`MZ\x90\x00`），静态可见 `ADVAPI32.dll`、`WINHTTP.dll`、`WINTRUST.dll`、`Func_WinHttpOpen`、`Func_WinHttpConnect`、`Func_WinHttpGetIEProxyConfigForCurrentUser` 及 `Microsoft Root` 证书串（未含明文 C2 域名或 IP）
  * **SHA-256**：`5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT_(SilverFox)_5823135e1fae_5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT_(SilverFox)_5823135e1fae078b.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以英文税务稽查通知名义投递跨扩展名 `.dmg` 镜像

* **行为序列与强迫交互**：
  1. 攻击者以英文税务通知为幌子，投递名为 `Notice from Tax Departmen.dmg` 的跨格式伪装容器，定向诱骗企业财务及高管人员查收。
  2. 载体利用 `.dmg` 后缀规避邮件及安全网关对 `.iso` 光盘镜像的常规过滤策略，底层则按标准 ISO-9660/UDF 规范保留前 32 KB 全零系统区。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录攻击者以英文税务通知命名 `"Notice from Tax Departmen.dmg"` 投递诱饵文件，镜像内部卷标与内嵌文件名分别伪装为 `"Statement of Account"` 与 `"2026 Statement of Account.exe"`。

#### 阶段 2：诱导提取或挂载并呈现对账单可执行程序

* **行为序列与强迫交互**：
  1. 受害者借助归档或镜像工具解包/挂载该文件后，镜像内部呈现伪装为年度对账单的可执行体 `2026 Statement of Account.exe`，利用常见财务单据命名降低进一步核查意愿。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段附加弹窗或提示文案。

#### 阶段 3：触发内嵌 Windows PE 与代理感知 WinHTTP 通信

* **行为序列与强迫交互**：
  1. 运行内嵌 Windows PE 后，载荷依托 `WINHTTP.dll` 及系统代理查询接口建立隐藏网络通信栈，尝试穿透企业内网代理环境。
  2. 静态分析边界说明：容器底层结构及内嵌 PE 的 WinHTTP API 在字节层可核验，但样本未暴露硬编码明文 C2 域名或 IP，具体外联目标需在隔离环境动态还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`ValleyRAT` 终端接管与财务信息窃密

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属，激活后的 `ValleyRAT`（银狐 / Winos 4.0）进一步尝试对抗终端防护软件并建立远控驻留，针对财务系统与敏感凭据实施窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台容器魔数伪装与非功能性结构摘要（提取自本地实样 `5823135e...dmg`，`1,245,184` 字节）**：
  * **核心对抗原理**：利用文件名后缀（`.dmg`）与底层文件系统魔数（ISO-9660 `CD001` + UDF `BEA01`/`NSR0`）的跨平台错配制造解析盲区，使仅按扩展名分流或严格校验 UDIF `koly` 尾块的检测引擎跳过内嵌 Windows PE 载荷。

```text
Delivery Alias  : Notice from Tax Departmen.dmg (1,245,184 bytes, no UDIF koly trailer)
Actual Format   : Hybrid ISO-9660 (CD001 @ 0x8001) + UDF (BEA01 @ 0x9001, NSR0 @ 0x9801)
Builder & Label : AppID="IMGBURN V2.5.8.0", VolID="Statement of Account" (2026-07-28)
Embedded PE     : MZ\x90\x00 @ offset 935,936 ("2026 Statement of Account.exe")
Network/Crypto  : ADVAPI32.dll, WINTRUST.dll, Func_WinHttpOpen/Connect/GetIEProxyConfigForCurrentUser
```

* **防御缓解**：边界与终端静态门控应基于文件真实魔数而非扩展名调度解析器，对声称 `.dmg` 却匹配 ISO-9660/UDF 且内嵌 Windows PE 的跨平台伪装容器直接阻断；主机层应对由镜像提取或光驱盘符拉起的未签名 WinHTTP 进程实施外联隔离。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案及本地实样 `ValleyRAT_(SilverFox)_5823135e1fae078b.dmg` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b/](https://bazaar.abuse.ch/sample/5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b/)（来源池：`live_malwarebazaar`；原档案记录交付名 `Notice from Tax Departmen.dmg`）
  * **SHA-256**：`5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b`（加密归档 ZIP SHA-256：`ca0abe96e0a491cda7f99d2af5235f90059e3246ca1ba8748e7ef6f24065481d`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT_(SilverFox)_5823135e1fae_5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT_(SilverFox)_5823135e1fae078b.dmg`
  * **关联本地历史归档路径**：[5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b.dmg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5823135e1fae078b/5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b.dmg)；[5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5823135e1fae078b8bb4d256f6cb03140f04f4c8293103a5cb08e07535bfae2b.zip)
