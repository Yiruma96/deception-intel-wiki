# [sample] 伊朗 OilRig（APT34）2024-02 土耳其政变主题宏表格 de askeri darbe.xls（Base64 PowerShell 宏与博客注释残留实样）

* **攻击类型**：APT 定向鱼叉攻击 · 地缘政治热点主题 OLE2 Excel 恶意宏投递（宏调用 `WScript.Shell` 执行 Base64 编码 PowerShell 载荷）
* **活跃时间与地区**：2024-02-27（首次捕获/归档） · 中东及土耳其相关区域（归属伊朗国家背景组织 OilRig / APT34 / Helix Kitten，针对区域政企与研究人员） · 原文未披露具体发案数、感染量或受害机构名单
* **涉事软件与样本**：诱饵表格 `de askeri darbe.xls`（土耳其语意为“军事政变”，OLE2 格式，`169,472` 字节 / `169 KB`） · 威胁组织/家族标签 `OilRig`（`OilRig-Macro-XLS` / `APT34` / `Helix Kitten`） · 宏流位置 `_VBA_PROJECT_CUR` / `ThisWorkbook`（`Workbook_Open`） · 执行组件 `WScript.Shell`、`powershell`（`FromBase64String`） · 源码残留注释 `source code from hxxps://www[.]fireeye[.]com/blog/threat-research/2016/05/targeted_attacksaga[.]html` · 关联事件 `[[[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门]]` · SHA-256：`0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/OilRig-Macro-XLS_0b40f68217e0_0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/OilRig-Macro-XLS_0b40f68217e04082.xls`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：中东地缘政治热点主题鱼叉投递

* **行为序列与强迫交互**：
  1. 伊朗国家背景组织 `OilRig`（APT34 / Helix Kitten）紧跟中东地缘政治热点，将 169 KB 传统 OLE2 `.xls` 工作簿命名为土耳其语时政诱饵 `de askeri darbe.xls`（意为“军事政变”）。
  2. 攻击者将该热点情报表格定向投递给区域政企人员或安全/地缘政治研究人员，诱使收件人打开文件查看内容。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `"de askeri darbe.xls"`（土耳其语：“关于军事政变 / 军事政变”；原文未披露邮件正文或工作表内文字诱饵）

#### 阶段 2：诱导打开并启用宏触发 `WScript.Shell`

* **行为序列与强迫交互**：
  1. 受害者使用 Microsoft Excel 打开 `de askeri darbe.xls` 并允许宏运行后，文档借助 `ThisWorkbook` 中基于 `Workbook_Open` 的宏执行链调用 `CreateObject("WScript.Shell")`。（注：因 VBA 宏工程在 OLE2 内以压缩流存储，原始字节串提取直接验证了 `WScript.Shell` 与 PowerShell 执行串，具体自动触发入口以压缩 VBA 流完全解压为准。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：执行内联 Base64 UTF-8 解码 PowerShell 并部署后门

* **行为序列与强迫交互**：
  1. `WScript.Shell` 拉起内联 PowerShell 指令，使用 `[System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String(...))` 在内存中解码并运行编码载荷。
  2. 进而落地并建立 `OilRig` 持久化后门与侦察通道，对受害终端开展长期情报窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2 宏流（`_VBA_PROJECT_CUR`）核心执行片段与注释残留（实样 `0b40f682...xls`，`169,472` 字节）**：
```vbscript
' source code from hxxps://www[.]fireeye[.]com/blog/threat-research/2016/05/targeted_attacksaga[.]html
Workbook_Open
CreateObject("WScript.Shell")
powershell "&{$f=[System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String(...
```
* **逆向取证与对抗特征要点**：
  * **公开博客源码直接复用**：宏流中保留了开发者直接抄录安全厂商 FireEye 2016 年研究博客的源码注释（实样原生字节串中该注释末尾带有多余字母 `L`，即 `...targeted_attacksaga[.]htmlL`，属于公开博客源码注释残留而非恶意 C2 通信域名），说明即便是国家级 APT 组织也会直接复用公开披露的宏执行模板并快速换装热点时政诱饵投递。
  * **压缩 VBA 流与内存解码**：VBA 宏以压缩流形式藏匿于 OLE2 `_VBA_PROJECT_CUR` 存储中，且 PowerShell 载荷经 Base64 与 UTF-8 转换在内存解码，规避明文命令审计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于原样本归档记录及本地实样静态取证整理，关联事件档案 `wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · 完整 SHA-256：`0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/OilRig-Macro-XLS_0b40f68217e0_0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/OilRig-Macro-XLS_0b40f68217e04082.xls`
  * 语料库离线归档路径：[0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.xls](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0b40f68217e04082/0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.xls)、[0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.zip)
