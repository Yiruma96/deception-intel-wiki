# [sample] Windows_202610_SnakeKeylogger_TurkishRFQ_ForgedTimeSyncITHeader_VBS_0a0dfd88（2026-10 SnakeKeylogger 土耳其询价单与伪造 TimeSync IT 服务头 VBScript 实样）

* **攻击类型**：其他用户行为诱骗（Execution / Defense Evasion） · 外贸询价单附件命名伪装与伪造企业 IT 时钟服务头部混淆 VBScript 投递器
* **活跃时间与地区**：2026-10-22 首次捕获（MalwareBazaar 归档标签 `geo, SnakeKeylogger, TUR, vbs`） · 面向土耳其外贸企业场景（Windows 终端）；文件体积 `156,070` 字节（`1,020` 行），原档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：记录交付文件名 `Fiyat Teklifi Talebi_22102026.vbs`（本地实样不含密码输入框或前端钓鱼界面） · 头部伪装企业标识 `Northbridge IT Solutions` / `TimeSync Service - clock drift monitor (rev 7337)`（`siteId = "emea-7741"`） · 情报归属恶意家族 `SnakeKeylogger`（`SnakeKeylogger-ForgedITHeader-VBS`） · 实样 SHA-256：`0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80`（加密归档 ZIP SHA-256：`b1b5c72be8b2a3bf1809ca6dc3af58733c038f82c1feeba17c07ab8f584680b`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SnakeKeylogger-ForgedITHeader-VB_0a0dfd88a061_0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SnakeKeylogger-ForgedITHeader-VB_0a0dfd88a061dc8a.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其语询价单附件伪装投递

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 收录情报，攻击者面向土耳其企业业务或销售环节投递名为 `Fiyat Teklifi Talebi_22102026.vbs` 的脚本附件，借高频外贸询价场景诱导受害者双击打开。
* **真实诱骗原话 / 界面文案**：（投递邮件正文未披露，仅记录附件文件名伪装）

> **【原文转述话术】**
> * 以土耳其语商贸询价单主题命名附件进行投递：`Fiyat Teklifi Talebi_22102026.vbs`（土耳其语，意为“报价请求”）。

#### 阶段 2：伪造企业 IT 时钟服务头部与符号噪声规避静态检测

* **行为序列与强迫交互**：
  1. 与外部商贸询价文件名形成反差的是，脚本第 1–2 行刻意伪造内部 IT 运维服务版权声明，并声明 `siteId = "emea-7741"` 等伪装配置字段以误导文本扫描器与人工初审。
  2. 脚本尾部（第 185–1020 行）附加大量以 `'Z` 开头的随机字符与十六进制噪声注释行，用以膨胀体积并稀释静态特征密度。
* **真实诱骗原话 / 界面文案**：

> **【脚本头部伪造企业 IT 服务注释（提取自实样第 1–2 行）】**
> * `"' TimeSync Service - clock drift monitor (rev 7337)"`（“TimeSync 服务 - 时钟漂移监控（修订版 7337）”）
> * `"' (c) 2026 Northbridge IT Solutions - internal distribution."`（“(c) 2026 Northbridge IT 解决方案 - 内部发行。”）

#### 阶段 3：多阶段编码载荷解包、临时落地执行与自清理

* **行为序列与强迫交互**：
  1. 脚本主体通过 80 行分段拼接的 `licenseBlob` 携带加密载荷，配合自定义字符集表（`tokenCharset`）、密钥数组（`siteKey`）与 `rotationSeed = 45` 参数在运行期还原二阶段 UTF-8 代码与配置参数列表。
  2. 解码后的脚本写入系统临时目录（`GetSpecialFolder(2)`），通过进程环境变量 `TKV_DIAG_STATE_522` 传递运行时状态并触发后台执行，随后尝试删除临时落地文件以清理痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密载荷部署归属与静态边界说明

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 情报归类，该 VBS 投递器用于部署 `SnakeKeylogger` 窃取本地浏览器及邮件客户端凭据。
  2. 静态边界说明：本地明文外层字节中无任何外联 URL、密码输入框或明文键盘钩子 API，`SnakeKeylogger` 家族归属与土耳其询价文件名源自外部情报归档，二阶段载荷内容需动态解包证实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **人机双面拟态与密文载荷封装架构**：
  * **双面欺骗结构**：邮件侧以商贸询价附件命名诱骗接收人点击，代码层则通过伪造 `Northbridge IT Solutions` 内部时钟同步脚本注释及配置变量命名规避文本启发式检测。
  * **加密与运行时解耦**：采用打乱映射表的自定义 Base64 编码结合类流密钥异或混淆有效载荷，并在启动二阶段进程后立即清理临时落地脚本，尾段填充 836 行高熵注释混淆字节分布。
* **防御缓解措施**：
  * 在邮件网关与压缩包投递边界默认拦截非信任来源的 `.vbs` 附件；终端侧针对 `wscript.exe` 解析大块高熵编码文本、向 `%TEMP%` 写入临时脚本并结合进程环境变量派生子进程的行为链实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80/](https://bazaar.abuse.ch/sample/0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80/)（来源池：`live_malwarebazaar` · 记录交付名 `Fiyat Teklifi Talebi_22102026.vbs`）
  * **SHA-256**：`0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80`（加密归档 ZIP SHA-256：`b1b5c72be8b2a3bf1809ca6dc3af58733c038f82c1feeba17c07ab8f584680b`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SnakeKeylogger-ForgedITHeader-VB_0a0dfd88a061_0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SnakeKeylogger-ForgedITHeader-VB_0a0dfd88a061dc8a.vbs`
  * **关联本地历史归档路径**：[0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0a0dfd88a061dc8a/0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80.vbs)；[0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0a0dfd88a061dc8ad13f65954c0c961120bade8ad92f946d10c4bc0bc9c1cf80.zip)
