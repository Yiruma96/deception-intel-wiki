# [sample] Windows_202611_Arechclient2_SectopRAT_FreightBroker_Invtool_VBS_a1f020b9（2026-11 Arechclient2/SectopRAT 货运经纪协议与 invtool 双向 ChrW 解码 VBScript 实样）

* **攻击类型**：其他用户行为诱骗（Execution / Defense Evasion） · 货运物流合同命名伪装、`invtool` 算术状态机混淆与双向 `ChrW` 解码投递器
* **活跃时间与地区**：2026-11-05 首次捕获（MalwareBazaar 归档标签 `31-77-168-93, 85-120-253-85, Arechclient2, NetSupport, SectopRAT, vbs`） · 面向 Windows 终端（情报归档关联北美物流与货运经纪业务场景）；文件体积 `31,305` 字节（`1,089` 行），原档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：记录交付文件名 `Broker-Carrier Agreement.vbs`（本地实样不含假密码框或前端 UI） · 构建器伪装标识 `bundle id f66605ca / rev f5cd-dfc5 (invtool)` · 情报归属恶意家族 `Arechclient2` / `SectopRAT`（`Arechclient2-SectopRAT-VBS`） · 情报关联 IP 标签（未出现于实样明文）：`31[.]77[.]168[.]93`、`85[.]120[.]253[.]85` · 实样 SHA-256：`a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54`（加密归档 ZIP SHA-256：`13fb758084c3b8b18adaac4d61403bc22ab64075e246f5fb5c224124586dcbd0`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Arechclient2-SectopRAT-VBS_a1f020b9708c_a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Arechclient2-SectopRAT-VBS_a1f020b9708cb37c.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：货运经纪协议附件社工投递

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 收录情报，攻击者面向货运与物流调度环节投递以承运协议命名的脚本附件 `Broker-Carrier Agreement.vbs`，诱导从业人员双击签署或审阅协议。
* **真实诱骗原话 / 界面文案**：（投递邮件正文未披露，仅记录附件文件名伪装）

> **【原文转述话术】**
> * 以货运经纪承运协议命名附件诱骗物流调度人员打开：`Broker-Carrier Agreement.vbs`（英语，意为“经纪人-承运人协议”）。

#### 阶段 2：`invtool` 构建标识伪装与算术状态机混淆

* **行为序列与强迫交互**：
  1. 脚本第 1–2 行嵌入带有随机哈希标记与 `(invtool)` 后缀的工程构建注释，将恶意脚本包装为内部构建包产出物。
  2. 代码通篇采用大小写随机混排的关键字（如 `SELECT case`、`CaSE`、`eLSEiF`），并通过对 16 位整型变量反复执行 `Mod 3`、`Mod 2`、加法、`Xor` 与 `Mod 65536` 运算的算术花指令干扰控制流分析。
* **真实诱骗原话 / 界面文案**：

> **【脚本头部伪造构建标识（提取自实样第 1–2 行）】**
> * `"' bundle id f66605ca"`（“构建包编号 f66605ca”）
> * `"' rev f5cd-dfc5 (invtool)"`（“修订版 f5cd-dfc5 (invtool)”）

#### 阶段 3：多模式编码解析与条件双向 `ChrW` 字符串还原

* **行为序列与强迫交互**：
  1. 核心解码函数（`KXL5GSECJVOU`）支持多种输入编码格式分支：包括利用 XML DOM 对象与 `bin.base64` 数据类型解析 Base64 字节流、按分隔符拆分长整型码点串或直接处理原始文本。
  2. 函数先按索引偏移裁剪干扰前缀或后缀，随后依据参数执行模 256 位移或 `Xor` 逆变换，并根据方向标志位（`SV_L_D0UIY = 1`）控制将还原出的 `ChrW()` 字符前置逆序或后置正序拼接为运行时字符串与后续执行指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控家族归属与静态边界说明

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报标签，该投递链关联 `Arechclient2`（`SectopRAT`）及 `NetSupport` 等远控载荷，通常用于建立隐蔽远控会话窃取凭据。
  2. 静态边界说明：磁盘实样明文解码骨架中未直接出现上述情报 IP（`31[.]77[.]168[.]93`、`85[.]120[.]253[.]85`）、隐藏桌面 API 或密码输入框，外联配置与下游行为属未解包或情报归属范畴。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **定制构建器指纹与双向 `ChrW` 解码架构**：
  * **生成器可识别特征**：头部固定包含 `bundle id` 与 `(invtool)` 版本注释，主体采用无副作用的 16 位整数取模状态机与大量 `ChrW(&H...)` 算术表达拼装参数。
  * **动态字符串保护**：通过“Base64/码点解码 + 偏移裁剪 + 模加/异或变换 + 正逆序双向 `ChrW` 拼接”四重变换隐藏敏感 COM 对象名及执行指令，避免明文关键字触发静态规则。
* **防御缓解措施**：
  * 在邮件及办公文件传输边界阻断业务合同命名但后缀为 `.vbs` 的可执行脚本；针对 `wscript.exe` 内部高频调用 `ChrW` 动态拼接及利用 XML `bin.base64` 解码构造运行时脚本的行为实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54/](https://bazaar.abuse.ch/sample/a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54/)（来源池：`live_malwarebazaar` · 记录交付名 `Broker-Carrier Agreement.vbs`）
  * **SHA-256**：`a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54`（加密归档 ZIP SHA-256：`13fb758084c3b8b18adaac4d61403bc22ab64075e246f5fb5c224124586dcbd0`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Arechclient2-SectopRAT-VBS_a1f020b9708c_a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Arechclient2-SectopRAT-VBS_a1f020b9708cb37c.vbs`
  * **关联本地历史归档路径**：[a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a1f020b9708cb37c/a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.vbs)；[a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.zip)
