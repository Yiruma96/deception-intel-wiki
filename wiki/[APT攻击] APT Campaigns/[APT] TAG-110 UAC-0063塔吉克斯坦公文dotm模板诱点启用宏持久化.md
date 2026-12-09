# [APT] TAG-110 UAC-0063塔吉克斯坦公文dotm模板诱点启用宏持久化

* **攻击类型**：国家关联鱼叉钓鱼与办公模板持久化攻击（政务公文主题 `.dotm` 启用宏模板 + 写入 Word `STARTUP` 全局模板目录实现 `AutoExec` 持久化 + 动态下载 VBA 模块）
* **活跃时间与地区**：2025 年 1 月至 2 月（样本创建时间为 2024 年 12 月 13 日与 12 月 24 日，首次捕获时间为 2025 年 1 月 27 日与 2 月 1 日，Recorded Future Insikt Group 分析截止日期为 2025 年 3 月 24 日） · 塔吉克斯坦及中亚地区（主要瞄准塔吉克斯坦政府部门、军队、高校及科研机构，服务于选举与地缘政治情报搜集）
* **涉事软件与样本**：
  * **威胁组织**：`TAG-110`（与 `UAC-0063` 重叠，CERT-UA 以中等置信度将其关联至俄关联组织 `APT28` / `BlueDelta`；此前长期在哈萨克斯坦、乌兹别克斯坦等中亚国家投放 `HATVIBE`、`CHERRYSPY`/`DownExPyer`、`LOGPIE` 与 `PyPlunderPlug`）
  * **载体与文件名**：MS Word 2007+ 启用宏模板文件（`.dotm`），其中一份关联文件名记录为 `documents.php`
  * **持久化路径与注册表**：`%APPDATA%\Microsoft\Word\STARTUP\<filename>.dotm`；`HKEY_CURRENT_USER\Software\Microsoft\Office\<Version>\Word\Options\LastTime`；`HKEY_CURRENT_USER\Software\Microsoft\Office\...\Word\Security\AccessVBOM`
  * **C2 基础设施**：`http://38.180.206[.]61:80/engine.php`（历史曾被 Sekoia 归因为 TAG-110 的 `HATVIBE` C2 服务器）；附录另列 IP `188.130.234[.]189`
  * **样本 SHA-256 哈希**：
    * 辐射安全通报诱饵 `.dotm`（创建 `2024-12-24 06:47:00 UTC`，首见 `2025-01-27 09:18:33 UTC`）：`d60e54854f2b28c2ce197f8a3b37440dfa8dea18ce7939a356f5503ece9e5eb7`
    * 杜尚别选举日程诱饵 `.dotm`（创建 `2024-12-13 06:18:00 UTC`，首见 `2025-02-01 12:04:49 UTC`）：`8508003c5aafdf89749d0abbfb9f5deb6d7b615f604bbb11b8702ddba2e365e7`
    * 附录关联样本：`6c81d2af950e958f4872d3ced470d9f70b7d73bc0b92c20a34ce8bf75d551609`；历史代码重叠样本：`6ac6a0dd78d2e3f58e95fa1a20b3ab22b4b49a1ab816dcfb32fd6864e1969ac3`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递塔吉克斯坦政务公文主题 `.dotm` 鱼叉附件

* **行为序列与强迫交互**：
  1. 2025 年 1 月下旬至 2 月初，TAG-110 放弃自 2023 年以来常用的嵌入式 HTA 载荷 `HATVIBE`，改用带有恶意 VBA 宏的 Word 模板文件（`.dotm`）对塔吉克斯坦政府、军方及科研教育机构发起鱼叉钓鱼。
  2. 第一份样本（`d60e5485...`，关联文件名 `documents.php`）伪装为面向塔吉克斯坦武装部队的“确保辐射安全”官方通知文件（正文包含俄文国名 `"Республика Таджикистан"` 及缩写 `"РТ"`）。
  3. 第二份样本（`8508003c...`）伪装为塔吉克斯坦首都杜尚别市（Dushanbe）选举工作日程安排表，精准贴合当地敏感政治议程与公职人员日常办公需求（Recorded Future 指出 TAG-110 历来常盗用真实政府公文进行木马化改造，但本次两份文档原文真实性未能独立核验）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（诱饵文档主题与落款特征）】**
> * 样本 1 外观表现为面向塔吉克斯坦武装部队关于保障辐射安全的通知文件（`"a notice to the armed forces of Tajikistan themed on ensuring radiation safety"`，正文使用 `"Республика Таджикистан"` 与缩写 `"РТ"`）。
> * 样本 2 外观表现为与塔吉克斯坦首都杜尚别选举有关的日程安排表（`"a schedule related to the elections in Dushanbe, the capital of Tajikistan"`）。

#### 阶段 2：在 Word 界面诱导启用宏并解密文档内容与隐藏外观痕迹

