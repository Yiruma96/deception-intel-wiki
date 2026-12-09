# [sample] 2026-11 朝鲜 Kimsuky 保单编号诱饵 LNK 样本（INS_20260910_No84729103.lnk）

* **攻击类型**：APT 鱼叉钓鱼与恶意快捷方式投递（Windows LNK 商务保单伪装 + 无头控制台双层十六进制加载）
* **活跃时间与地区**：2026-11-06（首次捕获） · 企业财务/行政人员语境 · 单包本地实证样本（体积 `7,155` 字节）
* **涉事软件与样本**：伪装文件 `INS_20260910_No84729103.lnk` · 恶意家族 `Kimsuky (Emerald Sleet)` · 调用与落地组件 `conhost.exe`、`powershell`、`%APPDATA%\Microsoft\*.ps1` · C2 端点 `hxxp://bwer5t6kl[.]getenjoyment[.]net/setting[.]php?banana=<USERDOMAIN>&apple=<USERNAME>&domado=fruit` · SHA-256：`7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_7978e6f49f87_7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_7978e6f49f87148f.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（编号化商务保单回执投递）

* **行为序列与强迫交互**：
  1. 攻击者以包含日期与流水号的保单文件名 `INS_20260910_No84729103.lnk` 投递 `7,155` 字节恶意快捷方式，利用仿真度较高的商务单据编号诱导企业财务或行政人员打开。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名文案】**
> * `"INS_20260910_No84729103.lnk"`（中文直译：“保单回执编号文件 INS_20260910_No84729103.lnk”）

#### 阶段 2：诱导打开与无头控制台执行

* **行为序列与强迫交互**：
  1. 受害者双击快捷方式后，触发 `conhost.exe --headless` 进行无窗口启动，并通过双层十六进制编码解出内部 PowerShell 加载命令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：主机信息回传与二阶段脚本落地

* **行为序列与强迫交互**：
  1. 向免费虚拟主机 `hxxp://bwer5t6kl[.]getenjoyment[.]net/setting[.]php` 发送携带本机 `<USERDOMAIN>` 与 `<USERNAME>` 的查询请求（参数名分别为 `banana`、`apple` 与带有韩式英语拼写特征的 `domado=fruit`）。
  2. 下载二阶段脚本落盘至 `%APPDATA%\Microsoft\` 目录，并以 `-ExecutionPolicy Bypass` 参数拉起执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制容器校验与同源演进特征**：样本确认为 `7,155` 字节的 Windows LNK 容器（头部魔数 `4c000000011402…`）。受内部编码方式影响，基础可打印字符串提取仅见 `7` 条且未直接呈现明文 URL；结合原归档解包分析，其与 3 天后捕获的 `건강검진.lnk`（`399cc615`）共享同一套 `getenjoyment[.]net/setting.php` 模板、`conhost --headless` 启动链与参数轮换模式（参数键名由 `banana`/`apple`/`domado=fruit` 轮换为 `aaaaaa`/`bbbbbb`/`cccccc=alpha`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地独立捕获实样静态归档，无外部网页报告链接）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：https://bazaar.abuse.ch/sample/7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a/
  * SHA-256：`7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_7978e6f49f87_7978e6f49f87148fe9627b7978675989df978f86ae352d07dd8e4bef6d00cf5a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_7978e6f49f87148f.lnk`
