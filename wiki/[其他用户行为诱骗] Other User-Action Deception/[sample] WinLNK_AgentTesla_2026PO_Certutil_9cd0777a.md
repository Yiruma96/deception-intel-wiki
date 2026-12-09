# [sample] WinLNK_AgentTesla_2026PO_Certutil_9cd0777a（2026-11-12 外贸采购单诱饵 PO-12061723488.lnk：Shell32 文档图标伪装与 Certutil 分段解码投递实样）

* **攻击类型**：其他用户行为诱骗（外贸采购单 LNK 快捷方式欺骗与离地工具链加载 · Initial Access / Execution） · 借采购订单命名与系统文档图标诱导双击，在最小化窗口中调用系统命令行与证书解码工具落地批处理并拉取远端窃密载荷
* **活跃时间与地区**：2026-11-12 首次捕获（MalwareBazaar 归档） · 面向企业外贸与财务端用户；具体受害地域、感染规模与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与 ShellLink 结构**：原始交付文件名 `PO-12061723488.lnk`（Windows 快捷方式，体积 `2,480` 字节；`ShowCommand=7` 即最小化非激活窗口，`IconLocation=shell32.dll` / `IconIndex=21` 伪装文档图标，描述字段 `NameString` 含 `PO-12061723488 Document`，工作目录为 `%TEMP%`）
  * **恶意家族与归类**：`AgentTesla`（MalwareBazaar 情报归档；本地 `.lnk` 为一阶段下载器载体，远端载荷文件未内置于当前单包）
  * **远端分发域名与文件（已去活）**：`hxxps://gatelex[.]com`（拉取诱饵文档 `/uzq[.]pdf` 及载荷文件 `/yqe[.]png`，并在本机展示 `Purchase12.pdf`）
  * **构建机环境痕迹**：ShellLink 追踪块记录 SID `S-1-5-21-3179391453-2675585272-2993820367-500`
  * **SHA-256**：`9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla_9cd0777a512f_9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla_9cd0777a512fedaa.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：B2B 采购订单快捷方式投递与文档图标伪装

* **行为序列与强迫交互**：
  1. 攻击者将恶意快捷方式命名为外贸采购单编号 `PO-12061723488.lnk`，并指定系统动态库图标与伪装文档描述，在默认隐藏 `.lnk` 扩展名的 Windows 界面中呈现为普通商业单据。
  2. 受害者双击快捷方式后，ShellLink 的 `ShowCommand=7`（最小化且不抢占焦点）属性抑制前台黑框弹出，降低操作异常感知。
* **真实诱骗原话 / 界面文案**：

> **【ShellLink 快捷方式属性描述字段（二进制实体实测）】**
> * `"PO-12061723488 Document"`（英语，快捷方式备注描述：“采购订单 PO-12061723488 文档”）

#### 阶段 2：离地工具链十六进制解码落地批处理脚本

* **行为序列与强迫交互**：
  1. 快捷方式通过相对路径拉起系统命令行工具 `cmd.exe`，将参数中内嵌的十六进制字符串写入临时文件，并调用内置系统工具 `certutil` 解码还原为临时批处理文件 `%TEMP%\bke.bat`。
  2. 解码后的批处理脚本采用环境变量片段拼接规避静态 URL 字符串扫描，最终组装出远端分发地址 `hxxps://gatelex[.]com`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（命令行参数及解码逻辑全程在后台静默执行）。

#### 阶段 3：弹出诱饵 PDF 掩护并执行远端二阶段载荷

* **行为序列与强迫交互**：
  1. 批处理脚本通过系统 `curl` 从远端域名分别下载 `/uzq[.]pdf` 诱饵文件与 `/yqe[.]png` 载荷文件至临时目录，随即主动打开 `Purchase12.pdf` 供受害者浏览，以配合此前采购单主题完成视觉遮掩。
  2. 紧接着脚本按时间倒序遍历临时目录最新落盘文件并在后台启动执行，实现后续载荷（据 MalwareBazaar 情报归类为 `AgentTesla` 凭据窃密木马）接入；因远端 `/yqe[.]png` 未随本样本落盘，静态分析边界止步于一阶段下载执行链。
* **真实诱骗原话 / 界面文案**：原文未披露诱饵 PDF 内文及后续界面文案（本地单样本不含密码输入弹窗）。

---

### 真实样本静态逆向与代码对抗特征

* **ShellLink 结构与分段域名拼装锚点**：
  * 样本为标准 `2,480` 字节 `.lnk` 文件，通过系统内建二进制工具实现分段解码与诱饵伴随启动：
```text
ShellLink 头部指标: ShowCommand=7 (SW_SHOWMINNOACTIVE) | IconLocation=shell32.dll (Index 21)
诱饵描述字段: PO-12061723488 Document | WorkingDir: %TEMP%
远端分发特征 (已去活): hxxps://gatelex[.]com (/uzq[.]pdf, /yqe[.]png) -> 伴随展示 Purchase12.pdf
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：依托“图标与描述伪装 + 十六进制编码批处理 + 系统 `certutil`/`curl` 离地工具链 + 诱饵 PDF 同步展示”组合，规避直接投递可执行程序与明文 URL 扫描。
  * **防御缓解措施**：重点监控由邮件或压缩包解压出的 `.lnk` 派生 `cmd.exe`、`certutil.exe` 解码落盘及随后触发 `curl.exe` 访问外网并向 `%TEMP%` 写入可执行文件的进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原样本档案与本地归档实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04`）：[https://bazaar.abuse.ch/sample/9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04/](https://bazaar.abuse.ch/sample/9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla_9cd0777a512f_9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla_9cd0777a512fedaa.lnk`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9cd0777a512fedaa\9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.lnk`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.zip`（解压密码 `infected`）
