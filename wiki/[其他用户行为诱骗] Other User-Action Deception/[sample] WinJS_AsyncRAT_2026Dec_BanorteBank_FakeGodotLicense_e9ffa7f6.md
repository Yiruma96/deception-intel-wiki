# [sample] WinJS_AsyncRAT_2026Dec_BanorteBank_FakeGodotLicense_e9ffa7f6（2026-12-04 墨西哥 Banorte 银行主题诱饵 BANORTE.js：伪造 Godot 开源许可头与分块数值解码加载器）

* **攻击类型**：其他用户行为诱骗（伪造开源代码头掩护的脚本投递与加载 · Execution / Defense Evasion） · 通过银行主题脚本文件名诱导触发，头部伪造 Godot 引擎 MIT 许可注释规避静态扫描，并利用分块拼接与数值数组解码加载隐藏载荷
* **活跃时间与地区**：2026-12-04 首次捕获（MalwareBazaar 归档） · 面向墨西哥 Banorte 商业银行主题目标；具体受害规模、感染量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原始交付文件名 `BANORTE.js`（Windows JScript 纯文本脚本，体积 `119,596` 字节；文件首部伪造 `// godot gdscript bridge / MIT license, see LICENSE / 4.2-stable.489` 开源代码注释）
  * **恶意家族与归类**：`AsyncRAT`（基于 `MalwareBazaar_Live_2026` 情报归档；当前单文件仅呈现加密解码骨架，二阶段远控体以数值数组编码内嵌）
  * **网络与代码签名特征**：无数字签名；静态字节中未暴露明文 URL、域名或密码输入交互界面
  * **SHA-256**：`e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776`（外层加密归档 ZIP SHA-256：`9272abc6c9c9366676f55665a8f1246c80c469b401f2f1c62c87b1e5ce01f7d8`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT_e9ffa7f653e2_e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT_e9ffa7f653e257d2.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：银行业主题脚本投递与开源许可头伪装

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷封装为贴合墨西哥商业银行 Banorte 业务场景的 `BANORTE.js` 附件进行投递，诱导目标用户在附件或下载目录中双击打开。
  2. 脚本文件开头刻意注入知名开源游戏引擎 Godot 的桥接代码与 MIT 许可声明注释，企图误导文本分类模型、邮件安全网关与人工初筛。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文与对话诱导话术（本地 `.js` 样本自身不包含用户可见弹窗或网页界面文案）。

#### 阶段 2：WSH 脚本宿主触发与多层混淆数组解码

* **行为序列与强迫交互**：
  1. 受害者双击运行该 `.js` 文件后，Windows Script Host（`wscript.exe`）接管执行流，从脚本末尾自启动入口 `foldEntry()` 进入。
  2. 脚本通过字符串拼接重构宿主对象标识 `"WScript"`，并调用 96 字符分块重组例程与数值数组查表解码函数，在运行期逐步还原被隐藏的字符串表与核心执行参数。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程静默执行解码流程）。

#### 阶段 3：内嵌隐藏载荷展开与远控驻留边界

* **行为序列与强迫交互**：
  1. 根据 MalwareBazaar 样本归档情报，解码展开后的下游载荷指向 `AsyncRAT` 远控木马，用于建立持久化会话与远程控制信道。
  2. 静态分析边界说明：本样本 `119,596` 字节明文文本中仅可见解码器骨架与高熵数值数组，未直接暴露明文 URL、域名或二阶段脚本内容，完整外联 IOC 与窃密行为需在隔离环境完成运行期解码后方可确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪造开源许可注释头锚点**：
  * 脚本前 4 行直接借用 Godot 引擎开源声明掩盖恶意意图，后续紧接业务无关函数名（`bufBlock`、`blockCore`、`bufState`、`tier280`、`slot9`）：
```text
// godot gdscript bridge
// MIT license, see LICENSE
// 4.2-stable.489
// Import routine
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（防御规避 / 执行）**：采用“良性开源注释头伪装 + `96` 字符固定步长拼接 + 数值编码数组查表还原”的三层静态规避设计，避免敏感 API 名称（如 `WScript`）、外部 URL 与载荷代码以连续明文出现在文件文本中。
  * **防御缓解措施**：禁用或受限管控终端非签名 `.js` 文件直接关联 `wscript.exe`；在静态扫描引擎中剥离头部注释干扰，重点对含大段高维数值数组查表逻辑及动态重构宿主对象的 `.js` 附件实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原样本档案与本地归档实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776`）：[https://bazaar.abuse.ch/sample/e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776/](https://bazaar.abuse.ch/sample/e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT_e9ffa7f653e2_e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT_e9ffa7f653e257d2.js`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e9ffa7f653e257d2\e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.zip`（解压密码 `infected`）
