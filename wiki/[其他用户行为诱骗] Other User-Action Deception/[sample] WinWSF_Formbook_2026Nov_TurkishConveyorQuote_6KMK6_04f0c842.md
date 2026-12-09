# [sample] WinWSF_Formbook_2026Nov_TurkishConveyorQuote_6KMK6_04f0c842（2026-11-25 FormBook 团伙工业询价伪装 WSF 下载器 `6KMK6.ps1`）

* **攻击类型**：其他用户行为诱骗 · 超长工业询价单命名伪装、规范工程注释 WSF/JScript 封装与远程 PowerShell 拉取（Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-25（MalwareBazaar 归档首次捕获时间，属 `KMK` 团伙 2026-11 连续投递波次） · 面向土耳其语工业机电与外贸采购场景 · 具体受害人数与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **样本文件名与形态**：MalwareBazaar 原始交付文件名 `Fiyat Teklif - FİYAT TALEBİ - OSS26051627 KONVEYÖR & ASANSÖR  ACİL TF44420 112026 ŞARTNAMETrifaze Is1t1c1 ^artname .wsf`（XML `<job><script language="JScript">` 明文脚本，体积 `3,823` 字节 / `128` 行）
  * **恶意家族与关联簇**：`FormBook-WSF-KMK`（情报档案关联同期样本 `55kmk.ps1` / `d8911e00`、`111KMK.ps1` / `6ecae7ba` 与 `SNAKEKMK.ps1` / `c36a1644`）
  * **远程载荷 URL（已去活）与落盘路径**：`hxxps://mebel-leningradka[.]ru/images/pdgzysu/pfnteuz/hgyxsle/6KMK6[.]ps1`；本地暂存路径 `C:\Temp\<8位大写随机字符>.ps1`
  * **SHA-256**：`04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12`（归档 ZIP SHA-256：`517f5f51634f1a9af5f481cd97ffd0dece2247966971c07235072156aca874b3`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-WSF-KMK_04f0c8428b09_04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-WSF-KMK_04f0c8428b094167.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：超长土耳其语机电询价单附件伪装与规范工程编码风格

* **行为序列与强迫交互**：
  1. 攻击者将恶意 `.wsf` 脚本命名为超过百字符的土耳其语加急工业输送机与升降机报价/技术规范附件（含编号 `OSS26051627` 与 `ACİL` 加急字样），在邮件客户端与资源管理器中弱化末尾 `.wsf` 扩展名，诱使采购人员双击开启。
  2. 样本内部彻底摒弃传统乱码混淆，采用标准化 XML `<![CDATA[...]]>` 包裹严格模式（`'use strict';`）JScript 模块，搭配 `buildContext`、`chainPhases`、`ScriptAPI` 等软件工程风格命名及分节注释以规避启发式检测。
* **真实诱骗原话 / 界面文案**：

> **【脚本源码工程注释伪装（提取自本地样本第 8–80 行）】**
> * `// ---- Construct the operational context -------------------------`
> * `// ---- Phase 1: ensure the workspace directory exists ------------`
> * `// ---- Phase 2: retrieve the remote payload ----------------------`
> * `// ---- Phase 3: persist payload and invoke it --------------------`（本 `.wsf` 样本自身不含面向终端用户的假密码框或系统弹窗）

#### 阶段 2：工作目录初始化与被入侵站点远程脚本拉取

* **行为序列与强迫交互**：
  1. 用户双击触发后，`wscript.exe` 解析 `<job>` 标签执行 `api.run()`，通过 `initialContext()` 初始化目标地址 `hxxps://mebel-leningradka[.]ru/images/pdgzysu/pfnteuz/hgyxsle/6KMK6[.]ps1`、工作目录 `C:\Temp\` 与最大重试次数 `2`。
  2. `ensureDirectory` 借助 `Scripting.FileSystemObject` 检测并在缺失时创建 `C:\Temp\`；随后 `retrievePayload` 调用 `MSXML2.XMLHTTP` 发起最多 3 轮同步 HTTP `GET` 请求，获取状态码 `200` 时的响应文本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：随机 `.ps1` 落盘与无窗口绕过策略执行 PowerShell

* **行为序列与强迫交互**：
  1. `persistAndInvoke` 生成 8 位随机大写字母与数字组合后缀，将远程拉取内容写入 `C:\Temp\<8位随机字符>.ps1`。
  2. 脚本随即通过 `WScript.Shell.Run` 以隐藏窗口参数（`0, true`）调用 `powershell.exe -nop -ep bypass -file "<targetPath>"` 同步执行二阶段 PowerShell 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：下游凭据窃密与静态分析边界

* **行为序列与强迫交互**：
  1. 依据关联 `KMK` 团伙情报及家族标注，后续 `6KMK6.ps1` 用于继续部署 `FormBook` 等窃密载荷以收割企业邮箱与浏览器凭据。
  2. 静态分析边界说明：本地 `.wsf` 字节完整明文可读并可确证远程下载 URL 与 PowerShell 执行链，但远端 `6KMK6.ps1` 主体未随本单包落盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **工程化链式 WSF/JScript 下载器脱敏结构框架**：
  * 以下仅展示从本地实样 `04f0c842...wsf`（全长 `128` 行）提取的非可运行结构摘要：
```xml
<?xml version="1.0"?>
<job>
  <script language="JScript"><![CDATA[
    // buildContext 初始化 ActiveXObject: Scripting.FileSystemObject / WScript.Shell / MSXML2.XMLHTTP
    // initialContext 目标: hxxps://mebel-leningradka[.]ru/images/pdgzysu/pfnteuz/hgyxsle/6KMK6[.]ps1 -> C:\Temp\
    // chainPhases(ensureDirectory, retrievePayload, persistAndInvoke)
    // persistAndInvoke: 写盘随机 <8位>.ps1 后以窗口参数 0 执行 powershell.exe -nop -ep bypass -file "<targetPath>"
  ]]></script>
</job>
```
  * **防御缓解措施**：对非签名 `.wsf` 附件在邮件网关与终端禁用默认 `wscript.exe` 执行关联；基于语法树识别同时声明 `MSXML2.XMLHTTP`、`FileSystemObject` 与 `WScript.Shell` 并派生 `powershell.exe -ep bypass` 的下载链，防止规范注释掩护绕过。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样完整静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12/](https://bazaar.abuse.ch/sample/04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12/)（来源池：`MalwareBazaar_Live_2026` · 原始交付名 `Fiyat Teklif - FİYAT TALEBİ - ... .wsf` · 归档 ZIP SHA-256：`517f5f51634f1a9af5f481cd97ffd0dece2247966971c07235072156aca874b3`）
  * **SHA-256**：`04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-WSF-KMK_04f0c8428b09_04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-WSF-KMK_04f0c8428b094167.wsf`
  * **本地历史归档路径**：[04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.wsf](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/04f0c8428b094167/04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.wsf)
