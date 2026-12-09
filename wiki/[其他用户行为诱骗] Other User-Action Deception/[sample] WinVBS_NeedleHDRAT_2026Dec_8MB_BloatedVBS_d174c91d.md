# [sample] WinVBS_NeedleHDRAT_2026Dec_8MB_BloatedVBS_d174c91d（2026-12-04 NeedleHDRAT 8.59 MB 膨胀脚本与反转 Base64 释放木马 `ss_vbs.vbs`）

* **攻击类型**：其他用户行为诱骗 · 超大体积脚本膨胀、微软版权头伪装及反转 Base64 释放 PE 暂存执行（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-04（MalwareBazaar 归档首次捕获时间） · 具体波及地区、感染量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **样本文件名与形态**：MalwareBazaar 原始交付文件名 `ss_vbs.vbs`（超长明文 VBScript，体积 `8,588,713` 字节 / `8,318` 行）
  * **伪装标识与家族**：头部注释伪冒微软版权与更新标识；情报归属家族 `NeedleHDRAT`；内嵌暂存 PE 文件 `%TEMP%\~be82bd1f.exe`（`6,301,000` 字节，含 `mshta.pdb` 特征与 `DeviceSync` 迁移注释）
  * **C2 配置与通信标识**：静态解码内嵌 PE 内部 JSON 配置指向 `hxxps://node[.]elloryai[.]com`（令牌 `uqw5X8k2_D4sh_fjaslkfj_ZXCvzx123`）；外层 VBS 不含 `curl`、假密码框或 UAC 提权弹窗
  * **SHA-256**：外层 `.vbs` 为 `d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285`（归档 ZIP SHA-256：`03f5735aab9ba407f047faa929486b61fe72f26d5f47f90ea2950046a3b1de41`）；静态剥离内嵌 PE `~be82bd1f.exe` SHA-256 为 `1b6024cb1660750875d8dc5a163ac821078f7f7d77b2d43a1040ff6aba0b8251`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/NeedleHDRAT_d174c91d9c22_d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/NeedleHDRAT_d174c91d9c22488e.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：微软版权头伪装与 8.59 MB 脚本膨胀投递

* **行为序列与强迫交互**：
  1. 样本以 `ss_vbs.vbs` 名义交付并依托 Windows Script Host（`wscript.exe`）双击触发，体积膨胀至 `8,588,713` 字节（约 8.59 MB），意图突破常见邮件网关与轻量级沙箱的脚本扫描体积上限。
  2. 脚本前 3 行直接伪造微软运行时版权与更新处理注释，将超长二进制 PE 载荷以空字节膨胀与 `*` 填充的反转 Base64 数组 `acyaiwfarr(0..8039)` 形式隐藏于主体中。
* **真实诱骗原话 / 界面文案**：

> **【脚本首部伪造微软版权与更新注释（提取自本地样本第 1–3 行）】**
> * `' Microsoft Visual Basic Scripting Runtime Edition`
> * `' (c) Microsoft Corporation. All rights reserved.`
> * `' update handler rev 253`

#### 阶段 2：`MSXML2.DOMDocument` 反转解码并释放 6.3 MB 暂存 PE

* **行为序列与强迫交互**：
  1. 脚本运行 `acyaiwfmain()`，通过 `Chr(...)` 动态拼接创建 `MSXML2.DOMDocument.6.0`、`Scripting.FileSystemObject` 与 `ADODB.Stream` 对象（全程未见 `curl` 下载或 UAC `runas` 提权代码）。
  2. 随后将 `acyaiwfarr` 拼接、剔除干扰字符 `"*"` 并执行 `StrReverse` 反转，借助 XML DOM 节点的 `bin.base64` 数据类型完成解码，将 `6,301,000` 字节 PE 可执行程序写入 `%TEMP%\~be82bd1f.exe`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐蔽拉起暂存外壳并迁移驻留至 `DeviceSync`

* **行为序列与强迫交互**：
  1. 脚本创建 `WScript.Shell` 后以隐藏窗口参数（`0, False`）异步拉起 `"%TEMP%\~be82bd1f.exe"`。
  2. 源码注释明确交代该落盘文件仅为过渡外壳，用于预留约 7 秒时间窗口供木马主体将自身复制迁移至 `DeviceSync` 目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的对话文案。

#### 阶段 4：`ping` 延时自删除痕迹清理与 C2 回连通道

* **行为序列与强迫交互**：
  1. 启动暂存外壳后，VBS 紧接调用 `cmd /c ping -n 8 127.0.0.1 >nul & del /f /q` 延时约 7 秒静默删除 `%TEMP%\~be82bd1f.exe`，清理临时目录痕迹。
  2. 静态解析内嵌 `6.30 MB` PE（含 `mshta.pdb` 特征串）可确认其内置 JSON 配置指向 `hxxps://node[.]elloryai[.]com` 远控节点；实际运行时完整内存行为需动态环境进一步观测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反转 Base64 重建 PE 与延时自删除骨架（脱敏静态摘要）**：
  * 以下仅展示从本地实样 `d174c91d...vbs` 提取的非可运行结构骨架：
```vbscript
' 1. 8,040 项反转 Base64 数组 + "*" 噪点字符 + 末尾大量 "A" (0x00) 填充膨胀
REDim PrEservE acyaiwfarr(8039)
acyaiwfarr(0) = "==QfiMjMxgne2NEW...<8.5 MB 反转填充载荷省略>"

' 2. XML DOM bin.base64 解码落盘至 %TEMP%\~be82bd1f.exe 并延时自清理
acyaiwfnn.DaTATYpe = "bin." & "base64"
acyaiwfnn.tEXt = StrReverse(Replace(Join(acyaiwfarr, ""), "*", ""))
acyaiwftt = acyaiwfff.GetSpecialFolder(2) & "\~be82bd1f.exe"   ' 6,301,000 字节 PE (含 mshta.pdb 与 node[.]elloryai[.]com 配置)
acyaiwfsw.Run """" & acyaiwftt & """", 0, False
acyaiwfsw.Run "cmd /c ping -n 8 127.0.0.1 >nul & del /f /q """ & acyaiwftt & """", 0, False
```
  * **防御缓解措施**：对超过常规脚本体积阈值（如 `> 1 MB`）的 `.vbs` 附件实施剥离冗余注释/字符填充后的反转 Base64 检测；拦截 `wscript.exe` 在 `%TEMP%` 写入可执行文件后紧接调用 `ping` 延时 `del` 的典型暂存清理链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285/](https://bazaar.abuse.ch/sample/d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285/)（来源池：`MalwareBazaar_Live_2026` · 原始交付名 `ss_vbs.vbs` · 归档 ZIP SHA-256：`03f5735aab9ba407f047faa929486b61fe72f26d5f47f90ea2950046a3b1de41`）
  * **SHA-256**：`d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/NeedleHDRAT_d174c91d9c22_d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/NeedleHDRAT_d174c91d9c22488e.vbs`
  * **本地历史归档路径**：[d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d174c91d9c22488e/d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.vbs)
