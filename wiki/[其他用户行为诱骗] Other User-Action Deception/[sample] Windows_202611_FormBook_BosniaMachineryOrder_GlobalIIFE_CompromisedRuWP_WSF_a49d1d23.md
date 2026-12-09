# [sample] Windows_202611_FormBook_BosniaMachineryOrder_GlobalIIFE_CompromisedRuWP_WSF_a49d1d23（2026-11-23 FormBook 波黑机械采购单伪装 WSF 与失陷 WordPress 拉取 4KMK4.ps1 实样）

* **攻击类型**：其他用户行为诱骗 · 跨境采购单据附件伪装、无混淆 IIFE 封装与失陷站点 PowerShell 拉取（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-23 首次捕获（MalwareBazaar 归档） · 面向波黑/土耳其语机械外贸采购场景；具体受害人数与涉案金额未披露
* **涉事软件与样本**：
  * **样本文件名与形态**：原档案/MalwareBazaar 原始交付文件名 `Bosna hersek Siparis Makine ve Aksamları-34525 Talep .wsf`（XML `<job><script language="JScript">` 明文脚本，实测 `5,443` 字节 / `173` 行）
  * **恶意家族与归属**：情报归属 `FormBook`（`FormBook-CleanIIFE-WSF`）
  * **远程载荷 URL（已去活）与落盘路径**：`hxxps://dbulyakov[.]ru/wp-includes/Text/1zquynx/atrxgsh/gufzwrv/4KMK4[.]ps1`（寄生于失陷俄站 WordPress `/wp-includes/` 目录）；本地暂存路径 `C:\Temp\<8位随机大写字母数字>.ps1`
  * **SHA-256**：`a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796`（原始归档 ZIP SHA-256：`f833115587905e0d3f85b21a686b2971fdac5b4750e1a8842d91cd4eaf11b883`，体积 `1,898` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-CleanIIFE-WSF_a49d1d23b34d_a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-CleanIIFE-WSF_a49d1d23b34d9ad0.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：机械设备采购单命名伪装与洁净工程风格规避

* **行为序列与强迫交互**：
  1. 据原档案元数据记录，攻击者以土耳其语“波黑机械及配件订单需求”命名 `.wsf` 脚本向商贸收件人投递，诱导采购人员双击查阅。
  2. 样本内部采用完全无混淆的 ES3 兼容严格模式 IIFE 闭包（`(function (global) { 'use strict'; ... })(this)`），搭配适配器、配置合并与分节注释降低熵值与启发式告警。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"Bosna hersek Siparis Makine ve Aksamları-34525 Talep .wsf"`（土耳其语：“波黑机械及配件订单-34525 需求 .wsf”）

#### 阶段 2：本地工作目录创建与失陷 WordPress 核心路径拉取

* **行为序列与强迫交互**：
  1. 双击触发 `wscript.exe` 解析 XML `<job>` 标签后，`ScriptAPI.run()` 初始化默认配置（目标 URL、工作目录 `C:\Temp\`、最大重试次数 `2`）。
  2. 脚本先通过 `Scripting.FileSystemObject` 确认并创建 `C:\Temp\`，再由 `MSXML2.XMLHTTP` 向寄生在被入侵 WordPress 网站 `/wp-includes/Text/.../` 路径下的 `4KMK4[.]ps1` 发起同步 HTTP `GET` 请求（失败最多重试 2 次）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：随机 `.ps1` 落盘执行与静态边界说明

* **行为序列与强迫交互**：
  1. 拉取成功后，脚本生成 8 位随机大写字母数字文件名并将内容写入 `C:\Temp\<8位随机字符>.ps1`，随即调用 `WScript.Shell.Run` 以隐藏窗口参数（`0, true`）同步拉起 `powershell.exe -nop -ep bypass -file`。
  2. 静态分析边界说明：本地 `5,443` 字节 `.wsf` 明文可完整核验远程下载 URL 与执行链（脚本不含任何假密码框或登录 UI），但远程 `4KMK4[.]ps1` 未随单包落盘，下游 `FormBook` 凭据窃密归属依据原档案情报记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **洁净 IIFE 封装与适配器架构骨架（提取自本地实样 `a49d1d23...wsf`，仅列非可运行脱敏结构）**：
```xml
<?xml version="1.0"?>
<job><script language="JScript"><![CDATA[
(function (global) {
    'use strict';
    // DEFAULTS: address = 'hxxps://dbulyakov[.]ru/wp-includes/Text/1zquynx/atrxgsh/gufzwrv/4KMK4[.]ps1',
    //           directory = 'C:\\Temp\\', maxAttempts = 2
    // Platform adapters: createFileSystem (Scripting.FileSystemObject),
    //                    createShell (WScript.Shell), createHttpClient (MSXML2.XMLHTTP)
    // Runner.prototype.run: 1. Prepare directory -> 2. Fetch payload (with retry) -> 3. Materialize <8位>.ps1 & runHidden
    // ScriptAPI.run() -> global.ScriptAPI
})(this);
]]></script></job>
```
* **对抗架构与防御缓解**：
  * **架构原理**：使用软件工程化模块化结构与 ES3 洁净闭包规避熵值/混淆检测，同时将载荷托管于合法站点被入侵后的深层核心目录以绕过域名信誉拦截。
  * **防御缓解措施**：在邮件网关与终端阻断非签名 `.wsf` 脚本附件及 `wscript.exe` 默认关联；针对同时组合声明 `MSXML2.XMLHTTP`、`FileSystemObject` 与 `WScript.Shell` 并以 `-ep bypass` 派生隐藏 `powershell.exe` 的脚本实施语义级拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796/](https://bazaar.abuse.ch/sample/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796/)（来源池：`live_malwarebazaar` · 原始交付名 `Bosna hersek Siparis Makine ve Aksamları-34525 Talep .wsf` · 归档 ZIP SHA-256：`f833115587905e0d3f85b21a686b2971fdac5b4750e1a8842d91cd4eaf11b883`）
  * **SHA-256**：`a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-CleanIIFE-WSF_a49d1d23b34d_a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-CleanIIFE-WSF_a49d1d23b34d9ad0.wsf`
  * **本地历史归档路径**：[a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.wsf](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a49d1d23b34d9ad0/a49d1d23b34d9ad0c2bf04dd871fd6219c48810ef1cd70740badc1f769226796.wsf)
