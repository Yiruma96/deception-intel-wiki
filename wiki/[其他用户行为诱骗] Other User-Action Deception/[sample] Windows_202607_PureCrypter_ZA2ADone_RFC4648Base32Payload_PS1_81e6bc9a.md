# [sample] PureCrypter RFC-4648 Base32 内存加载 PowerShell 样本（ZA2A_DONE.ps1 · 纯 Base32 编码加载 · 81e6bc9a）

* **攻击类型**：其他用户行为诱骗（编码负载与内存反射加载 / Script Loader） · 将完整下阶段负载编码为纯大写 RFC-4648 Base32 长串而非传统 Base64，以规避依赖 `FromBase64String` 与 Base64 字符分布特征的静态检测规则，并在运行期自解码后直接交由内存解释执行
* **活跃时间与地区**：2026-07-12 首次捕获（MalwareBazaar 归档） · 面向 Windows 终端环境；原始档案未披露具体受害地区、感染数量或涉案金额
* **涉事软件与样本**：
  * **载体脚本**：`ZA2A_DONE.ps1`（`1,314,627` 字节，35 行明文 PowerShell 脚本）
  * **归档家族与标签**：`PureCrypter` / `PureCrypter-Base32-PS1`（MalwareBazaar 归档归类）
  * **外联与载荷边界**：明文脚本正文中无任何外联 URL，全部负载内嵌于脚本变量 `$page` 中
  * **SHA-256**：`81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureCrypter-Base32-PS1_81e6bc9a79e4_81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureCrypter-Base32-PS1_81e6bc9a79e4234f.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本载体投递与触发前置

* **行为序列与强迫交互**：
  1. 攻击样本以独立 PowerShell 脚本 `ZA2A_DONE.ps1`（约 1.31 MB）形式出现，原档案推测其可经钓鱼邮件脚本附件或引导复制执行命令的社工页触发运行。
  2. 就已归档的 `.ps1` 本身而言，文件内部不包含桌面弹窗、密码输入框或网络下载指令，属于单包自包含负载载体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（脚本内不含面向用户的交互界面文案）。

#### 阶段 2：RFC-4648 Base32 大块负载内嵌规避静态特征

* **行为序列与强迫交互**：
  1. 脚本首部声明超长字符串变量 `$page`，内置约 1.31 MB 的纯 `[A-Z2-7]` 字符集编码文本（前缀如 `ERCXEUTPOJAWGVCJJ7XFA4SFIZ...`）。
  2. 通过放弃常用的 `[Convert]::FromBase64String` 与 Base64 字符集，样本可绕过仅针对 Base64 API 关键字或字符分布的静态规则。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：运行期自定义解码与静默内存执行

* **行为序列与强迫交互**：
  1. 执行阶段调用脚本内置解码函数 `Convert-Data` 按 5 位分组位运算将 `$page` 还原为字节数组，再以 `[System.Text.Encoding]::UTF8.GetString` 转换为明文脚本。
  2. 随后在外层 `try/catch` 静默异常捕获包裹下调用 `Invoke-Expression` 在内存中直接执行还原后的二阶段代码；情报归档将其归类为 `PureCrypter` 商业加壳器家族（常见用于投递远控或窃密木马，未展开静态解码的二阶段实际载荷不在明文层直接可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与编码特征（核验自实样 `81e6bc9a...ps1`，1,314,627 字节）**：
  * **高熵编码段**：全文共 35 行，主体体积由单行 `$page` 变量中的 RFC-4648 Base32 字符串占据，无分段下载或硬编码 C2 域名。
  * **核心机制摘要**：以自定义查表移位解码逻辑替代系统内置 Base64 转换接口，并利用动态表达式求值与静默错误处理隐藏内存加载过程（涉及脚本混淆规避与内存动态执行两类行为）。
* **端侧防御与检测要点**：
  * 静态网关应对脚本中出现超长高熵 `[A-Z2-7=]` 字符块与自实现位运算解码逻辑触发启发式告警，不应仅依赖 `FromBase64String` 关键字。
  * 终端行为防护应对 PowerShell 进程执行超大内存动态脚本求值及后续无签名程序集反射加载实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `PureCrypter-Base32-PS1_81e6bc9a79e4234f.ps1` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c/](https://bazaar.abuse.ch/sample/81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c/)
  * **SHA-256**：`81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureCrypter-Base32-PS1_81e6bc9a79e4_81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureCrypter-Base32-PS1_81e6bc9a79e4234f.ps1`
