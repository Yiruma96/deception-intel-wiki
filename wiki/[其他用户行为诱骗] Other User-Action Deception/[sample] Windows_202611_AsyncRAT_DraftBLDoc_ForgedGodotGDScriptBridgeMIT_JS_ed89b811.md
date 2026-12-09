# [sample] Windows_202611_AsyncRAT_DraftBLDoc_ForgedGodotGDScriptBridgeMIT_JS_ed89b811（2026-11 AsyncRAT 海运提单草稿与伪造 Godot MIT 源码 JScript 实样）

* **攻击类型**：其他用户行为诱骗（Execution / Defense Evasion） · 外贸海运单证命名伪装、开源游戏引擎源码拟态与索引反射 JScript 加载器
* **活跃时间与地区**：2026-11-30 首次捕获（MalwareBazaar 归档标签 `AsyncRAT`） · 面向 Windows 终端；文件体积 `116,627` 字节（`861` 行），原档案未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：记录交付文件名 `DRAFT-BL-DOC.js`（本地实样不含密码输入框或前端 UI） · 头部伪造开源项目注释 `godot gdscript bridge / MIT license, see LICENSE / 4.0-stable.956` · 情报归属恶意家族 `AsyncRAT`（`AsyncRAT-GodotBridge-JS`） · 实样 SHA-256：`ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded`（加密归档 ZIP SHA-256：`cfc865f77649577014c90af2ac925e227b5139d1ed42a89b30df2793e884c227`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT-GodotBridge-JS_ed89b811f3ed_ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT-GodotBridge-JS_ed89b811f3ed1272.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：海运提单草稿单证附件投递

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 收录情报，攻击者投递以海运提单草稿命名的脚本附件 `DRAFT-BL-DOC.js`，诱导国际贸易或物流单证处理人员双击查看。
* **真实诱骗原话 / 界面文案**：（投递邮件正文未披露，仅记录附件文件名伪装）

> **【原文转述话术】**
> * 以海运提单草稿命名附件进行外贸单证社工投递：`DRAFT-BL-DOC.js`（英语，“提单草稿文件”）。

#### 阶段 2：伪造 Godot 开源 MIT 头部与引擎风格标识符拟态

* **行为序列与强迫交互**：
  1. 脚本第 1–5 行伪造开源游戏引擎 Godot GDScript 桥接组件注释及 MIT 开源许可证声明，伪装成正常开发组件。
  2. 全脚本广泛采用仿真引擎与界面框架风格的函数和变量命名（如 `load130`、`bind750`、`block133`、`itemFrame`、`streamDock`、`emitPool`），掩饰恶意脚本性质。
* **真实诱骗原话 / 界面文案**：

> **【脚本头部伪造开源引擎注释（提取自实样第 1–5 行）】**
> * `"// godot gdscript bridge"`（“// godot gdscript 桥接器”）
> * `"// MIT license, see LICENSE"`（“// MIT 许可证，详见 LICENSE”）
> * `"// 4.0-stable.956"`
> * `"// Snapshot builder"`（“// 快照构建器”）
> * `"// Element accessor"`（“// 元素访问器”）

#### 阶段 3：分段编码表查表解码与间接属性索引调用

* **行为序列与强迫交互**：
  1. 脚本入口通过自执行函数拉起 `load130()`，并借助 `flip22`、`laneSlot`、`frame581` 及 `store` 等多段大型整型与编码字符串数组存储载荷数据。
  2. 运行期通过对象与数组的间接方括号属性索引方式动态拼装执行对象及调用方法，借助宿主 Windows Script Host 解释器完成二阶段载荷释放与落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控家族归属与静态边界说明

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报归类，该 JScript 投递器用于部署 `AsyncRAT` 远控木马。
  2. 静态边界说明：磁盘实样明文部分未出现外联 URL、C2 域名或密码输入 UI（早期扫描命中的 `cvv` 属编码字符串随机子串误报），具体网络通信与载荷内容需动态解包验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **开源头部拟态与索引反射混淆架构**：
  * **开源代码伪装**：在独立外置 `.js` 投递脚本中冒用知名开源引擎（Godot）名称、版本号及 MIT 协议头注释，同时掺杂伪配置列表处理函数（如 `bind750`、`block133`）扰乱静态分类特征。
  * **编码分段与间接反射**：将长载荷切分为多组整型配对数组及分段随机字符块，运行期通过查表与间接索引表达式动态定位宿主 API 与参数，规避明文敏感词匹配。
* **防御缓解措施**：
  * 严控邮件和即时通讯附件中的 `.js` 脚本投递并阻断非开发目录直接由 `wscript.exe` 解释执行；对包含大型编码字符串表且使用高频间接属性索引调用的 JScript 文件实施静态拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded/](https://bazaar.abuse.ch/sample/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded/)（来源池：`live_malwarebazaar` · 记录交付名 `DRAFT-BL-DOC.js`）
  * **SHA-256**：`ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded`（加密归档 ZIP SHA-256：`cfc865f77649577014c90af2ac925e227b5139d1ed42a89b30df2793e884c227`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT-GodotBridge-JS_ed89b811f3ed_ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT-GodotBridge-JS_ed89b811f3ed1272.js`
  * **关联本地历史归档路径**：[ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ed89b811f3ed1272/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.js)；[ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.zip)
