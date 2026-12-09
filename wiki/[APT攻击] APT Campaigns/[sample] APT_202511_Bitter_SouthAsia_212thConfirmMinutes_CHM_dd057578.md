# [sample] 南亚 Bitter（T-APT-17）组织“第 212 次会议确认纪要”武器化 CHM 实样（212th_Confirm_Minutes.chm）

* **攻击类型**：APT 定向鱼叉攻击（恶意编译帮助文档 `.chm` 投递与系统可信组件 `hh.exe` 滥用）
* **活跃时间与地区**：2025-11-13 首次捕获 · 南亚背景组织面向中亚/东亚外交、能源与军工目标定向投递（原文未披露具体发案数或感染量）
* **涉事软件与样本**：伪装载体 `212th_Confirm_Minutes.chm`（Windows 编译帮助文件 `chm`，`412,628` 字节，魔数 `49545346` / `ITSF`）；威胁组织 `Bitter`（蔓灵花 / `T-APT-17`），家族标签 `Bitter-CHM-Spearphish`（情报关联下游载荷 `MiyaRAT` / `BitterRAT`）；系统执行程序 `hh.exe`；SHA-256 `dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Bitter-CHM-Spearphish_dd057578e314_dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Bitter-CHM-Spearphish_dd057578e314f946.chm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：会议纪要主题鱼叉投递

* **行为序列与强迫交互**：
  1. 攻击者以政府/军工委员会“第 212 次会议确认纪要”为主题制作鱼叉邮件附件 `212th_Confirm_Minutes.chm`，定向投递至外交、能源与军工相关目标。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `212th_Confirm_Minutes.chm`（“第 212 次会议确认纪要”）

#### 阶段 2：诱导双击激活系统组件 `hh.exe`

* **行为序列与强迫交互**：
  1. 目标用户双击打开 `.chm` 附件后，Windows 默认调用系统自带可信帮助查看器 `hh.exe` 解析 `ITSF/MSCompressed` 容器。
  2. 该机制借助 `hh.exe` 的系统信任属性绕过 Office 宏默认禁用限制，同时渲染容器内的 `/output.html` 与 `212th_confirm_minutes` 节结构作为掩护界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（容器内文本受 LZX 压缩，静态字节层未直接提取明文内容）。

#### 阶段 3：隐蔽触发控件执行链

* **行为序列与强迫交互**：
  1. 情报分析指出，该类 Bitter 武器化 CHM 在展示掩护文档的同时，静默触发内嵌 ActiveX `Shortcut` 或脚本执行链，以调用命令行或 `msiexec` 安装组件拉取远端载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控载荷拉取与驻留

* **行为序列与强迫交互**：
  1. 根据组织既有战术归类，后续执行链用于向目标主机下载并部署 Bitter 定制远控程序（如 `MiyaRAT` / `BitterRAT`）以建立长期窃密控制通道（注：本实样内嵌外链与具体命令需解压 LZX 流或动态执行后进一步观测）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ITSF/LZX 高压缩容器边界**：样本具备合法 `ITSF` 魔数头（`49545346`），体积为 `412,628` 字节，内部通过 `MSCompressed`（LZX）流封装 `/output.html` 与 `212th_confirm_minutes` 主题节结构；原始字节可打印字符占比仅 `0.155`，导致未解压状态下的静态字符串与正则扫描无法直接读取内部 URL、脚本或诱饵正文。
* **系统可信组件滥用**：不依赖 Office 宏启用交互，直接依托操作系统内置的 `hh.exe` 解析并执行容器内容，规避传统文档宏策略限制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045/`
  * 完整 SHA-256：`dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Bitter-CHM-Spearphish_dd057578e314_dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Bitter-CHM-Spearphish_dd057578e314f946.chm`
  * 语料库离线归档路径：[dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.chm](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dd057578e314f946/dd057578e314f94674eeb319b2b16cfab56ab6103b1332dc5459694d74226045.chm)
