# [sample] Action1RMM 二阶段安装向导伪装 HTA 样本（adobe_updaters.hta · Package Wizard 最小化提权加载器 · ffd22e0f）

* **攻击类型**：其他用户行为诱骗（假安装向导 HTA 提权诱骗与商业 RMM 远控静默部署 · 执行 / 权限提升 / 防御规避） · 伪装为软件更新或安装包向导（`Package Wizard`），在后台隐藏窗口后主动探测并诱导用户通过 UAC 提权，随后剥离来源标记并静默下载安装 `wafaction1.msi` 远程监控与管理（RMM）载荷
* **活跃时间与地区**：2026-10-19 首次捕获（MalwareBazaar 归档，标签 `Action1RMM, hta, RMM_Action1`） · 面向 Windows 桌面终端；原始档案未披露具体受害地区、感染数量或涉案金额
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原档案记录交付文件名 `adobe_updaters.hta`（明文 HTA/JScript 脚本，体积 `3,588` 字节，魔数 `0x3c68746d`）；应用头声明 `APPLICATIONNAME="Package Wizard"`，前置关联第 41 波 `Transaction_receipt.pdf` 交易回执诱饵线索
  * **恶意家族与归类**：`Action1RMM-Stage2-HTA`（恶意滥用合法商业远控 `Action1 RMM`；远端安装文件名为 `wafaction1.msi`）
  * **外联与托管端点（已去活）**：`hxxps://user-iota-lake[.]vercel[.]app/payment_receipt[.]pdf`（诱饵预览页）；`hxxps://user-iota-lake[.]vercel[.]app/wafaction1[.]msi`（二阶段 MSI 安装包）
  * **SHA-256**：`ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Action1RMM-Stage2-HTA_ffd22e0f9d49_ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Action1RMM-Stage2-HTA_ffd22e0f9d49e330.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：交易回执与安装向导伪装触发 HTA 执行

* **行为序列与强迫交互**：
  1. 据原档案记录，攻击者依托托管于 Vercel 云服务的交易回执诱饵引导受害者下载并解压出 `adobe_updaters.hta`（`3,588` 字节）。
  2. 双击启动后，`mshta.exe` 加载 `<HTA:APPLICATION>` 标签，以 `"Package Wizard"` 作为应用名称，并将窗口状态预设为最小化且禁用最大化与最小化按钮；脚本启动入口 `bootSetup()` 随即调用 `parkWin()` 将窗口尺寸缩至 `1×1` 并移出可视屏幕坐标（`-32000, -32000`）。
* **真实诱骗原话 / 界面文案**：

> **【HTA 应用标题与投递文件标识（提取自实样头部与原档案记录）】**
> * `APPLICATIONNAME="Package Wizard"`（英语，“安装包向导”）
> * 原档案记录交付文件名：`"adobe_updaters.hta"`；代码内嵌诱饵路径 `"payment_receipt.pdf"`（英语，“付款收据”）

#### 阶段 2：权限探测与强制 UAC 提权重启

* **行为序列与强迫交互**：
  1. 脚本内部 `checkAdmin()` 函数静默探测当前进程是否已具备本地管理员权限，并校验命令行是否已携带 `/repaired` 标记。
  2. 若当前处于非管理员权限上下文，脚本通过 `Shell.Application` 触发针对自身的提权请求（向用户弹出 UAC 权限确认框并以管理员身份重启 `mshta.exe`），从而将交互焦点伪装为软件“修复/安装”所需的正常授权。
* **真实诱骗原话 / 界面文案**：原文未披露额外的图形文字弹窗（依赖系统原生 UAC 授权框配合 `"Package Wizard"` 标识诱导确认）。

#### 阶段 3：剥离来源标记、前台打开回执诱饵并静默部署 RMM

* **行为序列与强迫交互**：
  1. 获取提权上下文后，脚本尝试清除自身文件的 Mark-of-the-Web（`Zone.Identifier`）备用数据流，随后在前台打开位于 `user-iota-lake[.]vercel[.]app` 的付款回执 PDF 链接以转移用户注意力。
  2. 与此同时，脚本借助系统自带工具将同域名下的 `wafaction1.msi` 拉取至 `%TEMP%` 目录，同样清除下载文件的来源标记后静默执行安装包（无界面且不自动重启），使攻击者获得终端远程管理权限。
* **真实诱骗原话 / 界面文案**：原文未披露远端回执 PDF 的具体正文内容。

---

### 真实样本静态逆向与代码对抗特征

* **HTA 窗口伪装头与模块接口锚点（核验自实样 `ffd22e0f...hta`，3,588 字节）**：

```html
<HTA:APPLICATION
  ID="appHost"
  APPLICATIONNAME="Package Wizard"
  WINDOWSTATE="minimize"
  MAXIMIZEBUTTON="no"
  MINIMIZEBUTTON="no"
/>
```

* **静态对抗架构与防御缓解**：
  * **关键组件标识**：JScript 核心包含 `warmCache`（空循环延时）、`checkAdmin`（`net session` 权限判断）、`bootSetup`（提权自重启与静默安装调度）、`unblockFileAds`（来源标记剥离）、`parkWin`（离屏隐藏）及 `hostPath`（从命令行正则解析自身 `.hta` 路径）。
  * **架构原理（执行 / 权限提升 / 防御规避）**：借助合法托管平台（`vercel[.]app`）降低域名信誉告警，结合最小化离屏窗口与前台 PDF 掩护后台下载流程，通过 `runas` 自提权与清除 `Zone.Identifier` 绕过系统执行限制。
  * **防御缓解措施**：严格限制终端用户直接运行外源 `.hta` 脚本（禁用或隔离 `mshta.exe`）；针对 `mshta.exe` 发起自提权、删除 `Zone.Identifier` 流及静默安装未经授权商业 RMM 软件的行为建立实时阻断策略。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `Action1RMM-Stage2-HTA_ffd22e0f9d49e330.hta` 静态代码核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559/](https://bazaar.abuse.ch/sample/ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559/)
  * **SHA-256**：`ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Action1RMM-Stage2-HTA_ffd22e0f9d49_ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Action1RMM-Stage2-HTA_ffd22e0f9d49e330.hta`
  * **本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ffd22e0f9d49e330\ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.zip`
