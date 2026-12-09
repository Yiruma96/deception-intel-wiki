# [sample] Windows_202612_RemcosRAT_OfficeScanner_515KB_SelfReadScriptFullName_VBS_c661b942（2026-12-03 办公扫描件诱饵 scan0475643463.vbs：自读取 ScriptFullName 尾部离线解码实样）

* **攻击类型**：其他用户行为诱骗 · 办公扫描件主题 VBScript 投递与自身尾部离线自解码加载（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签 `RemcosRAT`） · 针对使用办公扫描件场景的 Windows 终端（面向行政/财务岗位社工投递）；具体受害地区、感染规模与涉案金额未披露
* **涉事软件与样本**：
  * **原始交付文件名与体积**：`scan0475643463.vbs`（Windows VBScript 混合文件，全长 `14,013` 行，实测体积 `515,670` 字节，约 `515.7 KB`；文件头魔数 `0x44696d20464d6161` 即 `Dim FMaa`）
  * **恶意家族标注**：`RemcosRAT` / `RemcosRAT-SelfReadScanner-VBS`（注：家族归属与扫描件原始命名源自原档案与 MalwareBazaar 标签；尾部加密二进制载荷在静态边界内未解密）
  * **核心静态特征与系统调用**：前 27 行为明文 VBScript 引导头，读取 `WScript.ScriptFullName`，调用 `Scripting.FileSystemObject` 与 `WScript.Shell`，探测 `%SystemRoot%\SysWOW64`、`System32`、`Sysnative` 下的 `WindowsPowerShell\v1.0\powershell.exe`，写入进程环境变量（`nlFdlu`、`XNfmwhfT`、`laJUiz`、`YdxXuS`）；第 29 行 `exIt /B` 后紧接全量加密载荷段；全文件 `515,670` 字节未含任何明文外链 URL 或交互式界面弹窗
  * **样本 SHA-256**：`c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf`（加密归档 ZIP SHA-256：`33de6f65a0980877be2aa94808e65d92866d7beabc23f97c4b0ebfd44a7d617f`，体积 `496,568` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-SelfReadScanner-VBS_c661b9427968_c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-SelfReadScanner-VBS_c661b94279680558.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充办公扫描件投递离线自包含 `.vbs` 脚本

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将脚本伪装为企业多功能一体机自动发送的扫描件 `scan0475643463.vbs`，诱导行政或财务人员双击由 `wscript.exe` 运行。
  2. 脚本内不携带任何首阶段外部下载 URL，而是将全部后续载荷预先封装于文件第 30 行起的尾部加密数据段中，规避基于网络外联 IOC 的邮件网关与初筛规则；文件本体不含网页框、密码输入框或权限提示 UI。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"scan0475643463.vbs"`

#### 阶段 2：多路径探测 PowerShell 并经进程环境变量传递引导逻辑

* **行为序列与强迫交互**：
  1. VBScript 引导头通过 `WScript.ScriptFullName` 获取自身完整落盘路径，并结合恒假/恒真算术条件判断探测 `%SystemRoot%` 下 `SysWOW64`、`System32` 与 `Sysnative` 目录中的 `powershell.exe` 存在性，兼容 32 位与 64 位执行环境。
  2. 随后脚本将自身路径（`XNfmwhfT`）、PowerShell 路径（`YdxXuS`）以及十进制字符数组拼接的脚本块（`laJUiz`）注入当前进程环境变量，绕过命令行参数长度与明文关键字审计，并以隐藏窗口方式拉起 PowerShell 执行 `[scriptblock]::Create($env:laJUiz).Invoke()` 后立即退出 `wscript.exe`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐藏控制台窗口并自读取尾部加密段部署载荷

* **行为序列与强迫交互**：
  1. `laJUiz` 变量内的十进制字符码解码后首先声明 `kernel32.dll`（`GetConsoleWindow`、`FreeConsole`）与 `user32.dll`（`GetWindowLong`、`SetWindowLong`、`ShowWindow`）接口以抹除控制台窗口可见性。
  2. 随后脚本通过环境变量 `XNfmwhfT` 定位原始 `.vbs` 文件路径，定位 `exIt /B` 之后的尾部二进制编码块进行离线解密并加载执行；依据 MalwareBazaar 归属标签，最终用于植入 `RemcosRAT` 远控木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **自定位引导头与环境变量传参结构（提取自本地实样 `c661b942...vbs` 前 29 行，非可执行摘要）**：
  * 以下保留用于静态识别的头部骨架结构（已截断十进制字符数组载荷与尾部加密块）：

```vbscript
Dim FMaagWjL: FMaagWjL = WScript.ScriptFullName
Dim dMEfhFrt: Set dMEfhFrt = CreateObject("Scripting.FileSystemObject")
Dim eJgZlEiV: Set eJgZlEiV = CreateObject("WScript.Shell")
' 探测 %SystemRoot% 下 SysWOW64 / System32 / Sysnative 路径的 WindowsPowerShell\v1.0\powershell.exe
' 通过 eJgZlEiV.Environment("Process") 写入 XNfmwhfT (自身路径) 与 laJUiz (字符码脚本块)
' 静默拉起 PowerShell 执行 [scriptblock]::Create($env:laJUiz).Invoke() 并以 WScript.Quit(0) 退出
exIt /B
' 第 30-14013 行：约 513 KB 离线自包含高熵二进制加密块（无明文 URL）
```

* **静态对抗机制与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：采用“无外链自包含文件尾 + 进程环境变量注入脚本块 + 恒等算术混淆控制流”组合，切断传统静态规则对下载 URL 与明文 PowerShell 命令行的依赖。
  * **防御缓解措施**：静态网关应识别明文头短小但总文件体积超过百 KB、同时包含 `WScript.ScriptFullName`、`Environment("Process")` 赋值及 `exIt /B` 尾部高熵二进制附着块的 `.vbs` 样本；终端侧对 `wscript.exe` 向进程环境变量写入超长代码段并派生隐藏 `powershell.exe` 的行为链实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf/](https://bazaar.abuse.ch/sample/c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf/)
  * **完整 SHA-256**：`c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf`（`515,670` 字节；加密归档 ZIP SHA-256：`33de6f65a0980877be2aa94808e65d92866d7beabc23f97c4b0ebfd44a7d617f`，体积 `496,568` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-SelfReadScanner-VBS_c661b9427968_c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-SelfReadScanner-VBS_c661b94279680558.vbs`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c661b94279680558\c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.vbs`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c661b94279680558\c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.zip`
