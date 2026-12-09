# [sample] Windows_202303_AuroraStealer_117KB_VBScriptDictPRNG_MSHTA_HTA_a774163c（畸形 Meta 头与双重数组混淆 HTA 加载窃密木马）

* **攻击类型**：Windows HTA 脚本投递与信息窃取加载（`mshta.exe` 执行载体 · 畸形 HTML Meta 绕过、伪随机冗余混淆与 PowerShell 内存解码下载执行）
* **活跃时间与地区**：2023-03-28（MalwareBazaar 首次捕获） · 具体受害地区、感染规模与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：伪装载体 `mshta.hta`（HTML Application，117,744 字节 / 860 行，空 `<div>`/`<body>` 节点，无 UI 表单） · 恶意家族 `AuroraStealer`（外部情报标签归因，`AuroraStealer-VBSObf-HTA`；本地 HTA 字节层为通用混淆下载加载框架） · 落地路径 `%AppData%\2023.exe.exe` · 远程下载信道：硬编码外部 IP HTTP 载荷分发端点（分析已脱敏） · 实样 SHA-256：`a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f`（MD5：`cc504d2b599df93f30cf9fe27cb00ce2`） · 原始加密归档 SHA-256：`3ce1aa5d15f96702a5948819f5465964d214aff370f09a3e4cd04ff7cbb60cba` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AuroraStealer-VBSObf-HTA_a774163cffc4_a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AuroraStealer-VBSObf-HTA_a774163cffc40309.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒工具下载触发 `mshta.hta` 投递

* **行为序列与强迫交互**：
  1. 攻击者通过伪装软件下载站或搜索引擎导流等方式，将武器化 HTML 应用命名为系统合法工具名 `mshta.hta` 诱导用户下载并打开。
  2. 样本 HTML 主体仅包含空的 `<div></div>` 与 `<body></body>` 标签，未构建任何密码输入框、登录页面或欺骗性交互弹窗，属于静默执行投递载体。
* **真实诱骗原话 / 界面文案**：

> **【仿冒系统工具文件名】**
> * `"mshta.hta"`（借 Windows 合法宿主名称命名的 HTA 载荷文件）

#### 阶段 2：畸形 Meta 头与大量无效函数干扰静态解析

* **行为序列与强迫交互**：
  1. 用户打开 `.hta` 文件后由 `mshta.exe` 解析运行。文件头部采用带不规则空格的 `<meta content="text / html; charset = utf - 8" http-equiv="Content - Type" />` 破坏常规字符串正则匹配。
  2. 117 KB 脚本主体中掺杂大量基于 `CreateObject("Scripting.Dictionary")`、`Split(...)` 与 `Randomize`/`Rnd` 的冗余死代码函数，以及多组解码后仅为随机字母垃圾串的 `Array(...)` 块，用于膨胀体积并干扰静态特征提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：整数偏移解码拉起隐藏 PowerShell 下载器

* **行为序列与强迫交互**：
  1. 脚本核心函数 `yluKAcbIlOGO` 调用解码器 `oDwaRhgPl`，通过减去固定偏移常量 `75726` 并经 `Chr(...)` 逐字符还原出两段字符串：`Wscript.Shell` 对象名以及 `powershell.exe -ExecutionPolicy UnRestricted` 命令行。
  2. 随后通过 `Wscript.Shell.Run(..., 0, true)` 在完全隐藏窗口模式下执行 PowerShell 脚本，并随即调用 `self.close()` 关闭 HTA 窗口以避免受害者察觉异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：二次解码远程拉取可执行载荷并窃密

* **行为序列与强迫交互**：
  1. 内嵌 PowerShell 函数继续使用二次常量偏移（`- 53201`）还原出 `Net.WebClient` 类型名与远程载荷下载地址，在启用 `TLS12` 后下载二阶段载荷并写入 `%AppData%\2023.exe.exe`。
  2. 执行前判断扩展名是否为 `.dll`（是则经 `rundll32.exe` 加载，否则通过 `Start-Process` 启动），最终植入 `AuroraStealer`（外部情报标签归因）窃取浏览器凭据、加密货币钱包及远程桌面配置数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **畸形标签、垃圾混淆与双层整型数组解码骨架（实测提取自 `a774163c...hta`，117,744 字节）**：
  * 与单纯的 `Scripting.Dictionary` + `Rnd` 表面混淆不同，实样将其用作干扰载荷的死代码掩护，真实执行流采用两级固定整型偏移解码并经隐藏窗口转交 PowerShell 拉取载荷：
```text
Malformed Header : <meta content="text / html; charset = utf - 8" http-equiv="Content - Type" />
Decoy Padding    : CreateObject("Scripting.Dictionary") + Split() + Int(...*Rnd+...) + junk Array(...)
Stage-1 Decoder  : oDwaRhgPl() -> Chr(elem - 75726) -> "powershell.exe -ExecutionPolicy UnRestricted ..."
Hidden Launch    : CreateObject("Wscript.Shell").Run(cmd, 0, true) ; self.close()
Stage-2 PS Drop  : [char](elem - 53201) -> Net.WebClient (TLS12) -> %AppData%\2023.exe.exe -> Start-Process / rundll32
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地 HTA 样本的静态分析档案）。
* **真实下载样本**：
  * **来源池与原始信息**：`live_malwarebazaar` · 原始样本名 `mshta.hta` · 捕获日期 `2023-03-28` · 外部情报家族标签 `AuroraStealer`
  * **SHA-256（实样）**：`a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f`（MD5：`cc504d2b599df93f30cf9fe27cb00ce2`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AuroraStealer-VBSObf-HTA_a774163cffc4_a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AuroraStealer-VBSObf-HTA_a774163cffc40309.hta`
  * **本地历史归档样本路径**：[a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a774163cffc40309/a774163cffc40309ec4399c67a0c24a6c3194695c881429fb62c6019f8b7f66f.hta)
