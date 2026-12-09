# [sample] Windows 2026-12 GuLoader 商贸询价单 RFQ1100221 .vbs 词内令牌替换与 PowerShell 构造实样（f75debc2）

* **攻击类型**：其他用户行为诱骗 · B2B 询价单伪装脚本投递与词内令牌替换加载（执行 / 防御规避）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签：`GuLoader, vbs`） · 原档案记录面向商贸采购业务的询价单诱饵（与同日银行水单样本 `8e047f0f` 模板同源）；具体受害地区、感染人数与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵脚本与载体**：原档案记录投递文件名 `RFQ1100221-03122621.vbs`（实测体积 `56,545` 字节 / `349` 行明文 VBScript，文件头 ASCII 为 `Involvem`）
  * **恶意家族与签名块**：情报归属 `GuLoader`（`GuLoader-TokenReplace-VBS`）；文件第 276–349 行附带 `'' SIG ''` Authenticode 签名块，内含自签风格证书主体 `O=Frounce`、`OU=Adverbialernes Thyrostraca Ritornellos`、`CN=Frounce`（有效期 `2026-10-07` 至 `2027-10-07`）
  * **动态中转与网络边界**：明文脚本层无硬编码 C2 URL；经进程环境变量 `Rundpindes` 与 `Crumbled216` 传递二阶段 PowerShell 指令，并按系统架构定位 `powershell.exe` 隐藏执行
  * **SHA-256**：`f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58`（本地原始归档 ZIP SHA-256：`ab6ba06f34996a84239efe1b528043faebe7dc4ec9085b3c2e5affca871a6b65`，体积 `30,378` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-TokenReplace-VBS_f75debc287ea_f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-TokenReplace-VBS_f75debc287ea2834.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：日期编号询价单 `.vbs` 投递与宿主触发

* **行为序列与强迫交互**：
  1. 攻击者以包含询价编号与日期编码的 `RFQ1100221-03122621.vbs` 冒充商贸询价单附件投递目标企业，诱导采购或外贸业务人员双击查验。
  2. 脚本尾部附带 `'' SIG ''` 签名注释块以伪装签名结构，文件本身由 Windows 脚本宿主 `wscript.exe` 直接解释运行。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案记录）】**
> * `"RFQ1100221-03122621.vbs"`（商贸询价单 Request for Quotation 编号命名）
>
> **【签名块内嵌证书主体字段（解码自本地实样第 276–349 行 DER 证书）】**
> * `"O=Frounce"` / `"OU=Adverbialernes Thyrostraca Ritornellos"` / `"CN=Frounce"`（签名证书组织、部门与公用名字段）

#### 阶段 2：`Caps` 元音令牌替换拼装与循环延时还原

* **行为序列与强迫交互**：
  1. 文本首部通过变量 `Involvements` 逐行拼接包含 `$trepunktsselen179`、`$pupas = [Math]::Abs(-26391)` 等噪声与丹麦语标识符的 PowerShell 载荷字符串，并穿插大量 `Underlegenheden` 等丹麦语/英语乱码注释。
  2. 攻击者将 PowerShell 关键词中的字母 `o` 统一替换为 `Caps`（如 `functiCapsn`、`ICapsdatiCapsns`、`fCapsdbCapsldfan`），随后在 `0` 至 `2,152,515` 次循环内调用 `Replace(Involvements,"Caps","o")` 兼具运行耗时与字符还原效果，并配合步长 5 的 `Nonreviewable` 截取函数解析系统路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：环境变量中转、隐藏 PowerShell 执行与静态边界

* **行为序列与强迫交互**：
  1. 脚本经 `WScript.Shell` 写入进程环境变量 `Rundpindes` 与 `Crumbled216` 暂存还原后的指令，检查 `PROCESSOR_ARCHITECTURE` 选定 32/64 位 `powershell.exe` 路径后，通过动态 `Execute` 触发 `Run(..., 0)` 隐藏窗口启动。
  2. 静态边界说明：本 `.vbs` 实样为静默无界面投递器（不含假密码框或登录 UI），明文层未包含 C2 下载链接；下游反射注入 `GuLoader` 壳体与凭据窃密载荷归属依据原档案情报记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本结构与令牌替换锚点（核验自本地实样 `f75debc2...vbs`，56,545 字节）**：

```text
Format     : Plaintext VBScript (349 lines, 56,545 bytes, magic: 496e766f6c76656d) + '' SIG '' block (L276-349, CN=Frounce)
Token Sub  : In-word vowel replacement "o" <-> "Caps" ("functiCapsn" / "ICapsdatiCapsns") + Danish chaff comments
Delay/Loop : 2,152,515-iteration Replace(Involvements,"Caps","o") + step-5 substring decoder Nonreviewable(...)
Staging    : WScript.Shell Process Environment ("Rundpindes", "Crumbled216") + arch-aware PowerShell path
Exec Sink  : Dynamic Execute("...Run(..., 0)") launching hidden window PowerShell
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：在词内插入固定字符标记打破静态关键字匹配，结合百万级循环拖延与进程环境变量中转，在规避常规正文正则扫描的同时避免命令行明文暴露完整脚本。
  * **防御缓解措施**：静态解析时应对大段字符串拼接配合重复 `Replace` 循环、步长截取路径重构及 `Environment("Process")` 注入特征判定高危，并在终端侧拦截 `wscript.exe` 向进程环境变量写入指令并隐藏启动 `powershell.exe`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58/](https://bazaar.abuse.ch/sample/f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58/)
  * **SHA-256**：`f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58`（本地归档 ZIP SHA-256：`ab6ba06f34996a84239efe1b528043faebe7dc4ec9085b3c2e5affca871a6b65`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-TokenReplace-VBS_f75debc287ea_f75debc287ea28342f47d8cf54b0eaea123cd33dd0e60a46d8995e143e516b58.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-TokenReplace-VBS_f75debc287ea2834.vbs`
