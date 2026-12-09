# [sample] WinWSF_VIPKeylogger_2026Nov_UrgentQuote_KMKCampaign_6ecae7ba（2026-11-25 VIPKeylogger 紧急询价单 .wsf 语义同义改写多态下载器实样）

* **攻击类型**：初始访问 / 执行 / 防御规避 · 紧急询价单主题投递与自然语言同义改写多态 `.wsf` 下载器（不含终端密码弹窗或网页登录框）
* **活跃时间与地区**：2026-11-25 首次捕获（MalwareBazaar 归档） · 诱饵命名面向土耳其语商贸询价场景；原档案未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：归档原始交付名 `Acil fiyat teklifi talebi 11252026.wsf`（Windows Script File `.wsf` 容器，实测 `3,813` 字节，无代码签名；本地样本实体以哈希命名）
  * **恶意家族与关联活动**：情报归属 `VIPKeylogger`（原档案标注与次日 `d8911e00` 属同一 `KMK` 商业窃密分发流水线）
  * **外联二阶段 URL（已去活）**：`hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/111KMK[.]ps1`（落地暂存目录 `C:\Temp\`；脚本无任何伪造输入框或登录 UI）
  * **SHA-256**：`6ecae7bae50c5865b7c37a867fac8d8b8a5650cfd534ed3e2e5cd9304f7932bb`（原始加密归档 ZIP SHA-256：`fc73c2d97091f7f160e5faa4b48af26eb6ed06b493e1be19282b88340f134244`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger-WSF-KMK_6ecae7bae50c_6ecae7bae50c5865b7c37a867fac8d8b8a5650cfd534ed3e2e5cd9304f7932bb.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger-WSF-KMK_6ecae7bae50c5865.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：紧急报价请求主题 `.wsf` 投递

* **行为序列与强迫交互**：
  1. 依据原档案情报元数据，攻击者以土耳其语“紧急报价请求”配合日期编号命名 `.wsf` 附件向目标投递，借助商务报价紧迫感诱导收件人双击查看。
  2. 本地 `.wsf` 字节为纯后台下载器逻辑，不含 UI 弹窗或页面文案，原始交付文件名及捕获日期源自外部归档元数据。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（情报归档记录）】**
> * `"Acil fiyat teklifi talebi 11252026.wsf"`（土耳其语：“紧急报价请求 11252026.wsf”）

#### 阶段 2：自然语言同义改写实现多态 `.wsf` 执行

* **行为序列与强迫交互**：
  1. 受害者运行脚本后由 `wscript.exe` 解析 `<script language="JScript">` CDATA 区块。
  2. 相比同源变体 `d8911e00`，本样本逻辑结构等价，但注释语句、函数名与参数名全部经过自然语言级同义改写，以此生成全新哈希并绕过基于字面字符串与固定注释的静态查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拉取 `111KMK.ps1` 与静态边界说明

* **行为序列与强迫交互**：
  1. 脚本确认 `C:\Temp\` 存在后向被入侵域名请求 `111KMK[.]ps1`，在本地生成随机 8 位命名 `.ps1` 文件并隐藏调用 PowerShell 执行。
  2. 静态分析边界说明：外层 `3,813` 字节 `.wsf` 源码已完整核验，但二阶段 `111KMK[.]ps1` 未落盘，本地字节仅见通用下载器逻辑，无键盘记录或家族专属特征，其 `VIPKeylogger` 归属与 `KMK` 同源关联依托外部情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **同源样本语义改写多态对照（与 `d8911e00` 结构等价映射）**：
  * 两样本均采用 `<?xml version="1.0"?><job><script language="JScript"><![CDATA[ ... ]]></script></job>` 与 `'use strict';`，仅将英文注释与标识符整套替换为同义表达（不输出可执行下载逻辑）：
```text
区块注释映射:
  Execution context builder          -> Construct the operational context
  Step 1: ensure target folder ...   -> Phase 1: ensure the workspace directory ...
  Step 2: retrieve remote content    -> Phase 2: retrieve the remote payload
  Step 3: save payload and launch it -> Phase 3: persist payload and invoke it
函数与形参映射:
  buildContext(url, folder, attempts) / freshContext() -> buildContext(endpoint, workDir, attempts) / initialContext()
  ensureFolder / retrieveContent / saveAndLaunch / chain -> ensureDirectory / retrievePayload / persistAndInvoke / chainPhases
```
* **架构原理与防御缓解措施**：
  * **架构原理**：借助自然语言语义改写批量生成无乱码、低熵的多态脚本变体，使字面签名与哈希校验失效。
  * **防御缓解措施**：依托抽象语法树（AST）与跨组件行为链建模（`.wsf` 容器触发 COM 网络下载并落盘派生隐藏参数 `powershell.exe`）实施语义级阻断，避免依赖脆弱的注释或变量名规则。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本归档记录及本地落盘 `.wsf` 实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`6ecae7bae50c5865b7c37a867fac8d8b8a5650cfd534ed3e2e5cd9304f7932bb`）：[https://bazaar.abuse.ch/sample/6ecae7bae50c5865b7c37a867fac8d8b8a5650cfd534ed3e2e5cd9304f7932bb/](https://bazaar.abuse.ch/sample/6ecae7bae50c5865b7c37a867fac8d8b8a5650cfd534ed3e2e5cd9304f7932bb/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger-WSF-KMK_6ecae7bae50c_6ecae7bae50c5865b7c37a867fac8d8b8a5650cfd534ed3e2e5cd9304f7932bb.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger-WSF-KMK_6ecae7bae50c5865.wsf`
