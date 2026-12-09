# [sample] Windows 2025-11 南亚 Bitter（T-APT-17）Word 全局模板持久化实样 Normal.dotm（vbaData.xml eventDocOpen 劫持所有新建/打开 Word 文档触发 Call Shell 实样）

* **攻击类型**：Windows 定向攻击 · Microsoft Word 全局模板持久化（`Normal.dotm` 劫持 / `T1137.001`）与事件驱动 VBA 宏触发
* **活跃时间与地区**：2025-11-07 捕获 · 南亚国家背景组织 `Bitter`（`T-APT-17`）· 单包实样体积 `20,403` 字节
* **涉事软件与样本**：恶意组织 `Bitter`（`T-APT-17`，家族标签 `Bitter-NormalDotm-Persistence`）；载体为 Word 全局模板文件（原始文件名 `Normal.dotm`，样本归档扩展名为 `.doc`，文件头实为 OOXML ZIP 容器）；劫持持久化路径 `%APPDATA%\Microsoft\Templates\Normal.dotm`；核心内部组件 `word/vbaProject.bin`、`word/vbaData.xml`；SHA-256：`a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Bitter-NormalDotm-Persistence_a39a26838e6b_a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Bitter-NormalDotm-Persistence_a39a26838e6bc265.doc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始入侵后静默替换 Word 全局模板

* **行为序列与强迫交互**：
  1. `Bitter`（`T-APT-17`）先通过 CHM、Excel 或 LNK 等初始鱼叉载体完成目标主机初步入侵。
  2. 后续植入阶段不依赖常规计划任务或注册表自启动项，而是将恶意构造的 `Normal.dotm` 静默覆盖写入受害者本地路径 `%APPDATA%\Microsoft\Templates\Normal.dotm`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借日常良性 Word 文档操作激活受信任模板

* **行为序列与强迫交互**：
  1. 模板替换完成后，受害者在后续日常工作中无论是新建 Word 文档，还是打开任意一份完全正常的良性 Word 文件，Microsoft Word 均会自动加载全局模板 `%APPDATA%\Microsoft\Templates\Normal.dotm`。
  2. 恶意代码依托全局模板的受信任上下文环境执行，避开外部下载文档的常规宏警示流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：文档打开事件触发 Call Shell 拉起间谍载荷

* **行为序列与强迫交互**：
  1. 任意 Word 文档打开瞬间，`word/vbaData.xml` 中注册的 `<wne:docEvents><wne:eventDocOpen/></wne:docEvents>` 事件自动触发 `word/vbaProject.bin` 内的 `Document_Open` 宏过程。
  2. 宏代码通过 `Call Shell(` 及 `objShell` 在后台静默拉起 `Bitter` 间谍载荷，实现每次使用 Word 均自动复活的隐蔽持久化效果。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 容器与文件特征**：
  * 样本大小 `20,403` 字节，文件头魔数为 `50 4b 03 04`（PK/OOXML ZIP 容器），共含 `15` 个 ZIP 条目；在样本归档中以 `.doc` 命名，实际为 OOXML 模板容器。
* **事件绑定与宏执行片段**：
  * 事件绑定 XML（`word/vbaData.xml`）：显式注册全局文档打开事件 `<wne:docEvents><wne:eventDocOpen/></wne:docEvents>`。
  * 宏二进制流（`word/vbaProject.bin`）：内部包含 `Document_Open`、`Call Shell(` 与 `objShell` 关键调用标识，将持久化执行链路与用户日常高频的 Word 文档打开行为绑定。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （原文未附外部网页报告链接，本档案依据关联事件主线及本地样本静态分析整理）
* **真实下载样本**：
  * MalwareBazaar（`SHA-256`）：[`a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4`](https://bazaar.abuse.ch/sample/a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4/)
  * 本地样本总库（原始归档）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Bitter-NormalDotm-Persistence_a39a26838e6b_a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4.zip`
  * 本地样本总库（解压载荷）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Bitter-NormalDotm-Persistence_a39a26838e6bc265.doc`
