# [sample] Windows_202304_QakBot_NequeOne_296MB_CalvinHobbesWikiPadding_VBS_c1a4c4ed（2.97 MB 维基百科文本稀释型 OneNote 内嵌伪 Azure MSI 载荷）

* **攻击类型**：Windows OneNote 恶意载体投递（OneNote Text-Padding Evasion · 仿冒 Microsoft Azure 签名保护诱导双击触发内嵌 MSI 安装器）
* **活跃时间与地区**：2023-04-24（MalwareBazaar 首次捕获） · 具体受害地区、感染数量与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：伪装载体 `Neque.one`（MS-ONESTORE `.one` 容器，2,968,940 字节 ≈ 2.97 MB；注：原文件名标记 `296MB` 系漏写 `2.96 MB` 小数点） · 恶意家族 `QakBot`（情报标签 `1682330454, BB25, one, Qakbot, Quakbot`，`QakBot-OneNote-WikiPadding`） · 内嵌安装包：`Z:\pdf\msi\5.msi`（OLE/MSI 安装器，Advanced Installer 构建，`ProductName: "Microsoft Azure"`，`ProductCode: {6F2B0DF6-4010-4F62-BA54-CAFC72ACC942}`，内置 `aicustact.dll`、`Prereq.dll`、3 个 PE 段及 `<script language="vbscript">`/`javascript` 自定义动作脚本） · 实样 SHA-256：`c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9`（MD5：`77079f381ac044ad7a3df18607657f74`） · 原始加密归档 SHA-256：`da3abc55201b019b0a5eeb91029ba5875193bde0438cdbe621502e659f78871d` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QakBot-OneNote-WikiPadding_c1a4c4ed2d09_c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QakBot-OneNote-WikiPadding_c1a4c4ed2d090893.one`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：大段良性维基文本稀释掩护投递 `Neque.one`

* **行为序列与强迫交互**：
  1. 攻击者通过邮件渠道投递 `Neque.one`（2,968,940 字节），在 `.one` 文件底层大量填充美国连环漫画《卡尔文与霍布斯（*Calvin and Hobbes*）》的英文维基百科长篇正文（反复出现 `Calvin and Hobbes` 词条段落），借此降低文件整体熵值并干扰邮件网关文本启发式过滤。
* **真实诱骗原话 / 界面文案**：原文未披露邮件投递正文话术。

#### 阶段 2：Azure 云安全签名伪装与“Open”按钮诱导双击

* **行为序列与强迫交互**：
  1. 受害者打开 `Neque.one` 后，页面展示仿冒 `Microsoft Azure` 云安全签名保护的提示界面，要求用户双击伪造的 `"Open"` 按钮以查看受保护文档内容。
  2. 表面伪装按钮实则覆盖于内嵌的伪造微软安装器包 `5.msi` 之上。
* **真实诱骗原话 / 界面文案**：

> **【OneNote 页面伪装云保护提示语（UTF-16LE 实测提取）】**
> * `"Azure"`
> * `"This document is protected by the Microsoft Azure cloud security signature"`（本文档受 Microsoft Azure 云安全签名保护）
> * `"Double-Click the \"Open\" button to view the document"`（双击“打开”按钮以查看文档）

#### 阶段 3：触发内嵌 MSI 安装器执行脚本与二进制载荷

* **行为序列与强迫交互**：
  1. 用户双击“Open”并确认执行内嵌对象后，Windows Installer（`msiexec.exe`）加载伪装产品名为 `Microsoft Azure` 的 `5.msi` 安装包。
  2. 安装包内置 Advanced Installer 自定义动作组件（`aicustact.dll`、`Prereq.dll`）、混淆 VBScript/JavaScript 脚本块以及 `attrib.exe -r`、`timeout.exe 5` 等文件属性调整与延时动作，逐级释放内置 PE 模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装界面具体话术。

#### 阶段 4：落地植入 `QakBot` 窃取企业凭据与邮件会话

* **行为序列与强迫交互**：
  1. 安装器释放的可执行模块在主机静默驻留并衔接 `QakBot` 核心载荷，用于窃取浏览器登录凭据、企业邮箱往来记录及网银会话数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **维基长文本对抗稀释与内嵌 MSI 元数据实证（实测提取自 `c1a4c4ed...one`，2,968,940 字节）**：
  * 经本地二进制全量核验确认，该样本同时包含 **维基百科英文正文填充**（`Calvin` 出现 54 次）与 **OLE/MSI 安装器结构**（`Z:\pdf\msi\5.msi`，内含 3 个 `MZ` PE 段及内嵌混淆脚本），此前早期清单与粗略抽取分别遗漏了 MSI 细节或维基填充正文，实际均并存于同一 `.one` 容器内：
```text
Container Magic  : e4525c7b8cd8a74daeb15378d02996d3 (MS-ONESTORE .one, 2,968,940 B)
Entropy Padding  : English Wikipedia "Calvin and Hobbes" article segments
Embedded OLE/MSI : Z:\pdf\msi\5.msi (ProductName: "Microsoft Azure", AI_TRIAL_M)
                   ProductCode: {6F2B0DF6-4010-4F62-BA54-CAFC72ACC942}
Custom Actions   : <script language="vbscript"> + <script language="javascript"> + aicustact.dll / Prereq.dll
                   %%SystemRoot%%\System32\attrib.exe -r "%s" ; %%SystemRoot%%\System32\timeout.exe 5
Embedded PEs     : 3 PE stubs (offsets 561,716 / 1,498,164 / 2,118,196)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地 OneNote 样本的静态分析档案）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（标签：`1682330454, BB25, one, Qakbot, Quakbot`；原始样本名 `Neque.one`；捕获日期 `2023-04-24`）
  * **SHA-256（实样）**：`c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9`（MD5：`77079f381ac044ad7a3df18607657f74`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QakBot-OneNote-WikiPadding_c1a4c4ed2d09_c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QakBot-OneNote-WikiPadding_c1a4c4ed2d090893.one`
  * **本地历史归档样本路径**：[c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c1a4c4ed2d090893/c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one)
