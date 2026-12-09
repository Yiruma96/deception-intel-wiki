# [sample] WinVBS_DCRat_2026Nov_4MB_OOPCoverageValidator_c69c9c88（2026-11-19 DCRat 4.49 MB 面向对象测试类伪装加载器 `sostener1.vbs`）

* **攻击类型**：其他用户行为诱骗 · Windows 面向对象 VBScript 测试类伪装与双层 Base64 批处理多态载荷投递（Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-19（MalwareBazaar 归档首次捕获时间） · 具体波及地区、受害规模与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **样本文件名与形态**：MalwareBazaar 原始交付文件名 `sostener1.vbs`（明文 VBScript 脚本，体积 `4,493,328` 字节 / `97` 行）
  * **恶意家族与内部结构标识**：情报归属家族 `DCRat`；内部伪装类 `Class CoverageValidator`（含私有成员 `m_shell`、`m_fso`、`m_stageOnePath`、`m_stageTwoPath`、`m_payload`）；二阶段暂存路径 `C:\ProgramData\edr_marker.b64`、`C:\ProgramData\edr_marker.bat`（控制台伪装标题 `System Update`）及关联脚本 `C:\Temp\update.ps1`
  * **网络与权限特征**：外层 VBS 与解出二阶段 `.bat` 均未暴露明文 C2 URL，亦无密码输入框、网页登录框或 UAC 提权弹窗
  * **SHA-256**：外层 `.vbs` 为 `c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1`（归档 ZIP SHA-256：`9e4965249769f5dd1e10107641fe5a40c083fc463f35beb53d4847296c0f1e6f`）；静态双层解码内嵌 `edr_marker.bat`（`2,525,895` 字节）SHA-256 为 `ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DCRat_c69c9c88311a_c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DCRat_c69c9c88311a058b.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本附件投递与工程测试类外观伪装

* **行为序列与强迫交互**：
  1. 攻击者以 `sostener1.vbs` 为名投递超大明文脚本附件，依托 Windows Script Host（`wscript.exe`）双击执行链触发。
  2. 脚本放弃传统散乱混淆，首部以工整等号注释框起手，将执行逻辑封装为看似自动化测试覆盖率校验工具的 `Class CoverageValidator`，并将 `4,490,480` 字节编码数据置于末尾 `validator.LoadPayload` 调用参数中，干扰人工审查与静态文本分类。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件或外部社工话术（本地 `.vbs` 内部不含用户可见弹窗或西班牙语诱饵文案）。

#### 阶段 2：私有成员暂存 `ProgramData` 与隐藏 PowerShell 双重解码

* **行为序列与强迫交互**：
  1. 实例化 `CoverageValidator` 后，`Class_Initialize` 创建 `WScript.Shell` 与 `Scripting.FileSystemObject` 对象，并绑定暂存路径 `C:\ProgramData\edr_marker.b64` 与 `C:\ProgramData\edr_marker.bat`。
  2. `ExecuteChain()` 依次检查目录、通过 `ADODB.Stream` 将载荷文本写入 `edr_marker.b64`，随后调用无配置文件且绕过执行策略的隐藏 PowerShell 进程（窗口参数 `0`）执行两轮 Base64 与 UTF-8 解码，生成 `2,525,895` 字节批处理文件 `C:\ProgramData\edr_marker.bat` 并删除 `.b64` 中间文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：二阶段批处理多态自复制与控制台标题伪装

* **行为序列与强迫交互**：
  1. `RunStageTwo()` 通过 `m_shell.Run` 同步启动 `C:\ProgramData\edr_marker.bat`，待执行完毕由 `RemoveStageTwo()` 清除 `edr_marker.bat`。
  2. 静态还原证实该批处理即与同库独立样本 `ff34caae` 一致的 Batch/PowerShell 双语法多态脚本：将控制台窗口标题改名为 `"System Update"`，并静默将自身复制至 `C:\Temp\update.ps1` 后通过单字符环境变量拆字拼接调用隐藏 PowerShell。
* **真实诱骗原话 / 界面文案**：

> **【控制台窗口标题伪装（提取自内嵌二阶段批处理载荷第 3 行）】**
> * `"System Update"`（系统更新）

#### 阶段 4：内存 ScriptBlock 动态加载与静态边界

* **行为序列与强迫交互**：
  1. PowerShell 接管 `C:\Temp\update.ps1` 后跳过批处理头部注释，对尾部约 `2.52 MB` 双层 Base64 字符串 `$rk5i` 连续解码并通过 `[ScriptBlock]::Create(...).Invoke()` 在内存激活后续载荷。
  2. 静态分析边界说明：外层 `.vbs` 及解出的二阶段 `.bat` 均未暴露明文 C2 域名或 IP，亦无交互式假密码框；`DCRat` 家族归属依据 MalwareBazaar 情报样本池标注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **面向对象测试类封装与二阶段批处理脱敏结构框架**：
  * 以下仅展示提取自本地实样 `c69c9c88...vbs` 及内嵌 `edr_marker.bat` 头部结构的非可运行脱敏骨架：
```vbscript
' ================================================================
Class CoverageValidator
    Private m_shell, m_fso, m_stageOnePath, m_stageTwoPath, m_payload
    Private Sub Class_Initialize()
        Set m_shell = CreateObject("WScript.Shell")
        Set m_fso   = CreateObject("Scripting.FileSystemObject")
        m_stageOnePath = "C:\ProgramData\edr_marker.b64"
        m_stageTwoPath = "C:\ProgramData\edr_marker.bat"
    End Sub
    ' WriteStageOne -> DecodeStageOne (powershell 双层 FromBase64String 写盘并删除 .b64) -> RunStageTwo -> RemoveStageTwo
End Class

validator.LoadPayload "<4,490,480 字节双层 Base64 载荷省略>"
validator.ExecuteChain()
```
  * **防御缓解措施**：限制非签名 `.vbs` 直接调用 `WScript.Shell` 派生 `powershell.exe` 并在 `C:\ProgramData\`、`C:\Temp\` 落地 `.bat`/`.ps1`；对采用工程类命名掩护兆字节级编码串的脚本实施静态拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1/](https://bazaar.abuse.ch/sample/c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1/)（来源池：`MalwareBazaar_Live_2026` · 原始交付名 `sostener1.vbs` · 归档 ZIP SHA-256：`9e4965249769f5dd1e10107641fe5a40c083fc463f35beb53d4847296c0f1e6f`）
  * **SHA-256**：`c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DCRat_c69c9c88311a_c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DCRat_c69c9c88311a058b.vbs`
  * **本地历史归档路径**：[c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c69c9c88311a058b/c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.vbs)
