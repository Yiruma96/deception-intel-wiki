# [sample] Windows_202612_RemcosRAT_LLMGenerated_PromptComment_ClosureV2_JS_28537d29（2026-12-04 显式残留 LLM 改写注释的 1.14 MB JS：closure-based pipeline v2 变体实样）

* **攻击类型**：其他用户行为诱骗 · 需求规格书主题 WSH JScript 投递与 LLM 结构多态重构加载（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-04 首次捕获（MalwareBazaar 归档，标签 `js, RemcosRAT`） · 面向 Windows 桌面与研发办公终端；具体受害地区、感染规模与涉案金额未披露
* **涉事软件与样本**：
  * **原始交付文件名与体积**：`Product Requirements & Specifications_pdf.js`（Windows WSH 纯文本 JScript 脚本，全长 `262` 行，体积 `1,144,219` 字节，约 `1.14 MB`；文件头魔数 `0x2f2f20416c7465726e617469` 即 `// Alternati`）
  * **恶意家族标注**：`RemcosRAT` / `RemcosRAT-LLM-Polymorphic-JS`（注：家族归属与 `_pdf.js` 交付文件名源自原档案与 MalwareBazaar 标签；静态边界内未运行解码 `SETTINGS.PAYLOAD`）
  * **脚本结构与核心标识**：顶部显式残留 LLM 多态改写注释（`// Alternative structural variant: closure-based pipeline processor (v2)` / `// Save as: wsh_processor_alt_v10_closure_v2.js`）；明文配置对象 `SETTINGS`（含 `PAYLOAD`、`XOR_KEY: "UUUdaZZE99@@^"`、`MAX_EXEC_MS: 100000`、`WORK_DIR: "C:\\Temp\\"`、`SCRIPT_PREFIX: "ps_"`）；闭包管线函数 `makeProcessor(opts)`；无硬编码明文 URL 与用户界面弹窗
  * **样本 SHA-256**：`28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f`（加密归档 ZIP SHA-256：`68618900f72fa2e82e218d2116e56cee17c495bb645da4c1db1fc92e13f69c17`，体积 `826,631` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-LLM-Polymorphic-JS_28537d2974f1_28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-LLM-Polymorphic-JS_28537d2974f144a8.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：文档规格书命名伪装与无混淆工程化脚本投递

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将 `1.14 MB` 脚本伪装为产品需求文档 `Product Requirements & Specifications_pdf.js`，诱骗研发或产品人员双击由 Windows Script Host（`wscript.exe`）直接执行。
  2. 脚本通篇保持高可读性、无传统乱码混淆，顶部原样保留了疑似大语言模型生成多态结构变体时的工程注释，规避依赖高字符熵或乱码特征的静态检测规则；文件内不含任何密码框或网页交互界面。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"Product Requirements & Specifications_pdf.js"`（英语：“产品需求与规格说明书_pdf.js”）

#### 阶段 2：闭包管线四阶段解密与临时目录落盘

* **行为序列与强迫交互**：
  1. 脚本入口调用 `makeProcessor(SETTINGS).run()` 并依次执行 `assemblePipeline()` 编排的四阶段任务流：先通过 `Scripting.Dictionary` 探测确认处于完整 WSH 运行环境。
  2. 随后执行 `preprocess` 管线对 `SETTINGS.PAYLOAD` 依次进行空白剥离、外层 Base64 解码、XOR 解密与内层 Base64 解码，生成二阶段 PowerShell 脚本并写入 `C:\Temp\ps_<随机令牌>.ps1`，同时注册 `onTeardown` 回调函数以便结束时清理临时文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐藏窗口执行、`WMI` 超时熔断与远控部署

* **行为序列与强迫交互**：
  1. `executeAndWait()` 使用隐藏窗口参数静默启动 `powershell.exe` 执行临时脚本，并轮询运行状态（超时阈值 `MAX_EXEC_MS = 100000` 毫秒）。
  2. 若执行超时则通过 `WMI` 查询终止对应 `powershell.exe`/`pwsh.exe` 进程并清理宿主进程，最终通过 `finally` 块删除磁盘临时脚本并以原始退出码结束；依据 MalwareBazaar 情报归属，解密载荷用于植入 `RemcosRAT` 远控木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **LLM 结构多态改写注释与闭包框架锚点（提取自本地实样 `28537d29...js`，非可执行摘要）**：
  * 以下保留实样首尾真实注释、配置结构与管线方法名（已截断 `SETTINGS.PAYLOAD` 长编码体与函数体）：

```javascript
// Alternative structural variant: closure-based pipeline processor (v2)
// Same execution flow, different code organization
// Save as: wsh_processor_alt_v10_closure_v2.js

(function () {
    "use strict";

    var SETTINGS = {
        PAYLOAD: "EQQ6DjEOanxpbXB5...（约 1.14 MB 编码载荷已省略）",
        XOR_KEY: "UUUdaZZE99@@^",
        MAX_EXEC_MS: 100000,
        WORK_DIR: "C:\\Temp\\",
        SCRIPT_PREFIX: "ps_"
    };

    function makeProcessor(opts) {
        // 内部阶段：dictionaryCheck -> preprocess(stripWhitespace, decodeBase64, xorDecode, decodeBase64)
        //          -> deploy(onTeardown) -> executeAndWait(WMI/taskkill 超时清理)
        return { run: run };
    }

    // ============================================================
    // Entry point (identical exit semantics)
    // ============================================================
    var success = makeProcessor(SETTINGS).run();
    WScript.Quit(success ? 0 : 1);
})();
```

* **静态对抗机制与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：利用 LLM 自动将同一加载器改写为语义等价、结构多态的不同代码组织形式（已见 `alt_v10_closure_v2` 标记），以规范注释与模块化闭包彻底消解传统基于 AST 结构哈希或高混淆度的签名。
  * **防御缓解措施**：检测体系需转向语义与行为特征建模——静态侧识别包含大体积内嵌编码字段（`SETTINGS.PAYLOAD`）结合 `ActiveXObject("WScript.Shell")` 与 `WScript.Quit` 的脚本模板；动态侧拦截 `wscript.exe` 在 `C:\Temp\` 等临时目录写入 `.ps1` 后立刻以隐藏参数拉起 `powershell.exe` 的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f/](https://bazaar.abuse.ch/sample/28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f/)
  * **完整 SHA-256**：`28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f`（`1,144,219` 字节；加密归档 ZIP SHA-256：`68618900f72fa2e82e218d2116e56cee17c495bb645da4c1db1fc92e13f69c17`，体积 `826,631` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-LLM-Polymorphic-JS_28537d2974f1_28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-LLM-Polymorphic-JS_28537d2974f144a8.js`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\28537d2974f144a8\28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\28537d2974f144a8\28537d2974f144a8463f6f5f319277516b996354b9aa5bc85daa2798ee13165f.zip`
