# [sample] APT_Gamaredon_2025Dec_PterodoChunkedVBS_7e370c8d（2025 年 12 月俄 FSB Gamaredon APT Pterodo 多态碎片拼接 VBS 实样）

* **攻击类型**：APT 定向鱼叉投递与多态脚本后门（Windows WSH / VBScript 碎片拼接混淆植入）
* **活跃时间与地区**：2025-12-20（外部情报归属捕获日期） · 东欧（关联乌克兰军政通知鱼叉链条） · 单包静态实测样本 1 枚（26,684 字节）
* **涉事软件与样本**：恶意家族归属 `Gamaredon-Pterodo`（Aqua Blizzard / Primitive Bear，外部情报推断）；原始交付文件名推断 `pterodo.vbs`（26,684 字节）；关联母事件档案 `[APT] Gamaredon 2025军政通知XHTML页面HTML走私释放压缩包诱点HTA`；本地实样 SHA-256 `7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc`（加密归档包 SHA-256 `0219157a0d1907fc0ac9f2c4b7138fb958899b202ab5820a219cd19ae02886f3`；样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon-Pterodo_7e370c8d16a9_7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon-Pterodo_7e370c8d16a92098.vbs`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游鱼叉诱饵投递（关联母事件推断）

* **行为序列与强迫交互**：
  1. 依据关联母事件外部情报，Gamaredon 常通过假冒乌克兰军政通知的 XHTML 页面实施 HTML 走私，或借助伪造公文 LNK 快捷方式在终端释放压缩包与二阶段 VBS 脚本。
  2. 本样本本体为纯 VBScript 后阶段载荷，脚本文本内未包含任何前端网页、登录框或可交互 UI 诱饵元素。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：脚本落地与静默执行

* **行为序列与强迫交互**：
  1. 载荷落地后由 Windows 脚本宿主（`wscript.exe`）执行，脚本体积 26,684 字节，以明文 VBScript 形态运行，无需编译为 PE 可执行文件。
  2. 脚本首行即声明抑制运行时异常弹窗，避免混淆语句或环境差异触发系统报错而暴露给受害者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多态混淆解码与系统环境读取

* **行为序列与强迫交互**：
  1. 脚本主体通过海量 2–4 字符极短字符串片段逐段拼接构造运行时字符串与组件名，并在正常拼接逻辑间穿插随机死变量声明、空循环及随机数调用以干扰静态解析。
  2. 执行流包含基于 COM 组件的注册表读取操作（`CreateObject(...).RegRead(...)`），用于探测或读取目标终端本地配置信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：潜在外联与后续载荷衔接（字节边界说明）

* **行为序列与强迫交互**：
  1. 外部情报将该类约 26 KB 的 `pterodo.vbs` 归类为负责宿主机指纹采集、C2 轮询与后续载荷拉取的轻量化驻留脚本。
  2. 本地静态字节核验显示本样本明文部分未出现硬编码 URL、域名、C2 指令或密码输入框，具体回连地址与后续载荷逻辑依赖运行时字符串拼接后动态解析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件头与异常屏蔽特征**：样本为 26,684 字节纯文本 VBS，文件头十六进制魔数 `6f6e206572726f72`（ASCII `on error`），首行采用 `on error resume next` 全局屏蔽运行时错误提示。
* **极短碎片拼接与死代码插花**：正文使用类似 `grantZMa = grantZMa + "nI"` 的 2–4 字符同变量高频拼接构造载荷语义，并在其间随机穿插 `dim layingQ86`、`Do While`、`Rnd`、`Randomize`、`Loop` 与 `Close` 等无意义控制流与未初始化对象干扰，每次投递重随变量名与死代码以规避哈希查杀。
* **COM 对象与注册表调用**：字节层面可直接检出 `CreateObject` 与 `RegRead` 组合调用，静态分析可识别其生成器结构骨架，但完整载荷语义与网络端点受碎片拼接混淆影响无法仅凭明文静态全量还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为单包实样静态复核档案，无独立外部网页报告 URL（样本来源池：`MalwareBazaar_Live_2026`；关联母事件：`wiki/[APT攻击] APT Campaigns/[APT] Gamaredon 2025军政通知XHTML页面HTML走私释放压缩包诱点HTA.md`）。
* **真实下载样本**：
  * SHA-256：`7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc`
  * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon-Pterodo_7e370c8d16a9_7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon-Pterodo_7e370c8d16a92098.vbs`
  * 本地语料解包与归档路径：[7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7e370c8d16a92098/7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.vbs)、[7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip)
