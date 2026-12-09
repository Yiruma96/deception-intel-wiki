# [sample] APT_Kimsuky_2026Nov_8MBPolyglotLNK_18e8b4e0（2026-11-06 朝鲜 Kimsuky 8.91MB 膨胀多态快捷方式 ATTACH_83920174.lnk 与数值偏移 PowerShell 加载器）

* **攻击类型**：国家级 APT 超大体积膨胀 LNK 投递与混淆脚本加载（8.91 MB 异常膨胀快捷方式 + 韩文 Hangul HWP 文档属性伪装 + 数值偏移编码 PowerShell Stager）
* **活跃时间与地区**：2026 年 11 月 6 日首次在野捕获（关联主事件档案：`[[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]]`） · 针对韩国语/Hangul 文档使用环境目标 · 样本指标：LNK 文件体积高达 8,914,686 字节（约 8.91 MB，较常规 1–3 KB 快捷方式膨胀约 4,000 倍）
* **涉事软件与样本**：
  * **归因组织与恶意家族**：朝鲜（DPRK）**Kimsuky（Emerald Sleet）** / `Kimsuky-LNK`
  * **原始诱饵文件名与内嵌文档属性**：`ATTACH_83920174.lnk`；文件体内夹杂韩文 Hangul 文档属性伪装字符串 `CType: Hangul Document`、`Size: 2.84 KB`、`Date modified: 10/20/2023 11:23`
  * **ShellLink 与目标路径特征**：标准 Windows ShellLink 文件（头魔数 `4c000000 01140200`，`8,914,686` 字节）；目标路径明文指向 `%windir%\system32\WindowsPowerShell\v1[.]0\powershell[.]exe`（外部捕获情报另记录 `ShowCommand=7` / `SW_SHOWMINNOACTIVE` 与 `padding=0`）
  * **混淆载荷特征**：包含空格分隔大段数值序列变量 `$VIUSBvejbawf = "139 39 43 39 32 70 26 38 ..."`（Kimsuky 惯用的数值偏移编码 PowerShell Stager）
  * **样本哈希与本地样本总库路径**：
    * 主载荷 LNK SHA-256：`18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55`
    * 来源池：`MalwareBazaar_Live`（归档密码 `infected`）
    * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-LNK_18e8b4e09db3_18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.zip`
    * 样本总库载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-LNK_18e8b4e09db35595.lnk`
    * 本地解包实体：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\18e8b4e09db35595\18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：邮件附件与韩文 Hangul 文档属性伪装投递

* **行为序列与强迫交互**：
  1. 2026 年 11 月 6 日在野捕获的 Kimsuky 投递行动中，攻击者通过邮件投递名为 `ATTACH_83920174.lnk` 的快捷方式附件，并在文件内混入韩文 Hangul（HWP）文档属性伪装字段（`CType: Hangul Document`、`Size: 2.84 KB`、`Date modified: 10/20/2023 11:23`），诱导受害者误以为是公文附件而双击打开。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名与内嵌文档属性伪装文案（外部捕获文件名 & 本地样本实测字符串）】**
> * 外部捕获附件名：`"ATTACH_83920174.lnk"`
> * 文件内嵌文档属性伪装字段：`CType: Hangul Document`、`Size: 2.84 KB`、`Date modified: 10/20/2023 11:23`

#### 阶段 2：8.91 MB 巨型体积膨胀规避静态与网关检测

* **行为序列与强迫交互**：
  1. 常规合法 Windows `.lnk` 快捷方式文件大小通常仅为 1–3 KB，而本样本在标准 ShellLink 文件头（魔数 `4c000000 01140200`）尾部拼接数兆字节数据，使文件整体膨胀至 `8,914,686` 字节（约 8.91 MB，放大约 4,000 倍），旨在绕过对文件体积敏感的安全网关、沙箱检测限制与静态特征提取器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默触发 PowerShell 与数值偏移编码 Stager 执行

* **行为序列与强迫交互**：
  1. 受害者双击快捷方式后，ShellLink 链接目标直接指向系统 PowerShell 解释器 `%windir%\system32\WindowsPowerShell\v1[.]0\powershell[.]exe`（外部捕获情报记录配置为 `ShowCommand=7` 即 `SW_SHOWMINNOACTIVE` 静默最小化执行）。
  2. 载荷内嵌入以空格分隔的超大段整数序列变量 `$VIUSBvejbawf = "139 39 43 39 32 70 26 38 ..."`，通过数值偏移编码混淆 PowerShell 加载器逻辑；依据同类 Kimsuky 膨胀多态 LNK 手法，执行后按偏移切片释放掩护诱饵文档与二阶段恶意载荷。（注：本地静态分析仅直接提取到未解码的数值偏移序列与 Hangul 属性伪装字符串，具体明文逻辑需在运行期动态还原。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Windows ShellLink（LNK）实测结构与体积膨胀锚点**：
  ```text
  文件大小: 8,914,686 bytes (约 8.91 MB，常规 LNK 体积约 1-3 KB)
  SHA-256:  18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55
  魔数头:   4c000000 01140200 (标准 Windows ShellLink)
  目标路径: %windir%\system32\WindowsPowerShell\v1[.]0\powershell[.]exe
  ```
* **内嵌数值偏移 PowerShell Stager 与诱饵属性伪装字符串**：
  ```powershell
  $VIUSBvejbawf = "139 39 43 39 32 70 26 38 ..."
  ```
  ```text
  CType: Hangul Document
  Size: 2[.]84 KB
  Date modified: 10/20/2023 11:23
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样逆向归档（原档案未附外部网页报告 URL；关联主事件档案见 `wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md`）。
* **真实下载样本**：
  * `Kimsuky-LNK`（`ATTACH_83920174.lnk`）| SHA-256：`18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55` | 来源：`MalwareBazaar_Live` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-LNK_18e8b4e09db3_18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-LNK_18e8b4e09db35595.lnk`
