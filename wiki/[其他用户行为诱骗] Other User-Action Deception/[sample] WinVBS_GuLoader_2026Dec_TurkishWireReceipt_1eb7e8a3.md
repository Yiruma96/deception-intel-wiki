# [sample] WinVBS_GuLoader_2026Dec_TurkishWireReceipt_1eb7e8a3（2026-12-05 GuLoader 土耳其语汇款回单混淆脚本 `Havale dekontu.vbs`）

* **攻击类型**：其他用户行为诱骗 · 金融回单附件命名伪装、文本填充混淆与注册表暂存远程脚本加载（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-05（MalwareBazaar 归档首次捕获时间，与同源意大利语样本 `8628f125` 同日多语种投递） · 面向土耳其语外贸财务结算场景 · 具体感染量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **样本文件名与形态**：MalwareBazaar 原始交付文件名 `Havale dekontu.vbs`（土耳其语“银行电汇回单”，混淆明文 VBScript，体积 `57,669` 字节 / `354` 行）
  * **恶意家族与伪造签名**：情报归属家族 `GuLoader`；尾部附带伪造 Authenticode 签名块（证书主题 `CN=Renskringens, OU=Edderfugle Mossery, O=Renskringens, C=GB`）
  * **远程载荷 URL（已去活）与注册表锚点**：`hxxp://46[.]183[.]223[.]79/Overcourteousness40[.]afm`；临时注册表键 `HKCU:\Epigrafikeren\Seroreaction`（值名 `Stillelsning`）
  * **SHA-256**：`1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af`（归档 ZIP SHA-256：`1ff82cde59832c9ccf1c4da0024bba7bedd96d04f4a431d8c6cfc0dade2cba2e`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader_1eb7e8a3c774_1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader_1eb7e8a3c77443dc.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其语汇款回单附件伪装与同源模板生成

* **行为序列与强迫交互**：
  1. 攻击者以高频财务对账文件命名 `Havale dekontu.vbs` 投递，诱导企业财务人员双击核验“电汇回单”。
  2. 与同日意大利语样本 `8628f125` 对比证实二者出自同一混淆生成器：采用完全一致的丹麦语/挪威语风格填充注释与垃圾常量（`[Math]::Abs(-26391)`、`TimeSerial(100,219,179)`），尾部同样伪造 `'' SIG ''` 签名块。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文与对话诱导话术（脚本内不含用户可见弹窗、密码输入框或 UAC 提权提示）。

#### 阶段 2：步长拆字解码与进程环境变量管道注入 PowerShell

* **行为序列与强迫交互**：
  1. 脚本将内嵌变量 `Underafklingens` 中的 `"Caps"` 统一替换为 `"o"`，还原出 `7,334` 字符的二阶段混淆 PowerShell 代码。
  2. 通过自解码函数 `Skjoldlusen`（自第 15 字符起每 5 位采样 1 字符）还原 `%WINDIR%`、`%PROCESSOR_ARCHITECTURE%`、对应架构 `powershell.exe` 路径与命令行 `%comspec% /q /v:on /c echo ^%Dentinoblast136^% | !Valgemner! -`。
  3. 脚本将负载与解释器路径存入进程环境变量 `Dentinoblast136` 和 `Valgemner`，以动态 `execute` 触发 `WScript.Shell.Run(..., 0)` 无窗口执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`ServerXMLHTTP` 拉取远程 `.afm` 载荷并写入注册表

* **行为序列与强迫交互**：
  1. 在 PowerShell 内层，十六进制字符串经密钥 `"Unmarvelously"` 逐字节异或还原出下载与执行逻辑（本地实样静态未见 `curl` 命令或提权逻辑）。
  2. 脚本调用 `Msxml2.ServerXMLHTTP.6.0`（伪造 `Firefox/160.0` `User-Agent`）向 `hxxp://46[.]183[.]223[.]79/Overcourteousness40[.]afm` 发起 HTTP `GET` 请求。
  3. 响应文本随后被写入注册表 `HKCU:\Epigrafikeren\Seroreaction` 的 `Stillelsning` 键值中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：注册表回读 Base64 解码与内存执行边界

* **行为序列与强迫交互**：
  1. 脚本从注册表读取响应文本后进行 Base64 与 ASCII 解码，截取偏移片段（`substring(166875, 35593)`）并通过 `[ScriptBlock]::Create(...).Invoke()` 内存执行。
  2. 静态分析边界说明：远端 `Overcourteousness40[.]afm` 未在本地归档，下游 `GuLoader` 壳注入与凭据窃密归属基于 MalwareBazaar 情报家族标注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **同源多语种脚本生成器与异或隐藏 C2 锚点（脱敏静态摘要）**：
  * 以下仅展示提取自本地实样 `1eb7e8a3...vbs` 的非可运行结构骨架：
```vbscript
' 1. 同一生成器指纹: 与 8628f125 共享相同丹麦语注释文本及 [Math]::Abs(-26391) 常量
Underafklingens = Replace(Underafklingens, "Caps", "o")   ' 还原 7,334 字符 PowerShell 代码
' 2. 步长=5 解码 Skjoldlusen(...) 并通过进程环境变量管道执行:
Blotlggelse.Environment("Process").Item("Dentinoblast136") = Underafklingens
Blotlggelse.Environment("Process").Item("Valgemner") = chr(34) + Libias + chr(34)
execute "Ministeriet = Blotlggelse.R" & chr(116+kokko) & "n(Uprvet, 0)"

' 3. 内层 PowerShell 十六进制异或（密钥 "Unmarvelously"）静态还原关键 IOC：
'    COM 对象: Msxml2.ServerXMLHTTP.6.0
'    目标 URL: hxxp://46[.]183[.]223[.]79/Overcourteousness40[.]afm
'    暂存键值: HKCU:\Epigrafikeren\Seroreaction (Stillelsning)
' 4. 尾部伪造签名块: '' SIG '' ... CN=Renskringens, OU=Edderfugle Mossery, C=GB ... End signature block
```
  * **防御缓解措施**：重点排查邮件网关中针对不同语种财务词根（如 `Havale dekontu`、`nuovo-ordine`）的 `.vbs` 附件；阻断 `wscript.exe` 经环境变量向 `cmd.exe` 管道注入 `powershell.exe` 并回连裸 IP 地址拉取异常扩展名资源的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af/](https://bazaar.abuse.ch/sample/1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af/)（来源池：`MalwareBazaar_Live_2026` · 原始交付名 `Havale dekontu.vbs` · 归档 ZIP SHA-256：`1ff82cde59832c9ccf1c4da0024bba7bedd96d04f4a431d8c6cfc0dade2cba2e`）
  * **SHA-256**：`1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader_1eb7e8a3c774_1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader_1eb7e8a3c77443dc.vbs`
  * **本地历史归档路径**：[1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1eb7e8a3c77443dc/1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.vbs)
