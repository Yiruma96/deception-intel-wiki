# [sample] Windows_202611_FormBook_TurkishRFQ_LLMModularContextBuilder_WSF_c3a4cac3（2026-11-24 FormBook 土耳其询价单 `_docx.wsf` 与 LLM 风格模块化模板实样）

* **攻击类型**：其他用户行为诱骗 · 伪双扩展名商贸询价单投递、零混淆工程化 JScript 封装与远程 PowerShell 拉取（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-24 首次捕获（MalwareBazaar 归档） · 诱饵命名面向土耳其语 B2B 询价场景；具体受害人数与涉案金额未披露
* **涉事软件与样本**：
  * **样本文件名与形态**：原档案/MalwareBazaar 原始交付文件名 `TEKLİF TALEP NO50023_docx.wsf`（XML `<job><script language="JScript">` 明文脚本，实测 `3,837` 字节 / `128` 行）
  * **恶意家族与同源对比**：情报归属 `FormBook`（`FormBook-LLMModular-WSF`；本地代码结构与同日样本 `768848d7` 一致，原档案亦记述其与 `PureLogsStealer` 样本 `3cceaef4` 共用相似 LLM 工程提示词模板）
  * **远程载荷 URL（已去活）与落盘路径**：`hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/1T1KMK[.]ps1`；本地暂存路径 `C:\Temp\<8位随机大写字母数字>.ps1`
  * **SHA-256**：`c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214`（原始归档 ZIP SHA-256：`07ccb46c2e06c84ff135dd6109d63f3d552590ebb4652f3bf1ed48920ca09378`，体积 `1,492` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-LLMModular-WSF_c3a4cac3da13_c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-LLMModular-WSF_c3a4cac3da13b9ba.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其语询价单 `_docx.wsf` 命名伪装与模块化注释掩护

* **行为序列与强迫交互**：
  1. 据原档案元数据记录，攻击者将 `.wsf` 下载器命名为 `TEKLİF TALEP NO50023_docx.wsf`，借 `_docx` 仿文档后缀向土耳其企业投递，诱导收件人双击开启。
  2. 样本内部采用 `'use strict';` 严格模式、完整工程化函数名（`buildContext`、`ensureDirectory`、`fetchContent`、`writeAndLaunch`、`chain`）及分节注释，零混淆绕过基于熵值的静态规则（脚本不含假密码框或登录界面）。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"TEKLİF TALEP NO50023_docx.wsf"`（土耳其语：“报价请求 NO50023_docx.wsf”）
>
> **【脚本源码工程注释伪装（提取自本地样本第 8–103 行）】**
> * `// ---- Execution context builder ---------------------------------`
> * `// ---- Stage 1: ensure working directory exists -------------------`
> * `// ---- Stage 2: fetch remote content ------------------------------`
> * `// ---- Stage 3: write to disk and launch --------------------------`
> * `// ---- Sequential stage chain helper ------------------------------`
> * `// ---- Compose default pipeline -----------------------------------`
> * `// ---- Facade over mutable pipeline state -------------------------`

#### 阶段 2：本地目录准备与远程 `1T1KMK.ps1` 拉取

* **行为序列与强迫交互**：
  1. `wscript.exe` 解析 `<job>` 后执行 `api.run()`，由 `initialContext()` 绑定目标 URL `hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/1T1KMK[.]ps1`、`C:\Temp\` 与重试上限 `2`。
  2. `ensureDirectory` 通过 `Scripting.FileSystemObject` 创建缺失目录后，`fetchContent` 调用 `MSXML2.XMLHTTP` 发起同步 `GET` 请求（最多尝试 3 次）获取二阶段脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：随机 `.ps1` 落盘执行与静态分析边界

* **行为序列与强迫交互**：
  1. `writeAndLaunch` 将拉取到的内容写入 `C:\Temp\<8位随机大写字符>.ps1`，随即通过 `WScript.Shell.Run` 以隐藏窗口模式（`0, true`）调用 `powershell.exe -nop -ep bypass -file` 执行。
  2. 静态分析边界说明：本地 `3,837` 字节 `.wsf` 与同日 `768848d7` 共享完全一致的 `128` 行代码模板及 `whispragency[.]com` 路径，仅目标文件名（`1T1KMK[.]ps1` vs `36KMK[.]ps1`）不同；远端 `.ps1` 未随单包落盘，`FormBook` 家族归属及跨 `PureLogsStealer` 模板对比依据原档案情报记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨模板复用模块化 WSF/JScript 结构（提取自本地实样 `c3a4cac3...wsf`，仅列非可运行脱敏骨架）**：
```xml
<?xml version="1.0"?>
<job><script language="JScript"><![CDATA[
(function () {
    'use strict';
    // initialContext -> buildContext('hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/1T1KMK[.]ps1', 'C:\\Temp\\', 2)
    // ActiveXObject 依赖: Scripting.FileSystemObject / WScript.Shell / MSXML2.XMLHTTP
    // executionPipeline = chain(ensureDirectory, fetchContent, writeAndLaunch)
    // writeAndLaunch: 写盘 C:\Temp\<8位>.ps1 后以隐藏窗口(0, true)拉起 powershell.exe -nop -ep bypass -file
    // api.run(); this.ScriptAPI = api;
})();
]]></script></job>
```
* **对抗架构与防御缓解**：
  * **架构原理**：通过提示词/模板批量生成结构规范、注释完备的零混淆下载器变体，仅替换目标 URL 与交付文件名即可跨活动复用，削弱文件哈希与表面词汇签名效果。
  * **防御缓解措施**：阻断含 `_docx.wsf` 等伪文档特征的脚本附件并禁用 `wscript.exe` 默认双击执行；检测基于 `MSXML2.XMLHTTP` + `FileSystemObject` + `WScript.Shell` 组合行为图谱而非单一变量名或注释特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214/](https://bazaar.abuse.ch/sample/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214/)（来源池：`live_malwarebazaar` · 原始交付名 `TEKLİF TALEP NO50023_docx.wsf` · 归档 ZIP SHA-256：`07ccb46c2e06c84ff135dd6109d63f3d552590ebb4652f3bf1ed48920ca09378`）
  * **SHA-256**：`c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-LLMModular-WSF_c3a4cac3da13_c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-LLMModular-WSF_c3a4cac3da13b9ba.wsf`
  * **本地历史归档路径**：[c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.wsf](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c3a4cac3da13b9ba/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.wsf)
