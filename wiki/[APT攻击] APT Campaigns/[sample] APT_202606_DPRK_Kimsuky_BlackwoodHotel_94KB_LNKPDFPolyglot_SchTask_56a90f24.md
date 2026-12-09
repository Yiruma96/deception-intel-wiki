# [sample] APT 2026-06 朝鲜 Kimsuky 94 KB 多态文档 LNK Shadows of BlackwoodHotel.pdf.lnk（内嵌 FlateDecode PDF + 格式化拆词计划任务实样）

* **攻击类型**：APT 鱼叉式钓鱼（Spearphishing）· 双扩展名伪装快捷方式（`.pdf.lnk`）与 PDF 多态复合体（Polyglot）持久化投递
* **活跃时间与地区**：2026-06-18 首次捕获（与 Kimsuky 40 KB 双偏移凯撒脚本 `ynteok4g.idw.ps1` 同日捕获） · 关联朝鲜 Kimsuky（Emerald Sleet）针对智库学者、记者及出版评审相关人员的定向行动（原文未披露具体受害人数量或受影响机构分布）
* **涉事软件与样本**：伪装为出版稿件/文学评审 PDF 文档的快捷方式 `Shadows of BlackwoodHotel.pdf.lnk`（`94,489` B，家族归类 `Kimsuky-LNKPDF-Polyglot`，情报标签 `Kimsuky, lnk`）；命令行滥用 `powershell.exe`、`wscript.exe` 与 `Microsoft.PowerShell` 类及计划任务组件；关联分片 URL 指标 `'http','://','c','h[.]100','0','1mb'`（已去活）；SHA-256 为 `56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5`；本地样本总库路径为 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-LNKPDF-Polyglot_56a90f247ccf_56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-LNKPDF-Polyglot_56a90f247ccffb63.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以出版稿件 / 文学评审名义投递双扩展名 LNK 诱饵

* **行为序列与强迫交互**：
  1. 攻击者以出版稿件、文学作品评审或媒体约稿名义构造诱饵文件 `Shadows of BlackwoodHotel.pdf.lnk`（`94,489` 字节）。
  2. 利用 Windows 资源管理器默认隐藏已知文件扩展名（`.lnk`）的交互特性，使文件在视觉上呈现为普通 PDF 文档 `Shadows of BlackwoodHotel.pdf`，诱导目标学者或评审人员双击打开（原档案未披露具体邮件正文）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：释放并展示内嵌真实 PDF 掩护稿件以消除怀疑

* **行为序列与强迫交互**：
  1. 受害者双击 `.lnk` 快捷方式后，系统触发内置 `powershell.exe` 命令行载荷。
  2. 脚本首先从 `.lnk` 文件自身尾部（`94,489` 字节内部附加段）切出完整封装的 `/FlateDecode` 压缩 PDF 掩护文档并在前台打开展示，使受害者看到正常可阅读的稿件内容，从而掩盖后台静默执行的恶意动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：分片拼接网络载荷并注册 `wscript.exe` 计划任务持久化

* **行为序列与强迫交互**：
  1. 在前台呈现掩护 PDF 的同时，PowerShell 命令行通过分段 Base64 字符碎片数组与格式化拆词拼接下载指令与外部远控地址（明文可观测到 `'http','://','c','h[.]100','0','1mb'` 风格分片串及 `New-Object Microsoft.PowerShell...` 调用）。
  2. 样本进一步在命令行中采用 `-f` 格式化操作符拆分 `wscript.exe` 可执行文件名，企图绕过静态字符串匹配并调用 `New-ScheduledTaskAction` 将间谍脚本注册为指向 `wscript.exe` 的 Windows 计划任务以实现长期持久化驻留（注：静态文本层可直接确认 `powershell.exe`、格式化拆词及计划任务注册语法片段，具体落盘脚本后续外传动作属于动态执行阶段）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **载体格式与多态结构（Polyglot）**：Windows Shell Link（`.lnk`），体积 `94,489` 字节，文件头魔数为标准 `0x4c000000`。相较常规仅数百字节至数 KB 的快捷方式，该样本在 `.lnk` 尾部直接拼接嵌入了完整 PDF 对象流，静态字节中可直接检出 PDF 压缩流结构标识：
  ```text
  <</Type /ObjStm ... /Filter /FlateDecode>>
  ```
* **PowerShell 格式化拆词与分段混淆特征**：
  * 命令行通过分段 Base64 字符碎片数组与格式化字符串拆分规避特征检测，明文静态特征包括：
    * `powershell.exe` 与 `New-Object Microsoft.PowerShell...` 类调用；
    * 计划任务动作注册的 `-f` 格式化拆词写法：
      ```powershell
      New-ScheduledTaskAction -Execute ('{0}{1}{2}{3}{4}' -f 'ws','crip','t','.ex','e')
      ```
    * 需拼接还原的 HTTP 下载地址分片数组：
      ```text
      'http','://','c','h[.]100','0','1mb'
      ```
      （原档案指出，由于采用数组拆词拼接，常规基于完整 URL 正则的静态提取器易漏报该连接目标）。
* **关联父事件档案**：`wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原文未附外部网页报告链接（本档案为单包样本静态实证记录，关联父事件见同目录 `[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[MalwareBazaar（SHA-256：56a90f24）](https://bazaar.abuse.ch/sample/56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5/)
  * 完整 SHA-256：`56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-LNKPDF-Polyglot_56a90f247ccf_56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-LNKPDF-Polyglot_56a90f247ccffb63.lnk`
