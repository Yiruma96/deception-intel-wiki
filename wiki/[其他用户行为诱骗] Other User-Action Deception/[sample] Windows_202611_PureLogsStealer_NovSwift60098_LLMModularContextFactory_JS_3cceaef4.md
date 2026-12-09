# [sample] Windows 2026-11 PureLogsStealer（NovSwift60098.js 零混淆模块化管道上下文工厂加载器实样 · 3cceaef4）

* **攻击类型**：其他用户行为诱骗（银行电汇单主题脚本投递与零混淆模块化下载执行 · Execution / Defense Evasion） · 利用跨境 SWIFT 电汇单风格文件名诱导企业人员双击运行，以高度规范的零混淆工程化 JScript 管道规避基于高熵或字符混淆的启发式扫描，自裸 IP 拉取远端 PowerShell 二阶段载荷并无窗执行
* **活跃时间与地区**：2026-11-25 首次捕获（MalwareBazaar 归档） · 面向 Windows 终端（金融/企业财务主题文件名）；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵脚本与载体**：原始交付名 `NovSwift60098-QX7876-655-NY700095675-BT67654367902047-V646331-573579-Y797.js`（Windows WSH JScript 明文脚本，`3,750` 字节，共 `121` 行，无混淆且无数字签名）
  * **归档家族与标签**：`PureLogsStealer-LLMModular-JS`（MalwareBazaar 标签：`PureLogsStealer`；本地字节仅体现一级下载器功能，不含密码输入或窃密代码）
  * **内嵌网络与落盘指标（已去活）**：二阶段远端 URL `hxxp://173[.]231[.]39[.]107/eminem/secured_stub[.]ps1`；本地工作目录 `C:\Temp\`（随机 8 位大写 Base36 命名 `.ps1`）
  * **SHA-256**：`3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-LLMModular-JS_3cceaef4d347_3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-LLMModular-JS_3cceaef4d3477401.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SWIFT 电汇水单文件名伪装与双击触发

* **行为序列与强迫交互**：
  1. 攻击者将恶意下载器封装为包含日期与多段交易编号的 `NovSwift60098-QX7876-655-NY700095675-BT67654367902047-V646331-573579-Y797.js`，诱导企业财务或经办人员双击运行。
  2. 双击后由 Windows Script Host（`wscript.exe`）接管执行 `'use strict'` 立即执行函数入口 `controller.run()`。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或对话诱导话术（诱骗要素主要体现于原始样本文件名，脚本内部无图形界面或弹窗提示）。

#### 阶段 2：零混淆工程化管道初始化与裸 IP 载荷拉取

* **行为序列与强迫交互**：
  1. 脚本通过规范的上下文工厂 `makeContext` 一次性实例化 `Scripting.FileSystemObject`、`WScript.Shell` 与 `MSXML2.XMLHTTP`，并按三步函数式管道依次调度 `prepareFolder`、`fetchContent` 与 `persistAndExecute`。
  2. 首先校验并创建 `C:\Temp\`，随后向裸 IP 地址 `hxxp://173[.]231[.]39[.]107/eminem/secured_stub[.]ps1` 发起同步 HTTP GET 请求（内置最多 `2` 次失败重试）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：临时目录写盘、无窗 PowerShell 执行与边界

* **行为序列与强迫交互**：
  1. 取得响应正文后，脚本生成随机 8 位大写字母数字文件名写入 `C:\Temp\<随机名>.ps1`，并调用 `WScript.Shell.Run` 以 `-nop -ep bypass` 及隐藏窗口模式同步启动 `powershell.exe`。
  2. 静态分析边界说明：本实样仅承担第一阶段零混淆下载投递角色，`secured_stub.ps1` 载荷内容及 `PureLogsStealer` 窃密行为依赖于远端二阶段脚本，本地 `.js` 中不含密码输入框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **零混淆模块化结构标记（核验自本地实样 `3cceaef4...js`）**：

```javascript
(function () {
    'use strict';

    // ---- Execution context factory --------------------------------
    // Target config: hxxp://173[.]231[.]39[.]107/eminem/secured_stub[.]ps1 -> C:\Temp\ (retries: 2)
    // ---- Step 1: make sure the target folder exists ---------------
    // ---- Step 2: fetch the remote content -------------------------
    // ---- Step 3: persist the payload and execute it ---------------
    // ---- Compose steps into a pipeline ----------------------------
    // ---- Expose a stateful public interface -----------------------
})();
```

* **静态对抗机制与防御要点**：
  * **架构原理（Execution / Defense Evasion）**：全篇不使用任何编码、加密或垃圾变量膨胀，刻意采用工整的注释横幅、语义化函数名与组合管道风格呈现“正常工程脚本”低熵外貌，专门对抗依赖高熵或混淆度打分的静态/启发式引擎。
  * **防御缓解措施**：静态检测不可依赖单一熵值/混淆指标，应基于语义行为组合直接判定“外部无签名 WSH 脚本同时调用 `MSXML2.XMLHTTP` + `FileSystemObject` 写 `.ps1` + `WScript.Shell` 无窗拉起 `powershell -nop -ep bypass`”；终端侧严控 `wscript.exe` 向 `C:\Temp\` 落盘脚本并派生 PowerShell。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `PureLogsStealer-LLMModular-JS_3cceaef4d3477401.js` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4/](https://bazaar.abuse.ch/sample/3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4/)
  * **SHA-256**：`3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-LLMModular-JS_3cceaef4d347_3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-LLMModular-JS_3cceaef4d3477401.js`
