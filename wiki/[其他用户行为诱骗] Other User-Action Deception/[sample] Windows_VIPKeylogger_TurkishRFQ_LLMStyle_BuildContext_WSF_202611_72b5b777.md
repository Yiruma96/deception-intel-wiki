# [sample] Windows 2026-11 土耳其语报价请求 VIPKeylogger 脚本 WSF（LLM 工程化结构伪装与阶段脚本拉取实样 · 72b5b777）

* **攻击类型**：其他用户行为诱骗（外贸报价单附件诱骗与模块化洁净风格 WSF 下载器 / Social Engineering Attachment & Staged Script Loader）
* **活跃时间与地区**：2026-11-25 首次捕获（MalwareBazaar 归档） · 面向外贸企业（土耳其语报价单主题）Windows 桌面终端；公开样本档案未披露具体感染数量与涉案金额
* **涉事软件与样本**：
  * **原始交付文件名**：`FİYAT TEKLİFİ İSTEĞİ.wsf`（XML Windows Script File，实测 `3,815` 字节，无代码签名）
  * **恶意家族归属**：`VIPKeylogger (KMK)`（依据原档案标签与远端脚本名 `SNAKEKMK.ps1` 命名特征；注：原档案曾混淆引用父事件页，本地实样仅为首跳 `.wsf` 下载器）
  * **远程阶段载荷端点（已去活）**：`hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/SNAKEKMK[.]ps1`（本地写入目录 `C:\Temp\` + 随机大写 8 位文件名 `.ps1`）
  * **调用 COM 组件与核心函数名**：`Scripting.FileSystemObject`、`WScript.Shell`、`MSXML2.XMLHTTP`；函数接口 `buildContext`、`initialContext`、`ensureDirectory`、`retrievePayload`、`persistAndInvoke`、`chainPhases`、`ScriptAPI`
  * **SHA-256**：`72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger_(KMK)_72b5b777ad4c_72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger_(KMK)_72b5b777ad4c96ac.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以土耳其语采购报价请求命名投递 WSF 脚本附件

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者以外贸业务采购询价场景投递名为 `FİYAT TEKLİFİ İSTEĞİ.wsf` 的脚本附件（3,815 字节）。
  2. 脚本源码放弃传统的十六进制编码或乱码混淆，转而采用规范的现代化工程注释与洁净命名风格（LLM 辅助生成特征），企图绕过基于高熵值与代码混淆度构建的静态检测规则。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文对话（文件层面以土耳其语 `"FİYAT TEKLİFİ İSTEĞİ.wsf"`，意为“报价请求”，作为商业诱饵名）。

#### 阶段 2：用户双击触发 `wscript.exe` 初始化三阶段流水线

* **行为序列与强迫交互**：
  1. 受害者双击运行 `.wsf` 后，Windows 脚本宿主（`wscript.exe`）执行内嵌在 `<job><script language="JScript">` 中的严格模式自调用函数（IIFE）。
  2. `initialContext()` 初始化目标下载 URL、工作目录 `C:\Temp\` 与重试次数上限，并实例化 `FileSystemObject`、`WScript.Shell` 与 `MSXML2.XMLHTTP` 三个 COM 对象。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（脚本无任何弹窗或密码输入交互 UI）。

#### 阶段 3：静默校验目录、拉取远程 PowerShell 脚本并落盘执行

* **行为序列与强迫交互**：
  1. `chainPhases` 顺序串联 `ensureDirectory`、`retrievePayload` 与 `persistAndInvoke` 三个步骤：先确保工作目录存在，再向 `whispragency[.]com` 发起 HTTP 请求获取 `SNAKEKMK[.]ps1`（最多重试两次）。
  2. 成功获取响应体后，脚本在工作目录下生成随机 8 位字母命名的 `.ps1` 文件，并通过 `WScript.Shell` 静默隐藏窗口拉起 `powershell.exe` 绕过执行策略运行该二阶段脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：二阶段 `SNAKEKMK.ps1` 部署与凭据窃密（静态边界说明）

* **行为序列与强迫交互**：
  1. 依据原档案记录，二阶段载荷 `SNAKEKMK.ps1` 负责内存解密部署窃密木马，针对邮箱、浏览器及击键实施凭据窃取。
  2. 静态分析边界说明：本地实样仅保留首跳 3,815 字节 `.wsf` 下载器，远端 `SNAKEKMK.ps1` 并未随同落盘，后续键盘记录与持久化行为无法仅从本地 `.wsf` 字节直接验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **洁净工程风与管道抽象伪装（提取自本地实样 `72b5b777...wsf`，3,815 字节）**：
  * **低熵洁净代码伪装**：通篇使用 `'use strict';`、标准分区注释（`// ---- Phase 1..3 ----`）、语义化函数名与链式 API 封装（暴露 `this.ScriptAPI` 的 `run`/`config`/`reset` 方法），在视觉与熵值特征上高度类似正常运维脚本。
  * **多阶段解耦投递**：首跳 `.wsf` 自身不含任何加密载荷或解密壳，仅充当轻量级传输管道，将核心窃密逻辑后移至远端 `.ps1` 脚本。
* **非功能性结构摘要与防御缓解**：

```text
Container      : XML WSF (<job><script language="JScript">) | 3,815 bytes | strict mode IIFE
Context Setup  : buildContext(endpoint, workDir, attempts) -> FileSystemObject + WScript.Shell + MSXML2.XMLHTTP
Phase Pipeline : chainPhases(ensureDirectory -> retrievePayload(whispragency[.]com/.../SNAKEKMK[.]ps1) -> persistAndInvoke)
Drop Behavior  : Random 8-char .ps1 under C:\Temp\ -> hidden powershell.exe execution bypass
```

  * **防御缓解**：静态规则不应依赖高熵值或混淆特征作为唯一拦截前提，对外部邮件/下载源中体积小、结构整洁但同时实例化 `XMLHTTP`、`FileSystemObject` 与 `WScript.Shell` 并指向远程 `.ps1` 的 `.wsf` 脚本应直接阻断；主机行为监控应对 `wscript.exe` 向临时目录写入脚本并派生 `powershell.exe` 实施强拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `VIPKeylogger_(KMK)_72b5b777ad4c96ac.wsf` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59/](https://bazaar.abuse.ch/sample/72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59/)（来源池：`live_malwarebazaar`；原档案记录交付名 `FİYAT TEKLİFİ İSTEĞİ.wsf`）
  * **SHA-256**：`72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger_(KMK)_72b5b777ad4c_72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger_(KMK)_72b5b777ad4c96ac.wsf`
  * **关联本地历史归档路径**：[72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59.wsf](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/72b5b777ad4c96ac/72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59.wsf)；[72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/72b5b777ad4c96ac8d11ff03a7c27a3530f4d49caa7a1d1acfcbe576c2e63c59.zip)
