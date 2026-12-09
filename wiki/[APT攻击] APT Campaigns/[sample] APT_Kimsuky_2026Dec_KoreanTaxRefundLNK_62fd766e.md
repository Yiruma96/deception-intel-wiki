# [sample] APT_Kimsuky_2026Dec_KoreanTaxRefundLNK_62fd766e（2026-12-03 朝鲜 Kimsuky 韩文国税退税通知快捷方式 국세환급금지급통지서.lnk 隐身执行链）

* **攻击类型**：国家级 APT 韩文政务文档鱼叉投递与 LNK 无窗执行链（伪装韩国国税退税支付通知书快捷方式 + `conhost.exe --headless` 隐身拉起 PowerShell + 多层十六进制混淆参数化下载执行器）
* **活跃时间与地区**：2026 年 12 月 3 日首次在野捕获（与 2026 年 11 月 29 日捕获的同源变体 `fb0be85c` 形成连续行动；关联主事件档案：`[[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]]`） · 针对韩国语政企与税务相关目标 · 样本指标：LNK 文件体积 8,607 字节
* **涉事软件与样本**：
  * **归因组织与恶意家族**：朝鲜（DPRK）**Kimsuky（Emerald Sleet）** / `Kimsuky-LNK`
  * **原始诱饵文件名**：`국세환급금지급통지서.lnk`（韩文含义：“国税退税款支付通知书”）
  * **ShellLink 与命令行特征**：Windows `.lnk` 快捷方式（`8,607` 字节）；目标路径 `C:\WINDOWS\System32\conhost[.]exe`；内嵌命令行 `conhost[.]exe --headless cmd /c powershell -command $KMWSDKMOg='<多层十六进制串>'`（外部捕获情报另记录 `ShowCommand=7` / `SW_SHOWMINNOACTIVE` 与 `padding=0`）
  * **解码后载荷特征**：包含 `System[.]Net[.]Web`、`DownloadString(`、`set-content`、`-ExecutionPolicy Bypass`、`-File`、`-w[indowstyle]` 及环境参数 `$env:userdomain`、`$env:username`
  * **样本哈希与本地样本总库路径**：
    * 主载荷 LNK SHA-256：`62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63`
    * 来源池：`MalwareBazaar_Live`（归档密码 `infected`）
    * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-LNK_62fd766e66c1_62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.zip`
    * 样本总库载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-LNK_62fd766e66c120dd.lnk`
    * 本地解包实体：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\62fd766e66c120dd\62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：韩文国税退税通知诱饵投递

* **行为序列与强迫交互**：
  1. 2026 年 12 月 3 日在野捕获的 Kimsuky（Emerald Sleet）行动中，攻击者面向韩国语目标投递伪装为官方税务文书的 Windows 快捷方式 `국세환급금지급통지서.lnk`（与 2026 年 11 月 29 日变体 `fb0be85c` 共用韩文退税主题）。
  2. 受害者误以为该文件为国税退税支付通知书而双击打开，触发快捷方式执行链。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名文案（外部捕获元数据）】**
> * `"국세환급금지급통지서.lnk"`（韩文直译：国税退税款支付通知书）

#### 阶段 2：`conhost --headless` 隐身拉起 PowerShell

* **行为序列与强迫交互**：
  1. 受害者双击该 8,607 字节 `.lnk` 文件后，快捷方式并非打开文档，而是调用系统控制台宿主 `C:\WINDOWS\System32\conhost[.]exe`。
  2. 通过 `--headless` 参数以无头隐藏模式拉起 `cmd /c powershell -command`（外部捕获情报另记录 `ShowCommand=7` 即 `SW_SHOWMINNOACTIVE` 静默最小化设置），避免显式命令行黑框弹窗引起受害者警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面弹出文案（快捷方式借助 `--headless` 参数抑制控制台窗口显示）。

#### 阶段 3：多层十六进制混淆解码与宿主环境参数化回连

* **行为序列与强迫交互**：
  1. `powershell -command` 执行传入变量 `$KMWSDKMOg` 中嵌入的多层十六进制编码字符串。
  2. 经多轮十六进制解码后，脚本构造 `System[.]Net[.]Web` 客户端并调用 `DownloadString(` 从远端地址拉取下一阶段载荷，同时读取受害主机环境变量 `$env:userdomain` 与 `$env:username` 对请求进行受害者环境参数化标识。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：绕过执行策略落盘并静默执行二阶段载荷

* **行为序列与强迫交互**：
  1. 解码后的脚本逻辑使用 `set-content` 将下载的载荷内容写入本地文件。
  2. 随后以 `-ExecutionPolicy Bypass` 绕过 PowerShell 脚本执行策略限制，结合 `-w[indowstyle]` 隐藏窗口及 `-File` 参数静默运行落盘脚本，完成后续渗透载荷激活。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Windows ShellLink（LNK）实测命令行与解码片段**：
  ```text
  文件大小: 8,607 bytes
  SHA-256:  62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63
  目标路径: C:\WINDOWS\System32\conhost[.]exe
  内嵌命令: conhost[.]exe --headless cmd /c powershell -command $KMWSDKMOg='<多层十六进制串>'
  ```
* **多层十六进制载荷解码关键行为原语**：
  * 网络拉取与环境参数化：`System[.]Net[.]Web`、`DownloadString(`、`$env:userdomain`、`$env:username`
  * 落盘与策略绕过执行：`set-content`、`-ExecutionPolicy Bypass`、`-File`、`-w[indowstyle]`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样逆向归档（原档案未附外部网页报告 URL；关联主事件档案见 `wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md`）。
* **真实下载样本**：
  * `Kimsuky-LNK`（`국세환급금지급통지서.lnk`）| SHA-256：`62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63` | 来源：`MalwareBazaar_Live` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-LNK_62fd766e66c1_62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-LNK_62fd766e66c120dd.lnk`
