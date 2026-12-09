# [sample] 南亚 Patchwork 组织仿冒巴基斯坦内阁域名“涉嫌内部舞弊”LNK 与 VLC DLL 侧载实样（Suspected_Internal_Fraud.lnk）

* **攻击类型**：APT 定向鱼叉攻击（恶意 `.lnk` 快捷方式投递、PowerShell 空单引号拆词混淆与 VLC 白加黑 DLL 侧载）
* **活跃时间与地区**：2025-12-09 情报标注首次捕获 · 南亚背景组织面向巴基斯坦政府相关目标定向投递（原文未披露具体发案数或感染量）
* **涉事软件与样本**：伪装载体 `Suspected_Internal_Fraud.lnk`（Windows 快捷方式 `lnk`，`4,240` 字节，魔数 `0x4c000000`）；掩护文档 `Suspected_Internal_Fraud.pdf`；涉事白程序与侧载模块 `vlc.exe`、`libvlc.dll`（临时落地名 `lama`、`lake`）；引用浏览器字符串 `%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge[.]exe`；威胁组织 `Patchwork`（Dropping Elephant），家族标签 `Patchwork-VLCSideload-LNK`；仿冒域名（已去活）`hxxps://cabinetdivisionpakgov[.]org/download/fetch/list8/11712/view/a04fc0f4-...`；计划任务名 `WindowsErrorReport`；SHA-256 `79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork-VLCSideload-LNK_79192cba1c70_79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork-VLCSideload-LNK_79192cba1c7037e1.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：内部舞弊审查恐吓诱饵投递

* **行为序列与强迫交互**：
  1. 攻击者以“涉嫌内部舞弊调查”为由投递快捷方式文件 `Suspected_Internal_Fraud.lnk`，利用审计追责与违规调查心理制造点击紧迫感。
  2. 样本二进制字符串中包含 `%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge[.]exe` 路径引用，用于配合文档浏览场景掩护执行。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `Suspected_Internal_Fraud.lnk`（“涉嫌内部舞弊”）

#### 阶段 2：双击启动 PowerShell 并前台展示掩护 PDF

* **行为序列与强迫交互**：
  1. 目标双击 `.lnk` 后，快捷方式通过相对路径 `..\..\..\..\Windows\System32\WindowsPowerShell\v1[.]0\powershell[.]exe` 拉起 PowerShell，并设置 `$ProgressPreference = 'SilentlyContinue'` 抑制下载进度显示。
  2. 命令链从仿冒巴基斯坦内阁司域名 `hxxps://cabinetdivisionpakgov[.]org/download/fetch/list8/11712/view/a04fc0f4-...` 拉取掩护文档并保存至 `C:\Users\Public\Suspected_Internal_Fraud[.]pdf`。
  3. 随即通过 `Start-Process`（拆词写法 `s''ap''s`）在前台打开该 PDF 并复制到当前目录，借真实可读文档消除目标怀疑。
* **真实诱骗原话 / 界面文案**：

> **【掩护文档文件名】**
> * `Suspected_Internal_Fraud.pdf`

#### 阶段 3：后台落地 VLC 白程序与恶意侧载 DLL

* **行为序列与强迫交互**：
  1. 与前台展示掩护文档并行，命令链继续从同一仿冒域名分别下载两个载荷文件至 `C:\Windows\Tasks\lama` 与 `C:\Windows\Tasks\lake`。
  2. 通过重命名指令分别将其改名为合法签名程序 `vlc[.]exe` 与恶意 `libvlc[.]dll` 并留存于 `C:\Windows\Tasks\` 目录，构成标准 DLL 侧载执行环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：计划任务持久化与痕迹清理

* **行为序列与强迫交互**：
  1. 脚本利用计划任务工具创建每分钟触发一次的任务，任务名伪装为系统错误报告组件 `WindowsErrorReport`，触发目标指向 `C:\Windows\Tasks\vlc` 以持续加载恶意侧载模块。
  2. 命令行末尾包含通配符清理命令片段，试图抹除投递阶段的快捷方式痕迹。
* **真实诱骗原话 / 界面文案**：

> **【伪装计划任务名称】**
> * `WindowsErrorReport`

---

### 真实样本静态逆向与代码对抗特征

* **PowerShell 空单引号拆词混淆**：快捷方式内嵌的 UTF-16LE 命令行全面采用空单引号拆词规避静态关键字匹配，包括下载指令 `iw''r`、进程启动 `s''ap''s`、重命名 `r''e''n`、复制 `c''p''i`、动态命令解析 `&(g''cm sch*) /c''r''e''a''te` 以及清理片段 `e''r''a''s''e *d[.]?n?`（该清理片段在字节末尾呈截断状态）。
* **多路径兼容与白加黑侧载**：目标程序路径采用四级相对回退拼接 `..\..\..\..\Windows\System32\WindowsPowerShell\v1[.]0\powershell[.]exe` 适配不同工作目录；通过将 `vlc[.]exe` 与定制 `libvlc[.]dll` 同置于可写系统任务目录 `C:\Windows\Tasks\`，借白程序合法数字签名规避静态可执行文件白名单拦截，并以分钟级计划任务（`/sc minute`）维持驻留。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7/`
  * 完整 SHA-256：`79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork-VLCSideload-LNK_79192cba1c70_79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork-VLCSideload-LNK_79192cba1c7037e1.lnk`
  * 语料库离线归档路径：[79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/79192cba1c7037e1/79192cba1c7037e1fe15dbf50bb2b3a96e53a85fbcbd2ce229af0efacdcb73c7.lnk)
