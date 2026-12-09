# [sample] Windows_202611_FormBook_LLMStyle_CleanJScript_SarawakRFQ_WSF_768848d7（2026-11-24 FormBook 马来西亚石化询价单伪装 WSF 与 LLM 风格洁净模块化下载器实样）

* **攻击类型**：其他用户行为诱骗 · 工业备件询价单命名伪装、零混淆工程化 JScript 封装与远程 PowerShell 拉取（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-24 首次捕获（MalwareBazaar 归档） · 诱饵命名面向马来西亚砂拉越石化备件采购业务（与同日样本 `c3a4cac3` 指向同一托管路径）；具体受害人数与涉案金额未披露
* **涉事软件与样本**：
  * **样本文件名与形态**：原档案/MalwareBazaar 原始交付文件名 `RFQ - SPSB-MA2-AR-2026-028  _ SUPPLY AND DELIVERY OF SPARE PARTS AND ACCESSORIES TO SARAWAK PETCHEM.wsf`（XML `<job><script language="JScript">` 明文脚本，实测 `3,836` 字节 / `128` 行）
  * **恶意家族与归属**：情报归属 `FormBook`（`FormBook-LLM-WSF`）
  * **远程载荷 URL（已去活）与落盘路径**：`hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/36KMK[.]ps1`；本地暂存路径 `C:\Temp\<8位随机大写字母数字>.ps1`
  * **SHA-256**：`768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a`（原始归档 ZIP SHA-256：`64a046519c565b2af009bfd5d5191177041dc405f8926ec4c1f6abb72b6459ce`，体积 `1,492` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-LLM-WSF_768848d7997a_768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-LLM-WSF_768848d7997a78e9.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：B2B 石化备件询价单命名伪装与工程化注释掩护

* **行为序列与强迫交互**：
  1. 据原档案元数据记录，攻击者将恶意 `.wsf` 脚本命名为工业备件采购询价单（`RFQ - SPSB-MA2-AR-2026-028 ... SARAWAK PETCHEM.wsf`），向企业采购目标投递并诱骗双击打开。
  2. 脚本源码完全摒弃乱码混淆，采用 LLM 生成风格的模块化管线结构、`'use strict';` 与分节工程注释（`buildContext`、`chain`、`ScriptAPI`），借低熵可读外形规避启发式检测（样本自身不含假密码弹窗或网页登录界面）。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"RFQ - SPSB-MA2-AR-2026-028  _ SUPPLY AND DELIVERY OF SPARE PARTS AND ACCESSORIES TO SARAWAK PETCHEM.wsf"`（英文：“询价单 - SPSB-MA2-AR-2026-028 _ 砂拉越石化备件及附件供应与交付.wsf”）
>
> **【脚本源码工程注释伪装（提取自本地样本第 8–103 行）】**
> * `// ---- Execution context builder ---------------------------------`
> * `// ---- Stage 1: ensure working directory exists -------------------`
> * `// ---- Stage 2: fetch remote content ------------------------------`
> * `// ---- Stage 3: write to disk and launch --------------------------`
> * `// ---- Sequential stage chain helper ------------------------------`
> * `// ---- Compose default pipeline -----------------------------------`
> * `// ---- Facade over mutable pipeline state -------------------------`

#### 阶段 2：工作目录初始化与远程 `36KMK.ps1` 拉取

* **行为序列与强迫交互**：
  1. 双击触发后，`wscript.exe` 解析 XML `<job>` 标签执行 `api.run()`，通过 `initialContext()` 绑定目标 URL `hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/36KMK[.]ps1`、工作目录 `C:\Temp\` 与重试上限 `2`。
  2. 管线依次运行 `ensureDirectory`（通过 `Scripting.FileSystemObject` 检查并创建 `C:\Temp\`）与 `fetchContent`（通过 `MSXML2.XMLHTTP` 发起同步 HTTP `GET` 请求，状态码 `200` 时接收响应体，失败最多重试 2 次）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：随机 `.ps1` 落盘执行与静态边界说明

* **行为序列与强迫交互**：
  1. `writeAndLaunch` 生成 8 位随机大写字母数字文件名并将远程载荷写入 `C:\Temp\<8位随机字符>.ps1`，随后通过 `WScript.Shell.Run` 以隐藏窗口参数（`0, true`）调用 `powershell.exe -nop -ep bypass -file` 同步执行。
  2. 静态分析边界说明：本地 `3,836` 字节明文 WSF 已确证下载 URL 与 PowerShell 执行链，但远程 `36KMK[.]ps1` 未随单包落盘，下游 `FormBook` 窃密能力及同日多活动共享基础设施关联均依据原档案情报记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模块化管线 WSF/JScript 下载器结构（提取自本地实样 `768848d7...wsf`，仅列非可运行脱敏骨架）**：
```xml
<?xml version="1.0"?>
<job><script language="JScript"><![CDATA[
(function () {
    'use strict';
    // initialContext -> buildContext('hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/36KMK[.]ps1', 'C:\\Temp\\', 2)
    // ActiveXObject 依赖: Scripting.FileSystemObject / WScript.Shell / MSXML2.XMLHTTP
    // executionPipeline = chain(ensureDirectory, fetchContent, writeAndLaunch)
    // writeAndLaunch: 写盘 C:\Temp\<8位>.ps1 后以隐藏窗口(0, true)拉起 powershell.exe -nop -ep bypass -file
    // api.run(); this.ScriptAPI = api;
})();
]]></script></job>
```
* **对抗架构与防御缓解**：
  * **架构原理**：利用规范命名、分阶段函数组合和零混淆低熵文本对抗依赖熵值/eval 密度的传统脚本检测，将实际恶意行为延后至远程拉取的 PowerShell 阶段。
  * **防御缓解措施**：限制邮件附件与桌面端 `.wsf` 脚本通过 `wscript.exe` 执行；在静态语义层识别同时组合调用 `MSXML2.XMLHTTP`、`FileSystemObject` 与 `WScript.Shell` 并以 `-ep bypass` 启动隐藏 PowerShell 的模式。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a/](https://bazaar.abuse.ch/sample/768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a/)（来源池：`live_malwarebazaar` · 原始交付名 `RFQ - SPSB-MA2-AR-2026-028 ... SARAWAK PETCHEM.wsf` · 归档 ZIP SHA-256：`64a046519c565b2af009bfd5d5191177041dc405f8926ec4c1f6abb72b6459ce`）
  * **SHA-256**：`768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-LLM-WSF_768848d7997a_768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-LLM-WSF_768848d7997a78e9.wsf`
  * **本地历史归档路径**：[768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.wsf](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/768848d7997a78e9/768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.wsf)
