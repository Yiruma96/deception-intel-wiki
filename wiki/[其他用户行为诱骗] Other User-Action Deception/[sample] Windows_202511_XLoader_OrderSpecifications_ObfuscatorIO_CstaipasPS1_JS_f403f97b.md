# [sample] XLoader 外贸订单规格书 Hex 查找表混淆 JScript 投递样本（Order_Specifications_pdf.js · 160 KB 控制流混淆与外联 Protected_Script.ps1 · f403f97b）

* **攻击类型**：其他用户行为诱骗（Windows WSH JScript 伪 PDF 双扩展名投递 + `javascript-obfuscator` 十六进制字典与控制流平坦化混淆 / Masqueraded JScript Dropper + Control-Flow Obfuscation） · 以“订单规格书 PDF”命名诱饵脚本 `Order_Specifications_pdf.js`（`159,953` 字节），利用系统默认隐藏扩展名诱导双击触发 `wscript.exe`；脚本全篇采用高强度十六进制映射字典与自保护正则校验混淆，解码后从外部站点拉取 `Protected_Script.ps1` 落盘 `C:\Temp\` 并调用绕过执行策略的无配置 PowerShell 加载执行
* **活跃时间与地区**：2025-11-24 首次捕获（MalwareBazaar 归档） · 面向外贸业务人员及 Windows 桌面用户（下载端点指向 `.pt` 顶级域名 `cstaipas[.]pt`）；实际受害地区分布、感染规模与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：
  * **诱饵脚本文件名**：`Order_Specifications_pdf.js`（原档案记录原始文件名；`159,953` 字节纯文本 JScript，首部为 `function _0x5a36()` 十六进制字典函数）
  * **二阶段外部端点与本地落盘路径（已去活）**：`hxxps://cstaipas[.]pt/encrypt/Protected_Script[.]ps1` -> 目标目录 `C:\Temp\`（`.ps1` 文件，远端二阶段脚本未包含于本地归档内）
  * **恶意家族与归属标签**：`XLoader-HexObf-JS`（原档案归类为 `XLoader` / `FormBook` 后继家族；注：本地 `.js` 仅含一段式外联投递脚本，家族归属源自原档案记录）
  * **SHA-256**：`f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XLoader-HexObf-JS_f403f97b712e_f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XLoader-HexObf-JS_f403f97b712e31ae.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以“订单规格书”伪 PDF 双扩展名 `.js` 诱导双击触发 WSH 宿主

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将 `159,953` 字节恶意脚本命名为 `Order_Specifications_pdf.js`，借助“订单规格书”业务主题与 `_pdf` 命名障眼法伪装成常见文档附件。
  2. 用户双击打开时，Windows 默认交由 Windows Script Host（`wscript.exe`）静默解释执行，全程不呈现文档阅读界面或密码输入窗体。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"Order_Specifications_pdf.js"`（英语：“订单规格书_pdf.js”）

#### 阶段 2：运行高强度十六进制字典混淆体并执行反篡改自检

* **行为序列与强迫交互**：
  1. 脚本入口先初始化包含 `1,202` 个条目的字符串数组与十六进制偏移字典函数 `_0x5a36()`，并执行自保正则 `(((.+)+)+)+$` 检测代码格式是否被美化或人工修改。
  2. 运行时经由多层控制流平坦化调度器及 `fromCharCode` 动态还原被拆分隐藏的 `ActiveXObject` 与对象调用键名，规避静态关键词扫描。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：下载远端 `Protected_Script.ps1` 并绕过策略启动 PowerShell 加载二阶段载荷

* **行为序列与强迫交互**：
  1. 解码后的脚本逻辑实例化 `Scripting.FileSystemObject` 校验并准备临时目录 `C:\Temp\`，同时通过 HTTP `GET` 请求从 `hxxps://cstaipas[.]pt/encrypt/Protected_Script[.]ps1` 获取 `responseText` 脚本文本写入本地 `.ps1` 文件（`CreateTextFile`）。
  2. 随后实例化 `WScript.Shell` 并调用 `.Run(...)` 拼接 `powershell.exe -nop -ep bypass -file "` 命令无配置绕过执行策略运行二阶段脚本；依据原档案记录，后续用于在内存中加载 `XLoader` 窃取表单提交与终端保存凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高熵混淆结构与字符表特征（实样 `f403f97b...js`，159,953 字节）**：
  * **字典与数组结构**：首部以 `function _0x5a36()` 定义十六进制键值映射表（如 `_0xbfa3c5:0x3e3`），内置 `1,202` 项混淆字符串表及反格式化正则 `(((.+)+)+)+$`；尾部含立即执行字符串解密器 `_0x1e26()`。
  * **静态可提取关键明文符号（已去活并略去执行体）**：

```text
[Obfuscator Header Pattern]
function _0x5a36(){var _0xf06830={_0xbfa3c5:0x3e3,_0x43b21c:0x2f5,...}}

[Extracted String-Table Indicators (1,202 entries)]
- downloadUrl   : hxxps://cstaipas[.]pt/encrypt/Protected_Script[.]ps1
- tempDir / Ext : C:\Temp\  |  .ps1
- COM Objects   : Scripting.FileSystemObject  |  WScript.Shell  |  ActiveXObject
- Exec Prefix   : powershell.exe -nop -ep bypass -file "
- Self-Defend   : (((.+)+)+)+$
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `XLoader-HexObf-JS_f403f97b712e31ae.js` 静态解析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e/](https://bazaar.abuse.ch/sample/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e/)（来源池：`live_malwarebazaar`；原档案记录原始文件名 `Order_Specifications_pdf.js`）
  * **SHA-256**：`f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XLoader-HexObf-JS_f403f97b712e_f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XLoader-HexObf-JS_f403f97b712e31ae.js`
  * **关联本地历史归档路径**：[f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f403f97b712e31ae/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.js)；[f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f403f97b712e31aea525adb844e37853c032178bfdaeca5e2ab3ee7ffb07748e.zip)
