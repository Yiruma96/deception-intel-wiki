# [sample] Windows 2026-11 AveMaria / WarzoneRAT 工程化加载器 `PS Secure Loader v2`：AES-CBC 校验与无文件 ScriptBlock 实样（b8219fa8）

* **攻击类型**：其他用户行为诱骗 · 工程化多阶段 PowerShell 内存加载器（Base64 解码 + AES-256-CBC 解密 + SHA-256 完整性校验 + GZip 解压 + `ScriptBlock` 无文件执行）（Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-18 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`） · 面向 Windows 企业与桌面终端；具体波及地区、发案数与涉案金额未披露
* **涉事软件与样本**：原档案记录交付文件名 `b8219fa87e29f0e6.ps1`（Windows PowerShell 脚本，实测 `111` 行、`216,080` 字节） · 恶意家族情报标注 `AveMariaRAT (WarzoneRAT)`（注：实际载荷被强加密封装于 AES-CBC 密文块中） · 加载器内部标识：`# PS Secure Loader v2 - Layered Engine`、内嵌加密块 `$P`（`212,568` 字符 Base64，对应 `159,424` 字节密文）、`$K`（`32` 字节密钥）、`$V`（`16` 字节 IV）、`$H`（`32` 字节压缩态 SHA-256 摘要），调用 `[ScriptBlock]::Create($plain)` 执行；无硬编码明文 URL 与图形界面弹窗 · 样本 SHA-256：`b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b`（MD5：`130588a6d35252ecf57e62034e026340`；加密归档 ZIP SHA-256：`7ca0e44dff956f9318e2f8aa2bbb4540ecfbc109805ae2736142a311e08ecf8b`，MD5：`177a6b54ebc523aa732a5122efbb95ff`，体积 `162,810` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AveMariaRAT_(WarzoneRAT)_b8219fa87e29_b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AveMariaRAT_(WarzoneRAT)_b8219fa87e29f0e6.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置社工投递触发白盒工程风加载器启动

* **行为序列与强迫交互**：
  1. 依据原档案分析，该 `.ps1` 脚本通常由前置社工文档或恶意命令交互投递链落地并触发执行。
  2. 脚本源码摒弃传统随机乱码混淆，顶部保留工整的软件工程式注释头与严格模式配置（`Set-StrictMode -Version Latest`），将内嵌 `159,424` 字节密文、密钥、IV 与摘要分别存放在 `$P`、`$K`、`$V`、`$H` 四个 here-string 变量中，磁盘明文不含 PE 文件头或恶意域名。
* **真实诱骗原话 / 界面文案**：

> **【脚本源码伪装工程注释与控制台输出提示（提取自本地 `.ps1` 实样）】**
> * 头部注释：`"# PS Secure Loader v2 - Layered Engine | Pipeline (runtime): B64 -> AES-CBC/PKCS7 -> GZip -> ScriptBlock | Integrity: SHA-256 over the COMPRESSED plaintext (pre-decompress)"`
> * 运行进度回显：`"[1/5] Decoding embedded material..."` -> `"[2/5] AES-CBC decrypt..."` -> `"[3/5] Verifying SHA-256 (pre-decompress)..."` -> `"[4/5] GZip expand..."` -> `"[5/5] Executing ScriptBlock..."` -> `"[+] Done."`（本样本为后台无文件加载器，不含面对最终用户的钓鱼登录框或假系统弹窗）

#### 阶段 2：Base64 解码、AES-CBC 解密与解压前完整性校验

* **行为序列与强迫交互**：
  1. 加载器调用 `ConvertFrom-B64` 解码内嵌材料（含 URL-safe Base64 字符替换与补齐），随后借助 `Decrypt-AesCbc` 以 AES-256-CBC / PKCS7 模式解密 `$P` 得到压缩态明文字节流。
  2. 解压前通过 `Test-Sha256` 执行常量时间逐字节异或比对校验摘要 `$H`；若校验失败则抛出 `'Integrity check failed: wrong key/IV or corrupted payload.'` 并终止，防止分析人员篡改密文或破坏解码链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：GZip 内存解压与 `ScriptBlock` 无文件执行

* **行为序列与强迫交互**：
  1. 校验通过后，脚本调用 `Expand-GzipBytes` 在内存流中完成 GZip 解压还原二阶段明文脚本 `$plain`，全程不写入二阶段脚本到磁盘。
  2. 随后通过 `[ScriptBlock]::Create($plain)` 动态编译并执行 `& $sb` 触发无文件载荷运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报标注的下游远控窃密归属及静态边界

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归因，解密后的无文件载荷最终部署 `AveMariaRAT`（`WarzoneRAT`），内置 Chrome/Firefox/Edge/Outlook/Foxmail 等客户端凭据窃取与 UAC 绕过、远控能力。
  2. 静态边界说明：外层加载器仅包含加密/校验/解压通用框架，实际远控与 C2 通信完全封装于 `$P` 的 `159,424` 字节 AES-CBC 密文之内，静态字节扫描无法直接读取内部 C2 或窃密逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **非可执行分层流水线结构摘要（提取自 `AveMariaRAT_(WarzoneRAT)_b8219fa87e29f0e6.ps1`，`111` 行 / `216,080` 字节）**：

```text
Header Comment : # PS Secure Loader v2 - Layered Engine (B64 -> AES-CBC/PKCS7 -> GZip -> ScriptBlock)
Embedded Blobs : $P (212,568 B64 chars -> 159,424 B Cipher), $K (32 B Key), $V (16 B IV), $H (32 B SHA-256)
Pipeline Stages: ConvertFrom-B64 -> Decrypt-AesCbc -> Test-Sha256 (Pre-Decompress) -> Expand-GzipBytes
In-Memory Exec : [ScriptBlock]::Create($plain) -> & $sb
```

* **静态对抗机理与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：以清晰规范的工程化代码风格代替高熵乱码混淆，利用标准 AES-256-CBC 加密与 GZip 压缩屏蔽二阶段明文特征，并加入解压前 SHA-256 校验与 `[ScriptBlock]::Create` 无文件执行规避磁盘静态查杀。
  * **防御缓解措施**：静态检测脚本时需重点识别“超长 Base64 密文块 + `Aes::Create()` + `GZipStream` + `[ScriptBlock]::Create`”的标准加密加载器组合模式；终端侧依赖 AMSI 监控动态编译前的解密明文与 PowerShell 异常外联/进程注入行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本归档记录及本地落盘 `.ps1` 实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b/](https://bazaar.abuse.ch/sample/b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b/)（来源池：`live_malwarebazaar` · 原档案记录交付名：`b8219fa87e29f0e6.ps1`）
  * **完整 SHA-256 与校验**：解包 `.ps1` SHA-256 `b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b`（MD5：`130588a6d35252ecf57e62034e026340`，`216,080` 字节）；原始加密归档 ZIP SHA-256 `7ca0e44dff956f9318e2f8aa2bbb4540ecfbc109805ae2736142a311e08ecf8b`（MD5：`177a6b54ebc523aa732a5122efbb95ff`，`162,810` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AveMariaRAT_(WarzoneRAT)_b8219fa87e29_b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AveMariaRAT_(WarzoneRAT)_b8219fa87e29f0e6.ps1`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b8219fa87e29f0e6\b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.ps1`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b8219fa87e29f0e6\b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.zip`
