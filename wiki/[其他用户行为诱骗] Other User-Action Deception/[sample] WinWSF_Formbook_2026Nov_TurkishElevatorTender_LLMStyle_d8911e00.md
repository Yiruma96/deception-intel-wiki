# [sample] WinWSF_Formbook_2026Nov_TurkishElevatorTender_LLMStyle_d8911e00（2026-11-26 FormBook 土耳其电梯标书伪装 .pdf.wsf 整洁代码风格下载器实样）

* **攻击类型**：初始访问 / 执行 / 防御规避 · 假冒外贸技术标书双扩展名投递与低熵整洁代码风格 `.wsf` 静默下载器（不含终端密码框或网页登录界面）
* **活跃时间与地区**：2026-11-26 首次捕获（MalwareBazaar 归档） · 诱饵命名面向土耳其语企业电梯维保采购场景；原档案未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：归档原始交付名 `2026 264 ASANSÖR TAMİRİ TEKNİK ŞARTNAMESİ 7014708175_AWB_KIX_KOB_432_20261120.pdf.wsf`（Windows Script File `.wsf` 容器，实测 `3,721` 字节，无代码签名；本地样本实体仅以哈希命名）
  * **恶意家族与关联活动**：情报归属 `FormBook`（原档案标注 `KMK` 商业窃密分发线，与 `6ecae7ba` 呈同源多态变体关系）
  * **外联二阶段 URL（已去活）**：`hxxps://mebel-leningradka[.]ru/images/pdgzysu/pfnteuz/hgyxsle/55kmk[.]ps1`（落地暂存目录 `C:\Temp\`；脚本无任何 UI 弹窗或凭据输入界面）
  * **SHA-256**：`d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd`（原始加密归档 ZIP SHA-256：`5da4d6727f27027a4ad659feda6508325ea30a6b1b7e861ac75b1aca43874fcf`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-WSF-KMK_d8911e00ee87_d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-WSF-KMK_d8911e00ee875acf.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`.pdf.wsf` 电梯维保标书主题双扩展名投递

* **行为序列与强迫交互**：
  1. 依据原档案情报元数据，攻击者以超长土耳其语电梯维修技术规范书文件名并拼接 `.pdf.wsf` 双扩展名向企业采购目标投递，利用资源管理器隐藏扩展名或长文件名视觉截断诱骗双击打开。
  2. 本地脚本字节本身不含邮件正文或钓鱼页面 UI，原始交付文件名来源自 MalwareBazaar 情报归档记录。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（情报归档记录）】**
> * `"2026 264 ASANSÖR TAMİRİ TEKNİK ŞARTNAMESİ 7014708175_AWB_KIX_KOB_432_20261120.pdf.wsf"`（土耳其语：“2026 264 号电梯维修技术规范书 7014708175_AWB_KIX_KOB_432_20261120.pdf.wsf”）

#### 阶段 2：`.wsf` 容器解析与低熵规范化 JScript 执行

* **行为序列与强迫交互**：
  1. 目标双击文件后，系统由 `wscript.exe` 解析 XML `<job><script language="JScript">` CDATA 区块并进入严格模式自执行闭包。
  2. 脚本摒弃高熵乱码混淆，刻意采用工整模块化结构与清晰英文工程注释，以此降低基于字符熵值和混淆特征的静态检测灵敏度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：外联拉取 `55kmk.ps1` 与静默窃密边界说明

* **行为序列与强迫交互**：
  1. 脚本确保 `C:\Temp\` 目录存在，经 COM 网络组件从被入侵站点拉取远程 `55kmk[.]ps1`，以随机 8 位字母数字命名落盘并静默拉起 PowerShell 绕过策略执行。
  2. 静态分析边界说明：外层 `3,721` 字节 `.wsf` 源码已完整核验，但远程二阶段 `.ps1` 未落盘，其下游 `FormBook` 浏览器与邮箱凭据窃取行为依据原档案情报元数据，无法仅凭首阶段脚本字节直接证伪或证实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **XML 脚本容器与整洁风格结构特征**：
  * 外层通过 `<?xml version="1.0"?><job><script language="JScript"><![CDATA[ ... ]]></script></job>` 封装，内部使用 `'use strict';` 与规范工程注释划分执行阶段（仅列出非功能性架构骨架，不含可执行下载逻辑）：
```text
<?xml version="1.0"?>
<job><script language="JScript"><![CDATA[
  'use strict';
  // ---- Execution context builder ----
  // buildContext(url, folder, attempts) / freshContext() -> 绑定目标 URL 与 C:\Temp\
  // ---- Step 1..3 & Pipeline ----
  // chain(ensureFolder, retrieveContent, saveAndLaunch) -> 目录检查 -> 远程检索 -> 暂存并静默拉起 PowerShell
]]></script></job>
```
* **架构原理与防御缓解措施**：
  * **架构原理**：利用冷门 `.wsf` 容器承载疑似大模型风格的低熵可读 JScript，规避高熵混淆检测，并将实际恶意载荷延迟至二阶段远程 PowerShell 拉取。
  * **防御缓解措施**：对邮件及桌面附件强制阻断 `.pdf.wsf` 等双扩展名脚本；限制终端 `wscript.exe` 解析 `.wsf` 后产生外联请求及派生隐藏参数 `powershell.exe` 的高危进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本归档记录及本地落盘 `.wsf` 实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd`）：[https://bazaar.abuse.ch/sample/d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd/](https://bazaar.abuse.ch/sample/d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-WSF-KMK_d8911e00ee87_d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-WSF-KMK_d8911e00ee875acf.wsf`
