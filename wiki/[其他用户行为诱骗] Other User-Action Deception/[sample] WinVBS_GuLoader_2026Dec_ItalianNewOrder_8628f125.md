# [sample] WinVBS_GuLoader_2026Dec_ItalianNewOrder_8628f125（2026-12-05 GuLoader 意大利外贸新订单混淆脚本 `nuovo-ordine-000192884.vbs`）

* **攻击类型**：其他用户行为诱骗 · 商贸单据命名伪装、文本填充混淆与注册表暂存远程脚本加载（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-05（MalwareBazaar 归档首次捕获时间，与同源土耳其语样本 `1eb7e8a3` 同日投递） · 面向意大利语外贸采购业务场景 · 具体感染量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **样本文件名与形态**：MalwareBazaar 原始交付文件名 `nuovo-ordine-000192884.vbs`（意大利语“新订单-000192884”，混淆明文 VBScript，体积 `56,944` 字节 / `348` 行）
  * **恶意家族与伪造签名**：情报归属家族 `GuLoader`；尾部附带伪造 Authenticode 签名块（证书主题 `CN=aegophony, OU=Studworks Sanktioneres, O=aegophony, C=FR`）
  * **远程载荷 URL（已去活）与注册表锚点**：`hxxp://108[.]59[.]0[.]53/Alcyonium[.]xsn`；临时注册表键 `HKCU:\Presubsistent\Adfrdsmnsterets`（值名 `Dronningborg`）
  * **SHA-256**：`8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24`（归档 ZIP SHA-256：`ee3f759fcf0ca967c4a496ebd926ba28ef3dcd46e268736e9334e5a54d7e197c`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader_8628f1255210_8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader_8628f12552107ee2.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：意大利语外贸新订单附件伪装与文本填充对抗

* **行为序列与强迫交互**：
  1. 攻击者将外层加载器伪装为意大利语采购订单附件 `nuovo-ordine-000192884.vbs`，诱使外贸接单人员双击运行。
  2. 脚本正文穿插大量丹麦语/挪威语风格词典填充注释与无意义数学/时间函数调用，并在文件末尾附加 `'' SIG ''` 伪数字签名块，以降低静态特征识别率。
* **真实诱骗原话 / 界面文案**：原文未披露外层投递邮件正文与对话诱导话术（脚本内不含用户可见弹窗、密码框或 UAC 提权提示）。

#### 阶段 2：步长拆字解码与进程环境变量管道注入 PowerShell

* **行为序列与强迫交互**：
  1. 脚本先将内嵌 `Reprokopisters` 变量中的占位串 `"Caps"` 批量替换为 `"o"`，还原出 `7,047` 字符的二阶段混淆 PowerShell 代码。
  2. 随后调用自解码函数 `Unobservantness`（自第 15 字符起每 5 位取 1 字符）解出 `%WINDIR%`、`%PROCESSOR_ARCHITECTURE%`、对应的 `SysWOW64` 或 `System32` 下 `powershell.exe` 路径，以及管道指令 `%comspec% /q /v:on /c echo ^%Afladskrmmere^% | !Lagomyidae! -`。
  3. 攻击者将 PowerShell 代码与解释器路径分别写入进程环境变量 `Afladskrmmere` 与 `Lagomyidae`，通过动态 `execute` 拼接 `WScript.Shell.Run(..., 0)` 隐蔽启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`ServerXMLHTTP` 拉取远程 `.xsn` 载荷并写入注册表

* **行为序列与强迫交互**：
  1. 进入 PowerShell 阶段后，脚本通过自定义常量密钥 `"Mercurialist"` 对十六进制字符串逐字节异或还原出核心指令（静态未见 `curl` 或 `runas` 提权代码）。
  2. 脚本实例化 `Msxml2.ServerXMLHTTP.6.0` 并伪造 `Firefox/160.0` `User-Agent`，向 `hxxp://108[.]59[.]0[.]53/Alcyonium[.]xsn` 发起 HTTP `GET` 请求。
  3. 返回内容被直接写入当前用户注册表项 `HKCU:\Presubsistent\Adfrdsmnsterets`（值 `Dronningborg`），避免以可执行文件形式直接落地磁盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：注册表回读 Base64 解码与内存执行边界

* **行为序列与强迫交互**：
  1. 脚本自注册表读回载荷文本，执行 Base64 与 ASCII 解码并截取偏移子串（`substring(175252, 34594)`），随后通过 `[ScriptBlock]::Create(...).Invoke()` 在内存激活最终载荷。
  2. 静态分析边界说明：远程 `Alcyonium[.]xsn` 未随单包归档，后续 `GuLoader` 壳加载或窃密动作依据 MalwareBazaar 情报家族标注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **混杂注释、环境变量传参及异或隐藏 HTTP 通道（脱敏静态摘要）**：
  * 以下仅展示从本地实样 `8628f125...vbs` 静态剥离的非可运行结构框架：
```vbscript
' 1. 丹麦语填充注释 + Replace("Caps", "o") 还原内嵌 PowerShell 变量 Reprokopisters (7,047 字符)
Reprokopisters = Replace(Reprokopisters, "Caps", "o")
' 2. 步长=5 提取混淆路径与管道指令 (%comspec% /q /v:on /c echo ^%Afladskrmmere^% | !Lagomyidae! -)
Lovmedholdelige.Environment("Process").Item("Afladskrmmere") = Reprokopisters
Lovmedholdelige.Environment("Process").Item("Lagomyidae") = chr(34) + Lampads + chr(34)
execute "Hydrophilicity = Lovmedholdelige.R" & chr(116+kokko) & "n(Arbejdssociologen, 0)"

' 3. 内层 PowerShell 十六进制异或（密钥 "Mercurialist"）静态还原关键 IOC：
'    COM 对象: Msxml2.ServerXMLHTTP.6.0
'    目标 URL: hxxp://108[.]59[.]0[.]53/Alcyonium[.]xsn
'    暂存键值: HKCU:\Presubsistent\Adfrdsmnsterets (Dronningborg)
' 4. 尾部伪造签名块: '' SIG '' ... CN=aegophony, OU=Studworks Sanktioneres, C=FR ... End signature block
```
  * **防御缓解措施**：限制终端 `.vbs` 脚本关联 `wscript.exe`；监测通过进程环境变量向 `cmd.exe` 管道注入 `powershell.exe -` 及随后调用 `Msxml2.ServerXMLHTTP` 拉取非文档载荷并写入 `HKCU` 临时键的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24/](https://bazaar.abuse.ch/sample/8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24/)（来源池：`MalwareBazaar_Live_2026` · 原始交付名 `nuovo-ordine-000192884.vbs` · 归档 ZIP SHA-256：`ee3f759fcf0ca967c4a496ebd926ba28ef3dcd46e268736e9334e5a54d7e197c`）
  * **SHA-256**：`8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader_8628f1255210_8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader_8628f12552107ee2.vbs`
  * **本地历史归档路径**：[8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8628f12552107ee2/8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs)
