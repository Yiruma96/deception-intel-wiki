# [sample] Windows 2026-05 StrelaStealer 英文词典 goto 混淆批处理实样（20 KB 伪散文标签跳转与变量拼接 · e9e82d14）

* **攻击类型**：其他用户行为诱骗（社会工程投递后静默执行的批处理混淆脚本投递器 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-05-21（MalwareBazaar 归档首次捕获） · 面向 Windows 终端用户；具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：原始交付文件名 `29528552611183566.bat`（Windows 批处理脚本，体积 `20,379` 字节，共 `308` 行） · 情报归属家族：`StrelaStealer`（`StrelaStealer-DictGoto-BAT`；MalwareBazaar 标签：`bat, StrelaStealer`） · 样本 SHA-256：`e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe`（原始加密归档 ZIP SHA-256：`e3747d536eb58ae344f8abc4e3d7b762b41a80f3125e40edffecec478aa61162`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/StrelaStealer-DictGoto-BAT_e9e82d14538b_e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/StrelaStealer-DictGoto-BAT_e9e82d14538b830f.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：批处理脚本打包投递

* **行为序列与强迫交互**：
  1. 攻击者通常结合上游压缩包或钓鱼附件投递纯数字命名的 `20,379` 字节批处理脚本 `29528552611183566.bat`，诱导用户触发运行。
  2. 本地实样自身仅作为无交互的静默执行载体，不含任何伪造登录界面或弹窗提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：首行标签跳转越过英文词典噪音区

* **行为序列与强迫交互**：
  1. 脚本由 `cmd.exe` 启动后，首行即执行跳转指令直接跳至目标标签，从而整体跳过前半段（第 2–158 行）及末尾段（第 164–308 行）填充的大量无关英文日常词汇，避开基于关键词频率与文件熵值的网关检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：单字符环境变量赋值拼接动态指令

* **行为序列与强迫交互**：
  1. 控制流进入核心标签块后，脚本利用随机英文单词组合而成的环境变量名逐字拆分并拼装真实系统命令，将关键动作隐匿在紧凑的连续赋值语句中执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：关联 `StrelaStealer` 邮箱窃密与静态边界说明

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 情报标签归属（`StrelaStealer`），该混淆外壳用于后续拉取并运行针对邮箱客户端凭据的窃密木马。
  2. 静态分析边界说明：本地实样文本中未出现明文下载 URL 或密码输入 UI，核心指令经变量分片混淆隐匿，具体外连地址与载荷释放行为需通过变量求值或动态沙箱观测予以确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **词典噪音填充与标签跳转混淆架构原理（提取自本地实样 `e9e82d14...bat`）**：
  * **核心架构（Initial Access / Execution / Defense Evasion）**：样本利用 Windows `cmd.exe` 执行标签跳转后忽略后续多余文本或死代码区的语法特性，在真实标签前后塞入约 `20 KB` 低熵英文词典词块，并在核心标签块内结合随机词组变量名实施单字符拼接还原，从而在无外部二进制壳的情况下同时干扰人工审阅与基于静态字符串匹配的规则引擎。
* **防御缓解措施**：
  * 对外部邮件或非受信目录中的 `.bat` / `.cmd` 批处理文件实施严格落地拦截；静态分析层应对 `goto` 死代码填充与高频 `set <var>=<单字符>` 变量拼接模式建立结构化去混淆与语法异常告警，并在终端层监控 `cmd.exe` 派生高危子进程或加载未知 DLL/PE 载荷的运行时行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe`）：[https://bazaar.abuse.ch/sample/e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe/](https://bazaar.abuse.ch/sample/e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe/)
  * 样本与归档校验：解包实样 SHA-256 `e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe`（`20,379` 字节）；原始加密归档 ZIP SHA-256 `e3747d536eb58ae344f8abc4e3d7b762b41a80f3125e40edffecec478aa61162`（`8,978` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/StrelaStealer-DictGoto-BAT_e9e82d14538b_e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/StrelaStealer-DictGoto-BAT_e9e82d14538b830f.bat`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e9e82d14538b830f\e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.bat`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e9e82d14538b830f\e9e82d14538b830fe0b04aeaa4f1c07eed6fb38187d915bb18112b18fc98c1fe.zip`
