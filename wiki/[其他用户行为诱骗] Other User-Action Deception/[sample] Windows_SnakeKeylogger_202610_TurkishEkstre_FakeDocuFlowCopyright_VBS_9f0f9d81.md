# [sample] Windows_SnakeKeylogger_202610_TurkishEkstre_FakeDocuFlowCopyright_VBS_9f0f9d81（2026-10 SnakeKeylogger 土耳其对账单 Ekstre_2310.vbs：伪造 DocuFlow 企业版权头与密文混淆实样）

* **攻击类型**：其他用户行为诱骗（Initial Access / Execution / Defense Evasion） · 银行对账单附件伪装投递与伪造企业文档同步服务头部的 VBScript 加密加载器
* **活跃时间与地区**：2026-10-24 首次捕获（MalwareBazaar 归档，标注 `SnakeKeylogger`） · 面向土耳其财务办公场景的 Windows 终端；文件体积 `184,036` 字节（`1,203` 行；加密归档 ZIP 体积 `136,721` 字节），具体感染数量与涉案金额未披露
* **涉事软件与样本**：
  * **记录交付文件名**：`Ekstre_2310.vbs`（外层实样不含土耳其语文本、明文外联 URL 或假密码输入框）
  * **头部伪造标识**：`DocuFlow Service - document index sync (rev 7433)` / `(c) 2026 Quanta Systems Ltd. - authorized distribution.`（配置标识 `siteId = "emea-6262"`）
  * **恶意家族标注**：`SnakeKeylogger`（注：家族归属与对账单投递名源自原档案与 MalwareBazaar 标签；外层实样静态边界止步于加密载荷解包运行框架）
  * **混淆与执行特征**：27 字节 `siteKey` 密钥数组、`rotationSeed = 17`、64 字符自定义 `tokenCharset` 编码表与分段拼接的 `licenseBlob` 密文（`recordLength = 26504`）；尾部 `1,026` 行（第 178–1203 行）为以 `'Z` 起始的高熵 ASCII 噪声注释串（末段标记 `'ZPLD_E*/`）；通过进程环境变量 `TKV_SYNC_TAG_120` 传递运行参数并在 `%TEMP%\zyeh93dk*` 写入与清理临时文件
  * **样本 SHA-256**：`9f0f9d81aebe0635e801279c32936387dcce71a3791fe9c4e2c8e4e7083309dc`（加密归档 ZIP SHA-256：`a4778d6d37ac414983f47d12e955bb97cae6505541f32b43c7eee357a607d3ee`）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SnakeKeylogger_9f0f9d81aebe_9f0f9d81aebe0635e801279c32936387dcce71a3791fe9c4e2c8e4e7083309dc.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SnakeKeylogger_9f0f9d81aebe0635.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其对账单附件命名伪装投递

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将脚本伪装为土耳其语银行月度对账单 `Ekstre_2310.vbs` 进行投递，诱导企业财务人员双击交由 `wscript.exe` 执行。
  2. 文件内部不含任何假登录框、银行覆盖层或可视化交互窗口。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以土耳其语银行对账单主题命名附件进行投递：`Ekstre_2310.vbs`（土耳其语 `Ekstre` 意为“银行对账单”）。

#### 阶段 2：伪造企业软件版权头与千行高熵注释混淆

* **行为序列与强迫交互**：
  1. 与外贸对账单文件名完全相反，脚本第 1–2 行刻意伪造名为 `Quanta Systems Ltd.` 的企业文档索引同步服务版权头，并辅以 `siteId`、`licenseBlob`、`recordLength` 等仿软件配置变量名称误导人工初审与文本规则扫描。
  2. 第 178–1203 行（共 `1,026` 行）附加大量以 `'Z` 开头的高熵 ASCII 注释字符串（以 `'ZPLD_E*/` 结束），进一步干扰特征统计与字节分布分析。
* **真实诱骗原话 / 界面文案**：

> **【脚本头部伪造企业版权注释（提取自实样第 1–2 行）】**
> * `"' DocuFlow Service - document index sync (rev 7433)"`（“DocuFlow 服务 - 文档索引同步（修订版 7433）”）
> * `"' (c) 2026 Quanta Systems Ltd. - authorized distribution."`（“(c) 2026 Quanta Systems 有限公司 - 授权发行。”）

#### 阶段 3：流密钥解密、临时文件落地运行与自清理

* **行为序列与强迫交互**：
  1. 脚本利用 `siteKey` 字节数组与 `tokenCharset` 自定义字符映射表对分段 `licenseBlob` 执行解码与流异或解密，生成 `512` 字节配置数组（含待创建组件名、文件后缀及执行命令参数）与二阶段 UTF-8 代码。
  2. 解码文本写入系统临时目录（`%TEMP%\zyeh93dk*`），同时在进程环境变量 `TKV_SYNC_TAG_120` 写入配置上下文并同步拉起执行，随后立即尝试删除临时文件销毁落地痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密载荷部署归属

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 情报归类，解密后的二阶段载荷用于部署 `SnakeKeylogger` 木马，窃取浏览器与邮件客户端凭据及键盘输入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **商业软件版权拟态与多阶段密文加载架构（提取自本地实样静态核验）**：
  * **双面欺骗与加密特征**：脚本外层以虚构商业版权声明（`DocuFlow Service` / `Quanta Systems Ltd.`）配合合规风味变量名掩盖恶意加载结构，真实命令参数全部经自定义字符集编码与流密钥加密后切分存入配置头数组，尾段充斥 1,026 行 `'Z` 注释块干扰熵值与特征匹配（已省略具体解密实现细节）。
  * **防御缓解措施**：在邮件与传输边界拦截外部来源的 `.vbs` 附件；静态检测重点识别“业务账单类外部投递文件名与脚本内嵌软件版权声明语义矛盾”、“包含长分段编码变量与大面积 `'Z` 前缀噪声注释”的结构异常；终端侧针对 `wscript.exe` 写入 `%TEMP%` 临时文件并结合自定义进程环境变量派生子进程的行为链实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/9f0f9d81aebe0635e801279c32936387dcce71a3791fe9c4e2c8e4e7083309dc/](https://bazaar.abuse.ch/sample/9f0f9d81aebe0635e801279c32936387dcce71a3791fe9c4e2c8e4e7083309dc/)（来源池：`live_malwarebazaar` · 记录交付名 `Ekstre_2310.vbs`）
  * **完整 SHA-256**：`9f0f9d81aebe0635e801279c32936387dcce71a3791fe9c4e2c8e4e7083309dc`（加密归档 ZIP SHA-256：`a4778d6d37ac414983f47d12e955bb97cae6505541f32b43c7eee357a607d3ee`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SnakeKeylogger_9f0f9d81aebe_9f0f9d81aebe0635e801279c32936387dcce71a3791fe9c4e2c8e4e7083309dc.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SnakeKeylogger_9f0f9d81aebe0635.vbs`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9f0f9d81aebe0635\9f0f9d81aebe0635e801279c32936387dcce71a3791fe9c4e2c8e4e7083309dc.vbs`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9f0f9d81aebe0635\9f0f9d81aebe0635e801279c32936387dcce71a3791fe9c4e2c8e4e7083309dc.zip`
