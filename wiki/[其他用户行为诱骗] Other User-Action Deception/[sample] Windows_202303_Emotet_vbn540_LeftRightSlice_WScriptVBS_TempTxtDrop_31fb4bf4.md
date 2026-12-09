# [sample] Windows_202303_Emotet_vbn540_LeftRightSlice_WScriptVBS_TempTxtDrop_31fb4bf4（切片混淆 VBS 强制以 //E:vbscript 执行伪 TXT 下载僵尸网络 DLL）

* **攻击类型**：Windows 脚本投递与僵尸网络加载（WSH/VBS Dropper · 字符串切片混淆与 `//E:vbscript` 伪 `.txt` 强制脚本执行）
* **活跃时间与地区**：2023-03-23（MalwareBazaar 首次捕获） · 具体受害地区、发案量与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：伪装载体 `vbn540.vbs`（VBScript，91,102 字节 / 1,199 行，无 UI 界面） · 恶意家族 `Emotet`（`Emotet-SliceDropper-VBS`） · 临时释放脚本 `%TEMP%\<随机名>.txt` · 外联下载信道：二阶段解码内嵌 7 组外部 HTTPS 分发 URL（分析已脱敏） · 实样 SHA-256：`31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98`（MD5：`9eae6f49a02d6eb9f75af7bbf4349808`） · 原始加密归档 SHA-256：`4c857f9a69c62d5a26692be47be4f956f716d42c57d34fdc297c0e3cf9abd747` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Emotet-SliceDropper-VBS_31fb4bf411dc_31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Emotet-SliceDropper-VBS_31fb4bf411dcd7fc.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：压缩包投递 `vbn540.vbs` 静默加载器

* **行为序列与强迫交互**：
  1. 攻击者常借回复链邮件或加密压缩包等通道向受害者投递 `vbn540.vbs`（91,102 字节）；注：该落盘实样字节中不包含邮件正文或诱骗界面文案，纯属投递层执行脚本。
  2. 一旦受害者解压并双击运行 `vbn540.vbs`，系统即由 Windows Script Host 在后台静默启动执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（脚本内无面向用户的诱导文本）。

#### 阶段 2：算术路径混淆释放伪 `.txt` 脚本至 `%TEMP%`

* **行为序列与强迫交互**：
  1. 脚本利用 `Left(..., 5) + Right(..., 5)` 拼接算法从掺杂干扰字符的字符串中重组出核心命令 `wscript.exe //E:vbscript` 与关键字 `execute`。
  2. 借助 `Scripting.FileSystemObject.GetSpecialFolder(51 - 7 * 7)`（计算结果为 `2`，对应 `%TEMP%` 目录）配合 `StrReverse(GetTempName)` 拼接出随机命名的 `.txt` 文件路径，并写入经过编码的二阶段脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`//E:vbscript` 强迫宿主将 `.txt` 作为脚本隐藏执行

* **行为序列与强迫交互**：
  1. 临时 `.txt` 文件落盘并等待 `5000` 毫秒（`wscript.sleep 5000`）后，脚本调用 `CreateObject("wscript.shell").run` 以隐藏窗口标志（`0, true`）执行 `wscript.exe //E:vbscript <随机>.txt`。
  2. 通过显式声明 `//E:vbscript` 引擎标志，绕过部分基于文件扩展名（忽略 `.txt` 纯文本）的安全策略检查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：数值还原二阶段下载器拉取 `Emotet` DLL 并自毁清理

* **行为序列与强迫交互**：
  1. 临时 `.txt` 内脚本利用 `Mid(...)` 从混淆串动态提取 4 字符分隔符，将 `\puk<数值>` 序列按 `Clng(...) / 482` 还原出二阶段脚本并调用 `execute` 运行。
  2. 二阶段脚本使用 `WinHttp.WinHttpRequest.5.1`（伪造 Firefox User-Agent）依次轮询 7 组 HTTPS 地址，下载大于 `400 KB` 的 ZIP 归档，借助 `Shell.Application.Namespace(...).CopyHere` 解压出 `Emotet` DLL 并调用 `regsvr32.exe` 注册执行，随后以无害文本 `"badum tss"` 覆写原脚本路径以销毁痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **切片拼装、数值除密与伪 `.txt` 强制解析特征（实测提取自 `31fb4bf4...vbs`，91,102 字节）**：
  * 一阶段通过 `Left`/`Right` 切片和大量垃圾变量赋值掩盖真实执行流；二阶段则以动态 `Mid()` 分隔符拆分 `\puk` 数值编码，经 `regsvr32` 加载解压后的 DLL 并覆写原脚本实现反取证：
```text
Command Assembly : left("wscri...pt.ex", 5) + right(..., 5) + "e " + left("//E:vb...script", 6) + right(..., 6)
Dropper Path     : GetSpecialFolder(51 - 7 * 7) [=> %TEMP%] + random StrReverse(GetTempName) + ".txt"
Stage-2 Encoding : "\puk<N>" tokens split by Mid(junk, 7, 4), decoded via Chr(Clng(token) / 482) -> execute
Hidden Execution : wscript.sleep 5000 -> wscript.shell.run "wscript.exe //E:vbscript <temp.txt>", 0, true
Stage-2 Payload  : WinHttpRequest (7 fallback HTTPS URLs) -> ZIP > 400KB -> CopyHere -> regsvr32.exe -> overwrite self
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地 VBS 样本的静态分析档案）。
* **真实下载样本**：
  * **来源池与原始信息**：`live_malwarebazaar` · 原始样本名 `vbn540.vbs` · 捕获日期 `2023-03-23` · 家族 `Emotet`
  * **SHA-256（实样）**：`31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98`（MD5：`9eae6f49a02d6eb9f75af7bbf4349808`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Emotet-SliceDropper-VBS_31fb4bf411dc_31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Emotet-SliceDropper-VBS_31fb4bf411dcd7fc.vbs`
  * **本地历史归档样本路径**：[31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/31fb4bf411dcd7fc/31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.vbs)
