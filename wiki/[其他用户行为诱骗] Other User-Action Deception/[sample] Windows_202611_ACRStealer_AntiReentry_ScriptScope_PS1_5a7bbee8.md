# [sample] Windows_202611_ACRStealer_AntiReentry_ScriptScope_PS1_5a7bbee8（2026-11 ACRStealer 防重入作用域守护与控制流平坦化 PowerShell 实样）

* **攻击类型**：其他用户行为诱骗（Execution / Defense Evasion） · 高度混淆 PowerShell 窃密加载器、调用栈防重入守卫与控制流平坦化
* **活跃时间与地区**：2026-11-09 首次捕获（MalwareBazaar 归档标签 `ACRStealer, ps1`） · 面向 Windows 终端；文件体积 `2,019,260` 字节（`1,741` 行），原档案未披露具体地区、感染规模与涉案金额
* **涉事软件与样本**：记录交付文件名 `sample2.ps1`（本地实样不含密码输入框、UI 窗体或诱导剪贴板载荷） · 情报归属恶意家族 `ACRStealer`（`ACRStealer-PS1`） · 实样 SHA-256：`5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536`（加密归档 ZIP SHA-256：`ee1323ea79c755d71fb6c865f3566a1abdd7d7e167505bd774f14a23efb730d4`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ACRStealer-PS1_5a7bbee80279_5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ACRStealer-PS1_5a7bbee80279f2fb.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工诱饵投递与触发 PowerShell 脚本执行

* **行为序列与强迫交互**：
  1. 依据原档案收录，攻击者投递高度混淆的 PowerShell 加载器脚本（MalwareBazaar 记录名 `sample2.ps1`），待前置投递链触发本地 PowerShell 解释器运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：脚本作用域防重入守卫与调用栈反分析校验

* **行为序列与强迫交互**：
  1. 脚本入口（第 2–5 行）初始化脚本级状态变量 `$script:x4d749d84`，并利用 `Get-Variable -Name _oMxfUCf -Scope Script` 结合 `Get-PSCallStack` 调用栈深度检查（判断 `Count <= 2` / `Count <= 1`）构建防重入互斥与执行上下文检测守卫。
  2. 若校验通过，脚本通过连续位异或（`-bxor`）动态更新状态变量值并调用随机命名函数（如 `xHZ4mxBUn`、`YWvfqbLChIFKOIF`、`hGDB7oz1rhrmPS_CKtq3`），规避静态模拟执行器与沙箱重复遍历。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：控制流平坦化、算术恒等式膨胀与良性词表诱饵填充

* **行为序列与强迫交互**：
  1. 脚本主体采用基于大整数状态值与 `while` / `switch` 分发器的控制流平坦化架构，逐轮经 `-bxor` 变换跳转分支并配合迭代计数器防死循环保护。
  2. 全文充斥冗余浮点与长整型等价算术恒等式（如加减同值抵消运算），并在代码块中嵌入包含正常 PowerShell 系统管理命令名的字符串块（`$_ty6ds5UM`）作为统计特征噪声，使样本膨胀至约 `2.02 MB`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密家族归属与静态边界说明

* **行为序列与强迫交互**：
  1. MalwareBazaar 情报归档将其标注为 `ACRStealer`（该家族通常用于窃取浏览器凭据、会话 Cookie 与加密资产数据）。
  2. 静态边界说明：本地实样字节内无任何明文 URL、密码输入框 UI、Steam 死信箱 C2、CVE-2024-21412 利用链或 ClickFix 剪贴板诱骗文本；相关家族归属来源于源情报池标注，具体二阶段网络行为需动态分析确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反重入控制流与膨胀混淆机制**：
  * **执行环境与重入守卫**：利用 PowerShell 脚本作用域变量检查（`Get-Variable -Scope Script`）和调用栈深度判断（`Get-PSCallStack`）限制分析器模拟执行路径。
  * **高密度冗余噪声**：借助多层嵌套的等价算术恒等式、无副作用 `[Math]` 运算、`while-switch` 状态机跳板及随机系统 Cmdlet 词表填充大幅抬高脚本体积至 `2.02 MB`，干扰静态正则与词袋模型判定。
* **防御缓解措施**：
  * 对无数字签名的超大体积 `.ps1` 脚本（逾 `1 MB`）在解析前进行抽象语法树简化或死代码折叠，将“高频 `Get-PSCallStack` 检测 + 大量等价算术恒等式 + 高分支平坦化 `switch`”组合直接标为高危混淆加载器特征并阻断运行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536/](https://bazaar.abuse.ch/sample/5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536/)（来源池：`live_malwarebazaar` · 记录交付名 `sample2.ps1`）
  * **SHA-256**：`5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536`（加密归档 ZIP SHA-256：`ee1323ea79c755d71fb6c865f3566a1abdd7d7e167505bd774f14a23efb730d4`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ACRStealer-PS1_5a7bbee80279_5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ACRStealer-PS1_5a7bbee80279f2fb.ps1`
  * **关联本地历史归档路径**：[5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5a7bbee80279f2fb/5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.ps1)；[5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5a7bbee80279f2fb0f509eff126c7672ccb42ff151bbff89fe3030c5eb43c536.zip)
