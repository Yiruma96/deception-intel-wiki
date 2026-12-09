# [sample] 俄 GRU APT28 诊断快捷方式 WindowsUpdateDiagnostic.xml.LNK（滥用 Windows 诊断索引 XML 实样）

* **攻击类型**：APT 定向鱼叉投递 · 滥用 Windows 系统内置诊断索引 XML 的恶意 LNK 快捷方式（无内嵌脚本命令目标）
* **活跃时间与地区**：2026-03-20（首次捕获/归档） · 归属关联俄罗斯总参谋部情报总局（GRU）下属 APT28（Forest Blizzard）活动序列 · 原文未披露具体受害国家、发案数量与感染量
* **涉事软件与样本**：伪装文件名 `WindowsUpdateDiagnostic.xml.LNK`（1,066 字节） · 目标指向系统内置诊断索引 `..\..\..\..\..\..\..\Windows\diagnostics\index\WindowsUpdateDiagnostic.xml`（本地路径 `C:\Windows\diagnostics\index\WindowsUpdateDiagnostic.xml`） · 归属家族 `APT28 (Forest Blizzard)` · 样本内嵌构造主机名 `workstat08` 与用户 SID `S-1-5-21-36506959-3032567584-731022457-1107` · 无外部 URL 或明文 C2 域名 · SHA-256：`54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT28_(Forest_Blizzard)_54c6c97c1349_54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT28_(Forest_Blizzard)_54c6c97c13496805.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统更新诊断快捷方式投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意快捷方式命名为 `WindowsUpdateDiagnostic.xml.LNK`（共 1,066 字节），伪装为 Windows 系统更新修复/诊断工具，通过定向鱼叉邮件或配对压缩归档投递至目标主机。
  2. 该 `.lnk` 快捷方式在目标参数中未直接写入 `cmd.exe`、`powershell.exe`、`mshta.exe` 或 `wscript.exe` 等常规脚本解释器，以规避基于脚本命令行特征的传统 LNK 静态检测规则。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导双击并借相对路径跳转触发系统诊断流程

* **行为序列与强迫交互**：
  1. 受害者双击打开伪装的系统更新诊断快捷方式 `WindowsUpdateDiagnostic.xml.LNK`。
  2. LNK 内部 `RELATIVE_PATH` 字段通过 7 层上级目录相对跳转（`..\..\..\..\..\..\..\Windows\diagnostics\index\WindowsUpdateDiagnostic.xml`），结合 `LinkInfo` 本地路径 `C:\Windows\diagnostics\index\WindowsUpdateDiagnostic.xml`，直接拉起 Windows 内置更新诊断索引 XML 流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：关联诊断组件/MSDT 上下文中的后续载荷激活（关联情报推断）

* **行为序列与强迫交互**：
  1. 根据父级归档事件（APT28 `GooseEgg` 等 Windows 诊断/MSDT 组件滥用战法）的外部情报关联，此类指向系统内置诊断索引 XML 的快捷方式通常配合周边劫持配置或诊断宿主进程（如 `msdt.exe`）上下文触发，在系统白进程执行环境中实现隐蔽载荷激活。
  2. 注：本单包实样仅包含 `WindowsUpdateDiagnostic.xml.LNK` 本体，其字节内未包含二阶段脚本、外联 URL 或载荷二进制，具体后续执行链依赖外部配对文件与主机侧运行环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **LNK 头结构与目标路径静态解析（实样 `54c6c97c...lnk`，1,066 字节）**：
  * 文件头魔数为 `4c 00 00 00 01 14 02 ...`（标准 Windows Shell Link Header），`LinkFlags` 为 `0x8b`（含 `HasLinkTargetIDList`、`HasLinkInfo`、`HasRelativePath`、`IsUnicode`），`ShowCommand` 为 `0x1`（`SW_SHOWNORMAL`）。
  * 内部关键明文与 UTF-16LE 字段实测如下：
```text
LinkInfo LocalBasePath : C:\Windows\diagnostics\index\WindowsUpdateDiagnostic.xml
StringData RELATIVE_PATH : ..\..\..\..\..\..\..\Windows\diagnostics\index\WindowsUpdateDiagnostic.xml
TrackerData MachineID    : workstat08
PropertyStore SID        : S-1-5-21-36506959-3032567584-731022457-1107
```
* **静态对抗特征**：
  * **无脚本目标规避**：LNK 目标未调用任何脚本或 LOLBin 下载命令，全程仅引用系统合法路径 `Windows\diagnostics\index\WindowsUpdateDiagnostic.xml`，且无内嵌网络 URL 或可读诱饵正文字串。
  * **多层相对路径跳转**：采用 7 级 `..\` 相对路径定位系统盘根目录下的 `Windows\diagnostics\index\`，确保在不同盘符或嵌套解压目录深度下仍可命中系统内置诊断索引。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态逆向直接整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] APT28 Forest Blizzard GooseEgg提权与恶意二维码劫持Signal关联设备.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT28_(Forest_Blizzard)_54c6c97c1349_54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT28_(Forest_Blizzard)_54c6c97c13496805.lnk`
