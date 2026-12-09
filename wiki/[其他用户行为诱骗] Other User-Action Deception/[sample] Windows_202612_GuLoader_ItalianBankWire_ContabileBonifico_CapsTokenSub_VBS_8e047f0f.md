# [sample] Windows 2026-12 GuLoader 意大利语银行转账水单 .vbs 词内令牌替换混淆实样（8e047f0f）

* **攻击类型**：其他用户行为诱骗 · 金融转账水单命名投递与多阶段脚本混淆加载（执行 / 防御规避）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签：`GuLoader`） · 原档案记录面向意大利企业财务的银行汇款水单诱饵；具体受害数量与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵脚本与载体**：原档案记录投递文件名 `Contabile bonifico.vbs`（意大利语“银行转账会计回执”；实测体积 `56,800` 字节 / `348` 行明文 VBScript，文件头 ASCII 为 `Sgetekni`）
  * **恶意家族与签名块**：情报归属 `GuLoader`（`GuLoader-CapsToken-VBS`）；文件第 276–348 行附带 `'' SIG ''` Authenticode 签名块，内含自签风格证书主体 `O=Serpens`、`OU=crystallogy nonfactitiousness`、`CN=Serpens`（有效期 `2026-10-18` 至 `2027-10-18`）
  * **动态中转与网络边界**：脚本明文层无硬编码 C2 URL；经进程环境变量 `Tearsheet` 与 `Glossal65` 中转二阶段内容，并按系统架构选择 `SysWOW64` 或 `System32` 下 PowerShell 隐藏运行
  * **SHA-256**：`8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8`（本地原始归档 ZIP SHA-256：`a9345c00d634b72e26fce558b52552067d38fce1d6da345bb8d6f6edf31223c5`，体积 `30,401` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-CapsToken-VBS_8e047f0f9909_8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-CapsToken-VBS_8e047f0f99099c7a.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：意大利语银行转账水单 `.vbs` 投递与宿主接管

* **行为序列与强迫交互**：
  1. 攻击者面向企业财务目标投递仿冒银行汇款回执的 VBScript 附件 `Contabile bonifico.vbs`，利用对账核验心理诱骗双击打开。
  2. 脚本末尾附带符合 WSH 注释格式的 `'' SIG ''` 签名数据块以伪装已签署外观；用户双击后直接交由 `wscript.exe` 解析执行。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案记录）】**
> * `"Contabile bonifico.vbs"`（意大利语：“银行转账会计回执 / 汇款水单.vbs”）
>
> **【签名块内嵌证书主体字段（解码自本地实样第 276–348 行 DER 证书）】**
> * `"O=Serpens"` / `"OU=crystallogy nonfactitiousness"` / `"CN=Serpens"`（签名证书组织、部门与公用名字段）

#### 阶段 2：丹麦语散文噪声、`Caps` 词内替换与循环延时解混淆

* **行为序列与强迫交互**：
  1. 文本主体在 `Sgeteknikker` 变量中分段拼接含 `[Math]::Abs` 与 `[DayOfWeek]::Sunday` 等无意义条件噪声的二阶段命令文本，并用大量丹麦语/英语乱码长注释稀释代码密度。
  2. 为规避 `function` 等明文关键字静态特征，脚本将命令中的字符 `o` 替换为 `Caps`（如 `functiCapsn`、`ICapsdatiCapsns`、`GetTypeCCapsde`），并在 `0` 至 `2,152,515` 次循环中反复执行 `Replace(...,"Caps","o")` 兼具延时消耗与关键字还原效果，同时通过步长 5 的 `Polybutenes` 截取函数重构系统路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：进程环境变量中转、隐藏 PowerShell 派生与静态边界

* **行为序列与强迫交互**：
  1. 脚本创建 `WScript.Shell` 对象读取 `PROCESSOR_ARCHITECTURE`，决定调用 `SysWOW64` 或 `System32` 目录下的 `powershell.exe`，并将还原后的二阶段命令写入当前进程环境变量 `Tearsheet` 与 `Glossal65`。
  2. 最后通过动态拼接命令调用 `Run(..., 0)` 隐藏窗口启动 PowerShell 读取环境变量执行；静态边界说明：本 `.vbs` 实样为静默无界面加载器（无假密码框 UI），明文字节层不含外联 C2 URL，下游 `GuLoader` Shellcode 与 `AgentTesla`/`FormBook` 窃密载荷归属均依据原档案情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本结构与混淆特征锚点（核验自本地实样 `8e047f0f...vbs`，56,800 字节）**：

```text
Format     : Plaintext VBScript (348 lines, 56,800 bytes) + '' SIG '' PKCS#7 block (L276-348, CN=Serpens)
Obfuscation: Danish/English prose comments + Caps token substitution ("functiCapsn" -> Replace "Caps" -> "o")
Delay/Loop : 2,152,515-iteration Replace loop + step-5 substring decoder Polybutenes(...)
Staging    : WScript.Shell Process Environment ("Tearsheet", "Glossal65") + arch-aware PowerShell path
Exec Sink  : Dynamic Execute("...Run(..., 0)") launching hidden window PowerShell
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：结合词内占位符替换、高计数循环消耗、步长截取路径拼接与进程环境变量中转，使明文文本中不直接出现完整 PowerShell 关键字、系统路径与外联 URL，同时借签名数据块干扰静态分类。
  * **防御缓解措施**：静态检测应对 VBScript 中连续字符串拼接配合高频 `Replace()`、高迭代空转循环、固定步长 `Mid()` 解码及 `Environment("Process")` 写入后紧接隐藏 `Run(..., 0)` 的结构赋高危权重，并对附件脚本签名做可信根链校验而非仅检测 `SIG` 块存在。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8/](https://bazaar.abuse.ch/sample/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8/)
  * **SHA-256**：`8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8`（本地归档 ZIP SHA-256：`a9345c00d634b72e26fce558b52552067d38fce1d6da345bb8d6f6edf31223c5`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-CapsToken-VBS_8e047f0f9909_8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-CapsToken-VBS_8e047f0f99099c7a.vbs`