* **行为序列与强迫交互**：
  1. 受害者在 Microsoft Word 中打开上述带有政务公文内容的 `.dotm` 模板文件，若按常规办公习惯或安全提示点击“启用内容/启用宏”，`Document_Open()` 事件子过程即被触发。
  2. 宏代码首先使用硬编码口令 `"gyjyfyjrtjrtjhfgjfrthrtj"` 解除文档保护，关闭拼写错误提示（Hide spelling errors），并尝试将字体线宽设置为 `0`，避免破坏诱饵公文的视觉观感或引起用户警觉。
* **真实诱骗原话 / 界面文案**：原文未披露 Word 文档内附加的图形化引导启用宏文本（主要依赖政务公文内容诱使收件人正常查阅并启用宏）。

#### 阶段 3：写入 Word `STARTUP` 全局模板目录建立自启动持久化

* **行为序列与强迫交互**：
  1. `Document_Open()` 随即将当前恶意文档以启用宏的 XML 模板格式另存至 Microsoft Word 全局启动目录：`%APPDATA%\Microsoft\Word\STARTUP\<filename>.dotm`。
  2. 此后，每当受害者正常启动 Microsoft Word 打开任意本地文档时，位于 `STARTUP` 目录下的全局模板会自动静默加载并执行内置的 `AutoExec()` 自动宏，无需再次点击启用。
  3. `AutoExec()` 执行前会先读取并维护注册表键值 `HKEY_CURRENT_USER\Software\Microsoft\Office\<Version>\Word\Options\LastTime`，若距离上次启动 Word 不足 60 秒则直接退出，以此控制触发频率并规避短时间内重复运行暴露异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为 Word 全局模板静默持久化阶段）。

#### 阶段 4：主机指纹收集、HTTP POST 回连与后台无感下发 VBA 二阶段载荷

* **行为序列与强迫交互**：
  1. 通过频率校验后，`AutoExec()` 将主机名、当前用户名、地区（Region）、显示器分辨率、系统语言与系统版本整理为 JSON 格式，等待 3 秒后调用 `getInfo()`。
  2. `getInfo()` 创建 HTTP 请求对象，向 C2 接口 `http://38.180.206[.]61/engine.php` 发送 `application/x-www-form-urlencoded` 类型的 POST 请求：请求头携带每份样本独有的 Base64 编码 `User-Agent`，POST 体格式为 `opamczqwe=&ywalokmsz=`（样本 `d60e5485...` 采用循环计数，每第 10 次 POST 发送一次收集的 JSON 指纹；样本 `8508003c...` 仅在首次 POST 发送指纹）。
  3. 若服务器响应未以 `"%%%%"` 开头，宏会休眠 10 秒后循环重试；一旦收到以 `"%%%%,"` 开头的响应，则截取其后内容传入 `start()` 子过程。
  4. `start()` 以 `"###"` 为分隔符拆分下发字符串存入数组，结合历史同源样本代码逻辑，通过 `WScript.Shell` 修改注册表 `HKEY_CURRENT_USER\Software\Microsoft\Office\...\Word\Security\AccessVBOM`（允许 VBA 宏访问并修改其他 VBA 工程），随后在后台新建不可见的 `Word.Application` COM 实例、创建新文档、动态写入二阶段 VBA 模块并在 3 秒后执行，实现向 `HATVIBE`、`CHERRYSPY` 或 `LOGPIE` 等间谍载荷的过渡。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为后台静默 C2 通信与二阶段加载）。

---

### 真实样本静态逆向与代码对抗特征

* **从 `HATVIBE` HTA 计划任务转向全局模板持久化**：此前 TAG-110 多通过宏文档释放嵌入式 HTA 载荷 `HATVIBE` 并创建计划任务实现驻留；2025 年新波次不再内嵌 HTA，而是由 `Document_Open()` 直接将自身以启用宏的 XML 模板格式复制到 `%APPDATA%\Microsoft\Word\STARTUP\<filename>.dotm`，利用 Word 每次启动必加载全局模板并触发 `AutoExec()` 的原生特性完成持久化。
* **防重入节流与隐蔽文档清理**：`Document_Open()` 通过硬编码口令 `"gyjyfyjrtjrtjhfgjfrthrtj"` 解锁保护并隐藏拼写波浪线、将字体线宽置 `0`；`AutoExec()` 通过注册表 `Word\Options\LastTime` 校验 60 秒间隔，防止短时间反复打开 Word 触发多次外连告警。
* **动态 VBA 注入与历史代码复用**：`start()` 过程按 `"###"` 分隔符解析 C2 响应，并沿用历史样本 `6ac6a0dd...` 的结构修改 `AccessVBOM` 信任设置，通过后台 `Word.Application` COM 对象在独立不可见文档中动态注入并执行二阶段 VBA 代码，有效避开静态宏扫描对第一阶段模板直接检测出二阶段恶意载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Recorded Future: TAG-110 Targets Tajikistan With Macro-Enabled Docs](https://www.recordedfuture.com/research/russia-aligned-tag-110-targets-tajikistan-with-macro-enabled)
