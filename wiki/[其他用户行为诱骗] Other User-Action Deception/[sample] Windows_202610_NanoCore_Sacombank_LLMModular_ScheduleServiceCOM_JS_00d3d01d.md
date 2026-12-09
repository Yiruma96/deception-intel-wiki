# [sample] NanoCore 关联越南银行业电汇诱饵 JS 样本（Sacombank_DIEN.js · 洁净模块化脚本与 Schedule.Service COM 持久化 · 00d3d01d）

* **攻击类型**：其他用户行为诱骗（银行电汇附件伪装脚本投递与无命令行 COM 持久化 · 执行 / 持久化 / 防御规避） · 以越南西贡商信银行（Sacombank）电汇单据命名诱导双击 `.js` 附件，脚本通篇采用高可读、零混淆的模块化风格规避传统熵值检测，并在下载运行远端 PowerShell 载荷后利用 `Schedule.Service` COM 对象替代 `schtasks.exe` 命令行实现延迟持久化驻留
* **活跃时间与地区**：2026-10-28 首次捕获（MalwareBazaar 归档，标签 `NanoCore`） · 面向越南地区商业银行及企业财务人员主题目标；原始档案未披露具体感染数量或涉案金额
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原档案记录交付文件名 `Sacombank_DIEN_82019187663-0921000.js`（全明文 JScript 脚本，体积 `5,857` 字节）；脚本本体不含银行 UI、密码框或越语文本
  * **恶意家族与归类**：`NanoCore-LLMCOMTask-JS`（MalwareBazaar 与原档案归类为商业远控木马 `NanoCore`；本地 `.js` 为第一阶段下载与持久化加载器）
  * **外联载荷与落地特征（已去活）**：远端脚本 `hxxps://belitlle[.]biz/NONAME[.]PS1`；临时目录 `C:\Temp\`；伪装计划任务名 `sys`（描述 `"Windows System Maintenance Utility"`，作者伪装 `"Microsoft Corporation"`）；启动项标识 `SystemHealthMonitor`
  * **SHA-256**：`00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/NanoCore-LLMCOMTask-JS_00d3d01d3a9e_00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/NanoCore-LLMCOMTask-JS_00d3d01d3a9eb2ff.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行电汇回执文件名诱导双击执行

* **行为序列与强迫交互**：
  1. 攻击者以越南西贡商信银行（Sacombank）电汇流水号样式命名脚本 `Sacombank_DIEN_82019187663-0921000.js`，诱导企业财务或经办人员在下载或邮件附件中双击运行。
  2. 脚本运行后由 Windows Script Host（`wscript.exe`）静默接管，不在桌面展示任何回执界面或提示对话框。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之投递文件名】**
> * 原档案记录交付文件名：`"Sacombank_DIEN_82019187663-0921000.js"`（模仿西贡商信银行电子汇款单据编号；脚本内部无图形提示或网页诱骗文本）

#### 阶段 2：洁净结构化脚本拉取并执行二阶段 PowerShell

* **行为序列与强迫交互**：
  1. 脚本采用高度工整的模块化工程写法（低熵明文、规范注释分段及常量配置块），避免触发面向高熵加密或乱码混淆脚本的静态告警。
  2. 入口函数 `run()` 通过 `MSXML2.XMLHTTP` 请求远端脚本 `hxxps://belitlle[.]biz/NONAME[.]PS1`，在确认目录 `C:\Temp\` 存在后将其写入随机 10 位大写字母命名的 `.ps1` 文件并立即通过隐藏窗口执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多通道 COM 与系统启动项持久化及远控接入

* **行为序列与强迫交互**：
  1. 在首次执行载荷后，脚本检查计划任务 `sys` 是否存在；若未部署，则并行建立三重持久化机制：通过 `Schedule.Service` COM 对象连接任务计划服务注册延迟 5 分钟（`PT5M`）触发的任务、向系统 `Startup` 启动文件夹写入隐藏窗口快捷方式，以及写入当前用户注册表 `Run` 键（`SystemHealthMonitor`）。
  2. 计划任务注册信息刻意伪造为微软官方维护工具；据原档案与 MalwareBazaar 情报标注，下游下载执行的 PowerShell 脚本最终指向 `NanoCore` 远控接入（远端 `NONAME.PS1` 主体未随本单包落盘）。
* **真实诱骗原话 / 界面文案**：

> **【持久化任务伪造元数据（提取自实样配置字段）】**
> * `Description`: `"Windows System Maintenance Utility"`（英语，“Windows 系统维护实用工具”）
> * `Author`: `"Microsoft Corporation"`（英语，“微软公司”）
> * `valueName`: `"SystemHealthMonitor"`（英语，“系统健康监视器”）

---

### 真实样本静态逆向与代码对抗特征

* **模块化结构与配置头锚点（核验自实样 `00d3d01d...js`，5,857 字节）**：

```javascript
// Configuration constants
var CONFIG = {
    remoteUrl: 'hxxps://belitlle[.]biz/NONAME[.]PS1',
    tempDirectory: 'C:\\Temp\\',
    taskName: 'sys',
    delayMinutes: 5,
    maxAttempts: 3
};
// System COM objects: Scripting.FileSystemObject | WScript.Shell | MSXML2.XMLHTTP | Schedule.Service
```

* **静态对抗架构与防御缓解**：
  * **架构原理（执行 / 持久化 / 防御规避）**：呈现明显的“高可读低熵工程化风格”，弃用传统 `schtasks.exe` 子进程创建方式，改用 `Schedule.Service` COM 接口静默注册 5 分钟延迟任务，从而同时规避沙箱短时监控与命令行进程规则检测。
  * **防御缓解措施**：严格管控非信任 `.js` 脚本调用 `wscript.exe` 执行；在静态扫描中重点关联明文脚本同时引用 `MSXML2.XMLHTTP` 与 `Schedule.Service` COM 接口的组合意图，并在运行时阻断从脚本宿主向临时目录写入并执行 `.ps1` 及伪造微软作者字段注册延迟任务的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `NanoCore-LLMCOMTask-JS_00d3d01d3a9eb2ff.js` 静态代码核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605/](https://bazaar.abuse.ch/sample/00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605/)
  * **SHA-256**：`00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/NanoCore-LLMCOMTask-JS_00d3d01d3a9e_00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/NanoCore-LLMCOMTask-JS_00d3d01d3a9eb2ff.js`
  * **本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\00d3d01d3a9eb2ff\00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\00d3d01d3a9eb2ff54c6a621f9fe2d6d8671930ad2e941f961f841b53f565605.zip`
