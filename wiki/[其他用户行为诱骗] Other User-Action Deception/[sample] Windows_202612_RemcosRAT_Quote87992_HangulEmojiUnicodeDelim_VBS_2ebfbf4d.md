# [sample] Windows_202612_RemcosRAT_Quote87992_HangulEmojiUnicodeDelim_VBS_2ebfbf4d（2026-12-03 商业报价单 Quote.87992.vbs：UTF-16LE 与跨语系 Unicode 分隔符流混淆实样）

* **攻击类型**：其他用户行为诱骗 · 商业报价单主题 VBScript 投递与 UTF-16LE 跨语系 Unicode 周期分隔符流混淆加载（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签 `RemcosRAT`） · 面向外贸与商务办公场景的 Windows 终端；具体波及国家、感染数量与涉案金额未披露
* **涉事软件与样本**：
  * **原始交付文件名与体积**：`Quote.87992.vbs`（UTF-16LE BOM 编码 VBScript 脚本，魔数 `0xfffe0d000a00`，全长 `204` 行，体积 `152,574` 字节，约 `152.6 KB`）
  * **恶意家族标注**：`RemcosRAT` / `RemcosRAT-UnicodeDelim-VBS`（注：家族归属与报价单交付名源自原档案与 MalwareBazaar 标签；静态边界内未执行解密 `minored` 内层载荷）
  * **混淆与执行特征**：生僻英文词表变量命名（`zoogloea`、`minored`、`bonzian`、`discoblastula`、`conformed` 等）；跨语系生僻 Unicode 复合分隔符（实测含韩文音节、电话符号 `🕻`、手写符号、Ogham 空格等共 `15` 个码点，原档案记作“13 字符”）；`zoogloea = "6hkrn7ZJKGzcl4"` 异或密钥；借 `WbemScripting.SWbemLocator` 调用 `Win32_Process.Create` 隐藏执行临时 `.ps1`；不含明文 URL 与用户密码框
  * **样本 SHA-256**：`2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905`（加密归档 ZIP SHA-256：`fda0f574d434dfd84cdf06e3ca7532e5236ea1a2b83f2188dd775873d68951c4`，体积 `6,010` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-UnicodeDelim-VBS_2ebfbf4d03ce_2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-UnicodeDelim-VBS_2ebfbf4d03ce7165.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业报价单命名伪装与 UTF-16LE 文本编码绕过

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将脚本伪装为带编号的商业报价单 `Quote.87992.vbs`，诱导外贸业务员或采购人员双击由 `wscript.exe` 执行。
  2. 脚本整体以 `UTF-16LE`（带 `FF FE` BOM）编码存储，使仅针对单字节 ASCII 扫描的静态规则提取出空字符串集而失效；文件内部不含任何界面文案、登录窗或授权提示框。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"Quote.87992.vbs"`（英语：“报价单.87992.vbs”）

#### 阶段 2：跨语系 Unicode 分隔符剔除与十六进制流异或还原

* **行为序列与强迫交互**：
  1. 脚本利用大量冷门生物学术语命名变量（如 `zoogloea`、`minored`），并将十六进制编码的载荷逐字符以固定跨语系 Unicode 复合分隔符（包含韩文音节、办公/手势符号及冷门古文字）打碎切分。
  2. 运行期单行调用 `Replace(minored, "...", "")` 批量清除分隔符还原连续十六进制串，随后逐字节与密钥 `zoogloea`（`"6hkrn7ZJKGzcl4"`）执行异或解码生成二阶段 PowerShell 文本 `bonzian`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`%TEMP%` 落盘与 `WMI` 隐身进程派生载荷

* **行为序列与强迫交互**：
  1. 脚本通过 `Scripting.FileSystemObject` 在 `%TEMP%` 目录下生成随机临时脚本 `<tempname>.ps1` 并写入解码内容，同时对 `powershell.exe` 启动参数串插入高频 `"oi"` 干扰子串后再执行 `Replace(..., "oi", "")` 还原绕过静态命令行检测。
  2. 最终并非直接调用 `WScript.Shell.Run`，而是实例化 `WbemScripting.SWbemLocator` 连接本地 `root\cimv2`，将 `Win32_ProcessStartup.ShowWindow` 设为 `0` 后通过 `Win32_Process.ExecMethod_("Create", ...)` 静默拉起 PowerShell 执行临时脚本；依据 MalwareBazaar 归属标签，用于部署 `RemcosRAT` 远控木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UTF-16LE 跨语系分隔符混淆与 WMI 静默派生结构（提取自本地实样 `2ebfbf4d...vbs` 解码视图，非可执行摘要）**：
  * 以下保留用于静态识别的编码分隔模式与 WMI 调用轮廓（已截断完整十六进制载荷串与可执行命令行参数）：

```vbscript
' UTF-16LE BOM (fffe) 解码后结构：
Dim zoogloea
zoogloea = "6hkrn7ZJKGzcl4"

Dim minored
minored = "1귧🕻쑕렬흦𝦽︯ᐨ㇡᜼௓ 술볌ꣷE귧🕻...（约 150 KB 周期分隔十六进制流已省略）"
minored = Replace(minored, "귧🕻쑕렬흦𝦽︯ᐨ㇡᜼௓ 술볌ꣷ", "")

' 逐字节 Hex 转整型并与 zoogloea 循环异或解码写入 %TEMP%\<temp>.ps1
' 命令行字符串插入 "oi" 扰动后 Replace(..., "oi", "") 还原
' 通过 WbemScripting.SWbemLocator -> Win32_ProcessStartup (ShowWindow = 0) -> Win32_Process.Create 启动
```

* **静态对抗机制与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：叠加“UTF-16LE 双字节编码（绕过 ASCII 字符串提取）+ 15 码点跨语系生僻 Unicode 周期插值（割裂 Hex 特征）+ 双字母 `"oi"` 字符串插入 + WMI 脱离直接父子进程树”四层静态与行为规避手段。
  * **防御缓解措施**：脚本扫描引擎必须支持检测 `FF FE` / `FE FF` BOM 并按 UTF-16 解码，同时统计并归一化非 ASCII 高频重复插值块以还原隐藏 Hex/Base64 流；在终端行为侧重点拦截 `wscript.exe` 写入 `%TEMP%\*.ps1` 后通过 `WmiPrvSE.exe` 隐藏窗口拉起 `powershell.exe` 的跨进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905/](https://bazaar.abuse.ch/sample/2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905/)
  * **完整 SHA-256**：`2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905`（`152,574` 字节；加密归档 ZIP SHA-256：`fda0f574d434dfd84cdf06e3ca7532e5236ea1a2b83f2188dd775873d68951c4`，体积 `6,010` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-UnicodeDelim-VBS_2ebfbf4d03ce_2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-UnicodeDelim-VBS_2ebfbf4d03ce7165.vbs`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2ebfbf4d03ce7165\2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.vbs`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2ebfbf4d03ce7165\2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.zip`
