# [sample] Windows_202611_XWorm_EmployeePerformance_325MB_MathFraktur_JapaneseJSONBloat_JS_57f86505（2026-11-30 伪装年终员工绩效名单 3.25 MB 日语假名膨胀与字符集对抗 JS 实样）

* **攻击类型**：其他用户行为诱骗 · HR 绩效考核诱饵投递与多语种结构化填充反分词规避（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-30 首次捕获（MalwareBazaar 归档） · 借年末企业 HR 员工绩效评审主题投递；具体受害人数与涉案金额未披露
* **涉事软件与样本**：原始交付元数据名 `2025 & 2026 employee performance list.JS`（JScript 脚本，实测 `3,251,407` 字节 / 约 `3.25 MB`，注：旧归档名中 `325MB` 为小数点缺失误记） · 恶意家族标注 `XWorm` / `XWorm-MathFraktur-JPBloat-JS` · 网络 IOC：样本明文内未检出硬编码外部 URL · 样本 SHA-256：`57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb`（归档 ZIP SHA-256：`93fc6b24fe3377d92e7ba46dca42610bfd8459fdad6c0d473a213d88fdc61d42`，`1,390,875` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm-MathFraktur-JPBloat-JS_57f86505e11a_57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm-MathFraktur-JPBloat-JS_57f86505e11a849d.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：年末员工绩效评估文件投递

* **行为序列与强迫交互**：
  1. 依据原档案元数据记录，攻击者利用年底考核周期将恶意脚本命名为 `2025 & 2026 employee performance list.JS`，针对企业员工对绩效评估结果的关注心理实施投递。
  2. 样本本体不含有任何可见网页表单、授权对话框或假密码框，完全依赖文件名语义触发用户双击。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"2025 & 2026 employee performance list.JS"`（英语：“2025 与 2026 年员工绩效名单.JS”）

#### 阶段 2：多字节横幅与超大体积 JSON 膨胀规避

* **行为序列与强迫交互**：
  1. 文件首尾及注释区大量重复制表符边框、Emoji 与数学哥特体（Math-Fraktur）字符横幅，主体则嵌入总计约 3.25 MB 的重复日语五十音图及网络俚语 JSON 键值对。
  2. 上述多字节文本填充一方面突破部分轻量级扫描引擎的文件大小或字符串提取阈值，另一方面刻意制造高密度 CJK 子词分词膨胀，挤占基于大语言模型的自动化分析上下文窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：分隔符拼接与脚本宿主调用

* **行为序列与强迫交互**：
  1. 在冗余填充块间隙隐藏核心控制流，使用特殊 Unicode 符号作为字符串分隔标记动态还原对象名称。
  2. 经 `wscript.exe` 解析跳过死数据结构后，脚本调用 `ActiveXObject` 与 `WScript` 接口继续触发后续恶意行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控部署归属与静态边界

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报标注，该投递链最终关联 `XWorm` 远控木马。
  2. 静态核验边界：本地 3.25 MB 脚本中非 ASCII 填充占绝大多数，未在明文片段中直接发现外连 URL，完整攻击载荷行为需在剥离死数据或沙箱执行后进一步确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **对抗架构概念**：
  * **反分词与多语种结构膨胀**：借助高重复度的多字节 Unicode 符号（Math-Fraktur、制表符、阿拉伯语及日语假名 JSON 数组）拉低可打印 ASCII 占比并制造极高的分词开销，同时结合固定分隔符动态拼接敏感对象标识。
  * **死数据穿插隐匿**：将真实 `ActiveXObject` 控制流切碎后穿插于海量无害 JSON 结构体与注释横幅之间。
* **防御缓解措施**：
  * 限制企业终端双击运行外部 `.js` 脚本，在检测管线中先执行抽象语法树（AST）死数据剪枝、高重复度非 ASCII 文本块剥离及编码归一化，再送入静态规则或模型分析。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb/](https://bazaar.abuse.ch/sample/57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb/)
  * **完整 SHA-256**：`57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb`（`3,251,407` 字节；原始归档 ZIP SHA-256：`93fc6b24fe3377d92e7ba46dca42610bfd8459fdad6c0d473a213d88fdc61d42`，`1,390,875` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm-MathFraktur-JPBloat-JS_57f86505e11a_57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm-MathFraktur-JPBloat-JS_57f86505e11a849d.js`
